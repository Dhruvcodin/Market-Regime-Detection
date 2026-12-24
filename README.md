# Market Regime Detection Using Machine Learning

## Overview

A quantitative finance project applying unsupervised machine learning to identify and classify market regimes using 23 years of historical financial data.

## Scope of Analysis

- **Feature Engineering:** Returns, Bollinger Bands, ROC, EMA, ATR, MACD and volume changes.
- **Data Preprocessing:** Financial time-series processing and feature standardization.
- **Unsupervised Learning:** Gaussian Mixture Models (GMM) and K-Means clustering.
- **Model Optimization:** Grid search, feature selection and hyperparameter tuning.
- **Performance Evaluation:** Silhouette scores and market regime visualization.

## Key Findings

| Model | Silhouette Score |
|---|---:|
| Gaussian Mixture Model | 0.1507 |
| K-Means Clustering | 0.3510 |
| Optimized GMM | 0.6210 |
| Optimized K-Means | **0.8495** |

Optimized K-Means achieved the highest cluster separability, demonstrating the importance of feature selection and hyperparameter optimization.

## Tools & Methodology

- **Tools:** Python, Jupyter Notebook, Pandas, NumPy, Scikit-learn and Matplotlib.
- **Techniques:** Unsupervised Learning, Financial Feature Engineering, Clustering and Grid Search.
- **Data Source:** Yahoo Finance.

## Contributors

- Dhruv Sheth
- Bikumalla Sathwik

## *This project is intended for academic and educational purposes.*
