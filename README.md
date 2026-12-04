# Bike Sharing Demand Prediction

## Project Overview

This project predicts hourly bike rental demand in the Capital Bikeshare programme in Washington, D.C., using weather and temporal features.

Three tree-based ensemble regression models are implemented and compared to identify the best-performing model and the most influential predictive features.

## Dataset

- 1,488 hourly observations covering July and August.
- 11 predictor variables after excluding the record identifier.
- Target variable: `cnt` (total bike rentals).
- No missing values or duplicate records.
- 80:20 training and testing split.

## Methodology

- Exploratory data analysis (EDA).
- Feature selection and data preparation.
- Random Forest regression.
- Hyperparameter tuning using GridSearchCV with 3-fold cross-validation.
- Gradient Boosting regression.
- Stochastic Gradient Boosting regression.
- Model evaluation and feature importance analysis.

## Model Performance

| Model | RMSE | MAE | R² |
|---|---:|---:|---:|
| **Random Forest (Tuned)** | **51.739** | **34.013** | **0.945** |
| Stochastic Gradient Boosting | 51.969 | 35.101 | 0.945 |
| Gradient Boosting | 54.676 | 36.555 | 0.939 |

The tuned Random Forest achieved the lowest RMSE and MAE, explaining approximately 94.5% of the variance in test-set bike rental demand.

## Feature Importance

### Random Forest

![Random Forest Feature Importance](images/rf_feature_importance.png)

### Gradient Boosting

![Gradient Boosting Feature Importance](images/gb_feature_importance.png)

### Stochastic Gradient Boosting

![Stochastic Gradient Boosting Feature Importance](images/sgbr_feature_importance.png)

## Key Findings

- Hourly rental demand exhibits clear commuting patterns.
- Rental patterns differ between working and non-working days.
- Stochastic Gradient Boosting outperformed standard Gradient Boosting.
- The tuned Random Forest achieved the best test-set performance.

## Limitations

- The dataset covers only two months, limiting seasonal generalisation.
- The random train-test split does not evaluate future forecasting performance.
- Only Random Forest underwent systematic hyperparameter tuning.

## Technologies

- Python
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Seaborn
- Jupyter Notebook

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Open and run `notebooks/RF_regressor.ipynb`.

## Project Structure

```text
Bike_sharing/
├── data/
│   └── bikes.csv
├── images/
│   ├── rf_feature_importance.png
│   ├── gb_feature_importance.png
│   └── sgbr_feature_importance.png
├── notebooks/
│   └── RF_regressor.ipynb
├── src/
│   └── plot_features_importance.py
├── .gitignore
├── requirements.txt
└── README.md
```