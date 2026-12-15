# Titanic Survival Prediction with MLflow Integration

This project demonstrates comprehensive MLflow integration for a binary classification problem using the Titanic dataset. It showcases various MLflow features including autologging, manual logging, parent-child runs, model evaluation, and integration with managed services.

## Architecture Diagram

![Titanic MLflow Pipeline Architecture](titanic_architecture_diagram.png)

The diagram above illustrates the complete end-to-end machine learning pipeline, showing the flow from raw data through preprocessing, model training, MLflow tracking, and deployment.

## Dataset

- **Problem Type**: Binary Classification
- **Dataset**: `titanic_clean_data.csv` (preprocessed)
- **Target Variable**: `Survived` (0 = Did not survive, 1 = Survived)
- **Features**: Passenger information including age, fare, class, sex, etc.
- **Train-Test Split**: 70-30 split with stratification

## Project Overview

This project covers the complete machine learning workflow from data preprocessing to MLflow tracking:

### Phase 1: Data Preprocessing (`titanic-survival.ipynb`)

1. **Exploratory Data Analysis (EDA)**
   - Dataset inspection and understanding
   - Missing value analysis
   - Duplicate value detection
   - Categorical unique value checks
2. **Data Cleaning**
   - Outlier detection using IQR method
   - Skewness analysis
   - Missing value imputation
3. **Feature Engineering**
   - Feature creation and transformation
   - Categorical encoding
4. **Data Split**
   - Train-test split preparation
   - Output: `titanic_clean_data.csv`

### Phase 2: MLflow Integration (`titanic_mlflow_integration.ipynb.ipynb`)

1. Loading preprocessed data
2. Feature scaling using RobustScaler (for distance-based algorithms)
3. Model training with multiple algorithms
4. MLflow autologging and manual logging
5. Hyperparameter tuning with Optuna (parent-child runs)
6. Model evaluation using mlflow.evaluate()
7. Integration with managed MLflow service (DagsHub)

## Features Demonstrated

### 1. **MLflow Autologging**

Automatically captures:
- Model hyperparameters
- Training and evaluation metrics
- Model artifacts and signatures
- Dataset information with schema
- System metrics (CPU, memory, disk usage)

**Models trained with autologging:**

- Logistic Regression
- Support Vector Classifier (SVC)
- K-Nearest Neighbors (KNN)
- Decision Tree (Gini & Entropy)
- Random Forest
- XGBoost
- Naive Bayes
- Bagging Classifier
- AdaBoost
- Gradient Boosting

### 2. **Manual Logging**

Complete control over logged information:
- Custom tags and descriptions
- Model parameters and hyperparameters
- Train/test metrics (accuracy, precision, recall, F1, ROC-AUC)
- Cross-validation scores
- Matplotlib figures (confusion matrix, ROC curves, feature importance)
- CSV artifacts (feature importance, train/test datasets)
- Model with signature and input examples
- Dataset lineage tracking
- System metrics monitoring

### 3. **Hyperparameter Tuning with Optuna**

- Parent-child run hierarchy
- 30 trials optimizing F1 score
- Automatic logging of each trial as nested run
- Best model selection and registration
- Parameters tuned:
  - `n_estimators`: [50, 500]
  - `learning_rate`: [0.01, 2.0]
  - `max_depth`: [1, 5]

### 4. **MLflow Evaluate Function**

Single-function evaluation that automatically:
- Computes 10+ classification metrics
- Generates confusion matrix
- Creates ROC and precision-recall curves
- Logs all visualizations as artifacts
- Provides programmatic access to results

### 5. **Managed Service Integration**

Integration with DagsHub MLflow hosting:
- Remote tracking server
- Credential management via environment variables
- Cloud-based experiment tracking and model registry

## Project Structure

```
titanic/
├── data.csv                              # Original raw dataset
├── titanic_clean_data.csv                # Preprocessed dataset (output of titanic-survival.ipynb)
├── titanic-survival.ipynb                # Data preprocessing, EDA, and cleaning notebook
├── titanic_mlflow_integration.ipynb.ipynb # MLflow integration notebook
├── README.md                             # This file
└── artifacts/                            # Local artifacts generated
    ├── feature_importance.csv
    ├── x_train.csv
    ├── x_test.csv
    ├── y_train.csv
    └── y_test.csv
```

## Installation

