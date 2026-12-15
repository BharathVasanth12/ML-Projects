import json
import os
import socket

from airflow import DAG
from airflow.exceptions import AirflowNotFoundException
from airflow.providers.google.cloud.transfers.gcs_to_local import GCSToLocalFilesystemOperator
from airflow.providers.google.cloud.operators.gcs import GCSListObjectsOperator
from airflow.providers.standard.operators.python import PythonOperator
from airflow.sdk import Connection
from airflow.sdk.bases.hook import BaseHook
from datetime import datetime
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine.url import URL, make_url

# Airflow connection id (UI / airflow_settings). Override with env POSTGRES_CONN_ID.
# Env-based connection must use AIRFLOW_CONN_<CONN_ID_UPPER> (e.g. postgress_default → AIRFLOW_CONN_POSTGRESS_DEFAULT).
_POSTGRES_CONN_ID = os.environ.get("POSTGRES_CONN_ID", "postgress_default").strip()


def _metadata_db_host_port() -> tuple[str | None, int | None]:
    """Astro/Airflow metadata DB host often resolves where the worker runs (same compose network)."""
    raw = os.environ.get("AIRFLOW__DATABASE__SQL_ALCHEMY_CONN") or os.environ.get(
        "AIRFLOW__CORE__SQL_ALCHEMY_CONN"
    )
    if not raw or "sqlite" in raw.lower():
        return None, None
    try:
        u = make_url(raw)
        if not u.host:
            return None, None
        return u.host, int(u.port or 5432)
    except Exception:
        return None, None


def _tcp_reachable(host: str, port: int, timeout: float = 2.0) -> bool:
    if not host:
        return False
    try:
        with socket.create_connection((host, int(port)), timeout=timeout):
            return True
    except OSError:
        return False


def _postgres_host_candidates(conn: Connection) -> list[str]:
    """Order: explicit env → metadata DB (often same network) → connection UI → extras → common Astro names."""
    seen: set[str] = set()
    out: list[str] = []

    def add(h: str | None) -> None:
        if not h:
            return
        h = h.strip()
        if h and h not in seen:
            seen.add(h)
            out.append(h)

    for key in ("POSTGRES_HOST", "POSTGRES_OVERRIDE_HOST"):
        add(os.environ.get(key))
    mh, _ = _metadata_db_host_port()
    add(mh)
    add(conn.host)
    for part in os.environ.get("POSTGRES_TRY_HOSTS", "").split(","):
        add(part)
    for h in ("postgres", "postgres-1"):
        add(h)
    return out


def _pick_postgres_host(conn: Connection) -> str:
    port = int(conn.port or 5432)
    for host in _postgres_host_candidates(conn):
        if _tcp_reachable(host, port):
            return host
    tried = ", ".join(_postgres_host_candidates(conn)) or "(none)"
    raise OSError(
        f"Postgres not reachable on port {port} from this worker for any host tried ({tried}). "
        "Set POSTGRES_HOST to a hostname that works inside the Airflow container, "
        "or POSTGRES_TRY_HOSTS=comma,separated,hosts."
    )


def _airflow_conn_env_name(conn_id: str) -> str:
    return "AIRFLOW_CONN_" + conn_id.upper().replace("-", "_")


def _postgres_connection() -> Connection:
    """Prefer AIRFLOW_CONN_* (matches conn_id); else metadata connection store."""
    raw = os.environ.get(_airflow_conn_env_name(_POSTGRES_CONN_ID))
    if raw:
        raw = raw.strip()
        if raw.startswith("{"):
            data = json.loads(raw)
            data.pop("conn_id", None)
            return Connection(conn_id=_POSTGRES_CONN_ID, **data)
        return Connection(conn_id=_POSTGRES_CONN_ID, uri=raw)
    try:
        return BaseHook.get_connection(_POSTGRES_CONN_ID)
    except AirflowNotFoundException as e:
        env_name = _airflow_conn_env_name(_POSTGRES_CONN_ID)
        raise AirflowNotFoundException(
            f"Missing postgres for conn_id={_POSTGRES_CONN_ID!r}. Either: "
            f"(1) set env {env_name} to a postgres URI or JSON "
            "(https://airflow.apache.org/docs/apache-airflow/stable/howto/connection.html), "
            f"(2) add that connection in the Airflow UI, "
            f"(3) for astro dev, define it in airflow_settings.yaml. "
            f"Host must be a name resolvable from the worker (often postgres-1 on Astro local), "
            f"or set POSTGRES_OVERRIDE_HOST."
        ) from e


def load_to_sql(file_path):
    conn = _postgres_connection()
    host = _pick_postgres_host(conn)
    url = URL.create(
        drivername="postgresql+psycopg2",
        username=conn.login,
        password=conn.password,
        host=host,
        port=conn.port or 5432,
        database=conn.schema or "postgres",
    )
    engine = create_engine(url)
    df = pd.read_csv(file_path)
    df.to_sql(name="titanic", con=engine, if_exists="replace", index=False)

# Define the DAG
with DAG(
    dag_id="extract_titanic_data",
    schedule=None,
    start_date=datetime(2023, 1, 1),
    catchup=False,
) as dag:

    list_files = GCSListObjectsOperator(
        task_id="list_files",
        bucket="titanic-etl", 
    )

    download_file = GCSToLocalFilesystemOperator(
        task_id="download_file",
        bucket="titanic-etl", 
        object_name="Titanic-Dataset.csv", 
        filename="/tmp/Titanic-Dataset.csv", 
    )

    load_data = PythonOperator(
        task_id="load_to_sql",
        python_callable=load_to_sql,
        op_kwargs={"file_path": "/tmp/Titanic-Dataset.csv"}
    )

    list_files >> download_file >> load_data