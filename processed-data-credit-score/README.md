# Credit Score Prediction App

An AI-powered credit score prediction application built with Streamlit and XGBoost machine learning algorithm.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![XGBoost](https://img.shields.io/badge/XGBoost-ML-green.svg)

## Overview

This application uses machine learning to predict credit scores based on financial behavior patterns. Users can input their financial information and receive an instant credit score prediction with confidence levels and personalized recommendations.

## Features

- **Real-time Credit Score Prediction** - Instant predictions based on financial data
- **Confidence Analysis** - Probability distribution across credit categories (Poor, Standard, Good)
- **Interactive Visualizations** - Bar charts showing prediction confidence breakdown
- **Personalized Recommendations** - Tailored advice based on predicted credit score
- **User-friendly Interface** - Clean, organized input forms with helpful tooltips
- **Privacy First** - No data storage or third-party sharing

## Model Performance

| Metric | Score |
|--------|-------|
| Train F1-Score | 80.2% |
| Test F1-Score | 78.8% |
| CV F1-Score | 78.8% |
| Algorithm | XGBoost |

## Tech Stack

- **Frontend**: Streamlit
- **ML Model**: XGBoost Classifier
- **Data Processing**: Pandas, NumPy
- **Model Serialization**: Joblib
- **Data Versioning**: DVC
- **Experiment Tracking**: MLflow
- **MLOps Platform**: DagsHub

## MLflow & DagsHub Integration

This project uses **DagsHub** as the MLOps platform with integrated **MLflow** for experiment tracking, model versioning, and collaboration.

### What is DagsHub?

[DagsHub](https://dagshub.com/) is a platform for data science and machine learning project collaboration that provides:
- **Git-based Version Control** for code and data
- **DVC Integration** for large file storage and data versioning
- **MLflow Tracking Server** for experiment logging
- **Model Registry** for model versioning and deployment

### MLflow Tracking

MLflow is used to track:
- **Model Parameters**: Hyperparameters like `learning_rate`, `max_depth`, `n_estimators`, etc.
- **Metrics**: F1-score, accuracy, precision, recall for both train and test sets
- **Artifacts**: Trained models, confusion matrices, ROC curves
- **Model Signature**: Input/output schema for model serving

### Setting Up MLflow with DagsHub

1. **Create a DagsHub account** at [dagshub.com](https://dagshub.com/)

2. **Get your DagsHub token** from Settings → Tokens

3. **Set environment variables** before running experiments:
   ```python
   import os
   os.environ["MLFLOW_TRACKING_USERNAME"] = "your-dagshub-username"
   os.environ["MLFLOW_TRACKING_PASSWORD"] = "your-dagshub-token"
   ```

4. **Configure MLflow tracking URI**:
   ```python
   import mlflow
   mlflow.set_tracking_uri("https://dagshub.com/<username>/<repo-name>.mlflow")
   ```

### Logged Experiments

Each training run logs:
| Category | Items Logged |
|----------|--------------|
| **Parameters** | `learning_rate`, `max_depth`, `n_estimators`, `subsample`, `colsample_bytree`, `min_child_weight` |
| **Metrics** | Train/Test Accuracy, Precision, Recall, F1-Score, CV F1-Score |
| **Artifacts** | Confusion Matrix, ROC Curves, Feature Importance, Trained Model |

### Viewing Experiments

Access your MLflow experiments dashboard at:
```
https://dagshub.com/<username>/<repo-name>.mlflow
```

Features available:
- Compare multiple experiment runs
- Visualize metrics over time
- Download logged artifacts
- Register models for deployment

## Project Structure

```
processed-data-credit-score/
├── streamlit_app.py              # Main Streamlit application
├── credit_score_model_artifacts.joblib  # Trained model and preprocessing artifacts
├── data.csv                      # Dataset
├── data.csv.dvc                  # DVC tracking file
├── requirements.txt              # Python dependencies
├── test.py                       # Test file
├── processed-data-credit-score.ipynb  # Jupyter notebook for model development
├── README.md                     # This file
└── artifacts/                    # Training artifacts
    ├── x_train_res.csv
    ├── x_test.csv
    ├── y_train_res.csv
    └── y_test.csv
```

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd processed-data-credit-score
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run streamlit_app.py
   ```

4. **Open your browser** and navigate to `http://localhost:8501`

## Input Features

The model uses the following financial features for prediction:

### Payment & Credit History
| Feature | Description |
|---------|-------------|
| Delay from due date | Average days delayed from payment due date |
| Number of delayed payments | Total count of late payments |
| Payment of Minimum Amount | Whether minimum amount is typically paid |
| Credit History Age | Duration of credit account history (months) |

### Credit Accounts
| Feature | Description |
|---------|-------------|
| Number of credit inquiries | Recent hard credit checks |
| Credit Mix | Diversity of credit accounts (Bad/Standard/Good) |
| Payment Behaviour | Spending and payment patterns |

### Financial Information
| Feature | Description |
|---------|-------------|
| Credit Utilization Ratio | Percentage of available credit used |
| Amount invested monthly | Monthly investment amount |
| Monthly Balance | Average monthly account balance |
| Annual Income | Total yearly income |
| Monthly In-hand Salary | Net monthly take-home pay |

### Debt & Credit Limits
| Feature | Description |
|---------|-------------|
| Changed Credit Limit | Recent change in credit limit |
| Outstanding Debt | Total current debt |
| Total EMI per month | Monthly loan installment payments |

## Data Processing Pipeline

1. **Binary Encoding** - Converts binary categorical variables
2. **Ordinal Encoding** - Encodes ordered categorical variables
3. **One-Hot Encoding** - Transforms nominal categorical variables
4. **Feature Scaling** - Normalizes numerical features
5. **XGBoost Classification** - Final prediction model

## Credit Score Categories

| Category | Description |
|----------|-------------|
| **Good** | Excellent credit standing |
| **Standard** | Average credit profile with room for improvement |
| **Poor** | Credit needs significant improvement |

## Privacy & Security

- No user data is stored
- No third-party sharing
- All processing happens locally
- Predictions are for informational purposes only

## Disclaimer

This prediction is for **informational purposes only** and should not be considered as financial advice.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---