```bash
# Install required packages
pip install -r requirements.txt
```

## Usage

### Step 1: Data Preprocessing (Optional)

If you want to reproduce the data preprocessing:

```bash
# Open and run titanic-survival.ipynb
# This notebook performs:
# - EDA (Exploratory Data Analysis)
# - Data cleaning and outlier detection
# - Missing value treatment
# - Feature engineering
# - Generates titanic_clean_data.csv
```

**Note**: You can skip this step as `titanic_clean_data.csv` is already provided.

### Step 2: Start Local MLflow Server

```bash
mlflow server --host 127.0.0.1 --port 5000
```

### Step 3: Run MLflow Integration Notebook

Open `titanic_mlflow_integration.ipynb.ipynb` and run cells sequentially to:
- Train multiple models with autologging
- Perform manual logging with detailed metrics
- Execute hyperparameter tuning with Optuna
- Run model evaluation

### Step 4: View Results

Access MLflow UI at: `http://localhost:5000`

## Results

**Best Model**: AdaBoost Classifier

- **Test Accuracy**: ~82-84%
- **Test F1 Score**: ~77-79%
- **Test ROC-AUC**: ~86-88%
- **Cross-validation**: Stable performance with low variance

**Why AdaBoost?**

- Highest test accuracy
- Best balance of precision and recall (F1 score)
- Good generalization (no overfitting)
- Stable cross-validation performance

## Key MLflow Features Used

| Feature | Description | Experiment |
|---------|-------------|------------|
| `mlflow.autolog()` | Automatic logging of parameters, metrics, and artifacts | Auto-Logging |
| `mlflow.log_params()` | Log hyperparameters | Manual-Logging |
| `mlflow.log_metrics()` | Log evaluation metrics | Manual-Logging |
| `mlflow.log_figure()` | Log matplotlib figures | Manual-Logging |
| `mlflow.log_artifact()` | Log files as artifacts | Manual-Logging |
| `mlflow.log_input()` | Log datasets for lineage tracking | Manual-Logging |
| `mlflow.sklearn.log_model()` | Log scikit-learn models with signature | Manual-Logging |
| `mlflow.start_run(nested=True)` | Create parent-child run hierarchy | Optuna-Parent-Child-Run |
| `mlflow.evaluate()` | Automated model evaluation | MLflow-Evaluate-Demo |
| `mlflow.set_experiment()` | Organize runs into experiments | All experiments |
| `mlflow.enable_system_metrics_logging()` | Track CPU/memory usage | Manual-Logging |

## Experiments

### 1. Auto-Logging

Comparison of 10 classification algorithms with automatic parameter and metric logging.

### 2. Manual-Logging

Detailed logging of AdaBoost model with custom metrics, visualizations, and artifacts.

### 3. Optuna-Parent-Child-Run

Hyperparameter tuning with 30 trials, each logged as a nested child run under parent experiment.

### 4. MLflow-Evaluate-Demo

Demonstration of automated evaluation function with confusion matrix, ROC curves, and comprehensive metrics.

## Integration to managed MLFLOW service : DagsHub Integration

The project includes integration with DagsHub for remote MLflow tracking:

```python
import os
os.environ["MLFLOW_TRACKING_USERNAME"] = "your_username"
os.environ["MLFLOW_TRACKING_PASSWORD"] = "your_token"

import mlflow
mlflow.set_tracking_uri("https://dagshub.com/username/repo.mlflow")
```

## Important Notes

- **Feature Scaling**: Applied only to distance-based algorithms (Logistic Regression, SVC, KNN). Tree-based models don't require scaling.
- **System Metrics**: Require `psutil` package and sample every ~10 seconds. Add `time.sleep(15)` for short-running models.
- **Model Signatures**: Enable input validation during model serving.
- **Dataset Logging**: Provides schema information, row counts, and data digests for lineage tracking.
- **Nested Runs**: Optuna trials are logged as child runs under parent experiment for better organization.

##  Learning Outcomes

This project demonstrates:
1. How to set up and configure MLflow tracking server
2. Differences between autologging and manual logging
3. Best practices for logging parameters, metrics, and artifacts
4. How to create parent-child run hierarchies for hyperparameter tuning
5. Using mlflow.evaluate() for automated model evaluation
6. Integrating with managed MLflow services
7. Model registration and versioning

## Contributing

Feel free to fork this repository and submit pull requests for improvements.
