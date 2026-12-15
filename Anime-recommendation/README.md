# Anime Recommendation System 🎌

An end-to-end machine learning project implementing an anime recommendation system with modern MLOps practices.

## 📋 Project Overview

This project builds a recommendation system for anime using machine learning techniques. It demonstrates a complete ML pipeline from data ingestion to model deployment, following MLOps best practices.

## 🚀 Features

- Data ingestion and preprocessing pipeline
- Model training with experiment tracking
- Modular codebase with src structure
- Logging and error handling
- Notebook for experimentation

## 📁 Project Structure

```
Anime-recommendation/
├── src/                      # Source code modules
│   ├── data_ingestion.py    # Data loading and ingestion
│   ├── data_preprocessing.py # Data cleaning and transformation
│   └── logger.py            # Logging utilities
├── notebook/                 # Jupyter notebooks for exploration
├── config/                   # Configuration files
├── pipeline/                 # ML pipelines
├── model_training.py        # Main training script
├── requirements.txt         # Project dependencies
├── setup.py                 # Package setup (legacy)
├── pyproject.toml          # Modern Python packaging config
└── README.md               # This file
```

## 🛠️ Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/bharathvasanth12/anime-recommendation.git
cd anime-recommendation
```

2. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install the package in development mode:
```bash
pip install -e .
```

Or install with development dependencies:
```bash
pip install -e ".[dev]"
```

## 📊 Usage

### Training the Model

```bash
python model_training.py
```

### Running the Notebook

```bash
jupyter notebook notebook/anime-recommendation.ipynb
```

## 🔧 Development

### Installing Development Dependencies

```bash
pip install -e ".[dev]"
```

### Code Formatting

```bash
black src/
isort src/
```

### Running Tests

```bash
pytest
```

## 📦 Dependencies

Core dependencies:
- numpy: Numerical computing
- pandas: Data manipulation
- matplotlib & seaborn: Visualization
- scikit-learn: Machine learning algorithms
- mlflow: Experiment tracking
- statsmodels: Statistical modeling

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License.

## 👤 Author

**bharathvasanth12**
- Email: bharath.vasanthkumar@gmail.com
- GitHub: [@bharathvasanth12](https://github.com/bharathvasanth12)

## 🎯 Future Enhancements

- [ ] Add DVC for data versioning
- [ ] Integrate DagsHub for experiment tracking
- [ ] Implement CI/CD pipeline
- [ ] Add model deployment with Docker
- [ ] Create REST API for predictions
- [ ] Add more recommendation algorithms

---

*Part of a DevOps to MLOps transition series*
