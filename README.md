# CodeAlpha Data Science Internship Tasks

This folder contains completed solutions for all 4 CodeAlpha Data Science tasks.

## Completed Tasks

1. Task 1: Iris Flower Classification
2. Task 2: Unemployment Analysis with Python
3. Task 3: Car Price Prediction with Machine Learning
4. Task 4: Sales Prediction using Python

## How to Run

Open terminal/cmd inside this folder and run:

```bash
pip install -r requirements.txt
python task1_iris_classification.py
python task2_unemployment_analysis.py
python task3_car_price_prediction.py
python task4_sales_prediction.py
```

## Dataset Files

Dataset files are placed inside the `datasets/` folder:

- Advertising.csv
- car data.csv
- Unemployment in India.csv

Task 1 uses the built-in Iris dataset from Scikit-learn.

## Output Files

All graphs, predictions, cleaned CSVs, and result summaries are saved inside the `outputs/` folder.

## Short Results Summary

### Task 1: Iris Flower Classification
- Model: Random Forest Classifier
- Accuracy: 0.9000

### Task 2: Unemployment Analysis
- Cleaned rows: 740
- Date range: 2019-05-31 to 2020-06-30
- Average unemployment before March 2020: 9.51%
- Average unemployment from March 2020 onward: 17.77%
- Change: 8.26 percentage points
- Rural average unemployment: 10.32%
- Urban average unemployment: 13.17%

### Task 3: Car Price Prediction
- Model: Linear Regression
- MAE: 1.2164
- RMSE: 1.8658
- R2 Score: 0.8489

### Task 4: Sales Prediction
- Model: Linear Regression
- MAE: 1.4608
- RMSE: 1.7816
- R2 Score: 0.8994
- Most impactful advertising channel by coefficient: Radio