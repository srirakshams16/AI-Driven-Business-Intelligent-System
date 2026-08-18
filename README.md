# AI Driven Business Intelligent System

## Overview
This project is an AI-powered Business Intelligence system designed for retail analytics. It combines data visualization and machine learning to support decision-making in sales, inventory and demand forecasting.

## Features
- Sales Dashboard with KPIs and trends
- Customer Insights and product performance
- Inventory monitoring and low stock detection
- Demand Forecasting using machine learning
- Product recommendation analysis

## Tech Stack
- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Scikit-learn

## Project Structure
AI_Driven_Business_Intelligent_System/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── data/
│ └── retail_data.csv
│
├── models/
│ └── demand_forecasting_model.pkl
│
├── pages/
│ ├── Sales_Dashboard.py
│ ├── Customer_Insights.py
│ ├── Demand_Forecasting.py
│ ├── Recommendations.py
│ └── Inventory.py
│
└── utils/
├── preprocess.py
├── charts.py
└── model_loader.py


## Setup Instructions

### 1. Clone the repository
git clone <your-repo-link>
cd AI_Driven_Business_Intelligent_System


### 2. Create virtual environment
python -m venv venv


### 3. Activate environment
venv\Scripts\activate


### 4. Install dependencies
pip install -r requirements.txt


### 5. Train the model
python train_model.py


### 6. Run the application
streamlit run app.py


## Dataset
Retail Sales, Promotions & Demand Forecasting dataset

## Future Improvements
- Advanced ML models (XGBoost, LSTM)
- Real-time data integration
- User authentication
- Deployment on cloud platforms