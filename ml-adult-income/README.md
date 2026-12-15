# ML-Adult-Income

Predict whether an individual's annual income is `>50K` or `<=50K` using the Adult Income dataset.

## Python Version

This project uses **Python 3.9.6** (from notebook metadata).

## Setup

1. Clone the repository and move into the project folder.
2. Create a virtual environment.
3. Activate the virtual environment.
4. Install dependencies from `requirements.txt`.

### macOS / Linux

```bash
python3.9 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Windows (PowerShell)

```powershell
py -3.9 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Start the Notebook

Run Jupyter Notebook from the project root:

```bash
jupyter notebook adult_income.ipynb
```

If Jupyter is not installed globally, you can run:

```bash
python -m notebook adult_income.ipynb
```

Then open `adult_income.ipynb` and select the `.venv`/Python 3.9 kernel if prompted.
