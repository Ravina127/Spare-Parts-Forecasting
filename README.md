# Spare Parts Demand Forecasting

## Project Overview

Spare Parts Demand Forecasting is a Machine Learning-based project designed to analyze historical spare parts demand and predict future weekly demand.

The project aims to help businesses improve inventory management, reduce stockouts, avoid overstocking, and make better data-driven inventory decisions.

An interactive Streamlit dashboard is developed to visualize historical data, forecasting results, and inventory planning insights.

## Live Dashboard

**Explore the live application here:**

[Launch Spare Parts Forecasting Dashboard](https://spare-parts-forecasting-j5ki3n4ukmw3npwfpmqr6v.streamlit.app/)

## GitHub Repository

[View Project Source Code](https://github.com/Ravina127/Spare-Parts-Forecasting)

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Streamlit
- Jupyter Notebook

## Forecasting Models

Seven forecasting models were implemented and evaluated:

1. Naive Forecasting
2. Moving Average
3. Exponential Smoothing
4. ARIMA
5. Random Forest
6. XGBoost
7. Croston Method

The best-performing model was selected for each spare part based on validation MAE.

## Project Workflow

1. Data Collection and Loading
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Weekly Demand Analysis
5. Time-Series Forecasting
6. Model Evaluation and Selection
7. Inventory Planning
8. Streamlit Dashboard Development

## Key Features

- Historical spare parts demand analysis
- Weekly demand forecasting
- Comparison of seven forecasting models
- Best model selection for individual spare parts
- Safety stock calculation
- Reorder point analysis
- Inventory planning insights
- Interactive Streamlit dashboard

## Dataset Information

The project analyzes historical service data containing 28,482 records and 7 columns.

The analysis focuses on the following 10 spare parts:

- ENGINE OIL
- AIR FILTER
- 3M OIL
- DISC OIL
- BRAKE SHOE
- OIL FILTER
- DISC PAD
- WHEEL RUBBER
- SPARK PLUG
- CHAIN SPROCKET

## Project Structure

```text
Spare-Parts-Forecasting/
│
├── app.py
├── service_data.csv
├── service_data.pdf
├── weekly_demand.csv
├── final_summary.csv
├── jit_inventory_plan.csv
├── streamlit_forecast_results.csv
├── spare_parts_forecasting.ipynb
├── requirements.txt
└── README.md
```

## Business Benefits

- Helps predict future spare parts demand.
- Supports better inventory planning.
- Helps reduce inventory shortages.
- Provides data-driven reorder insights.
- Improves visibility through an interactive dashboard.

## Author

**Ravina Bhoyar**

GitHub: [Ravina127](https://github.com/Ravina127)

## Conclusion

This project demonstrates the practical application of Python, Machine Learning, Time-Series Forecasting, and Streamlit in solving a real-world inventory management problem.

