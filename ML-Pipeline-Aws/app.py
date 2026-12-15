import os
import warnings
import sys
from urllib.parse import urlparse

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import ElasticNet, Lasso, Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import mlflow
from mlflow.models import infer_signature
import warnings
warnings.filterwarnings('ignore')
import logging

logging.basicConfig(level=logging.WARN)
logger = logging.getLogger(__name__)


def evaluation(actual, pred):
    rmse = np.sqrt(mean_squared_error(actual, pred))
    mae = mean_absolute_error(actual, pred)
    r2 = r2_score(actual, pred)
    return rmse, mae, r2

if __name__ == "__main__":
    # Load the dataset
    df = pd.read_csv('red-wine-quality.csv')

    # Split the dependent and independent variable
    x = df.drop(columns=['quality'], axis=1)
    y = df['quality']

    # Split train and test data
    x_train, x_test, y_train, y_test = train_test_split(x, y, random_state=42)

    alpha = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    l1_ratio = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5

    experiment_name = "redwine-dataset"
    mlflow.set_experiment(experiment_name)
    mlflow.set_experiment_tags(tags={"expirement name": experiment_name, "dataset": "Red wine Dataset"})


    with mlflow.start_run():
        lr = ElasticNet(alpha=alpha, l1_ratio=l1_ratio)
        lr.fit(x_train, y_train)

        predicted_qualities = lr.predict(x_test)

        rmse, mae, r2 = evaluation(y_test, predicted_qualities)

        print(f"Elasticnet model alpha:{alpha} and l1_ratio:{l1_ratio}")

        mlflow.log_param("alpha",alpha)
        mlflow.log_param("l1_ratio",l1_ratio)

        mlflow.log_metric("Root Mean Squared Error",rmse)
        mlflow.log_metric("Mean Absolute Error",mae)
        mlflow.log_metric("R2 Score",r2)
        
        mlflow.set_tags(tags = {"dataset_name": "Red wine quality", "dvc": "true", "dagshub": "true"})

        signature =  infer_signature(x_train, lr.predict(x_train))

        # setup for AWS remote server
        remote_server_uri = "http://ec2-3-236-195-225.compute-1.amazonaws.com:5000"
        mlflow.set_tracking_uri(remote_server_uri)

        tracking_url_type_store = urlparse(mlflow.get_artifact_uri()).scheme

        if tracking_url_type_store != 'file':
            mlflow.sklearn.log_model(sk_model=lr,
                                    registered_model_name='ElasticNetWineModel',
                                    artifact_path='RedWineQuality',
                                    input_example=x_train,
                                    signature=signature
                                )
        else:
             mlflow.sklearn.log_model(lr, "model")
            

