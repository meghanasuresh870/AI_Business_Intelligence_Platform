# AI Business Intelligence Platform

An AI-powered business intelligence and decision-support platform that helps businesses analyze datasets, monitor key performance indicators, identify business trends, detect anomalies, generate insights, and support data-driven decision making.

## 🚀 Project Overview

The AI Business Intelligence Platform allows users to upload and analyze business datasets through an interactive Streamlit dashboard.

The platform integrates **Python, Streamlit, PostgreSQL, Neon Cloud Database, Machine Learning, Forecasting, and Dynamic Business Analytics** into a single application.

## ✨ Key Features

* 🔐 User Signup and Login
* 👥 Company-based User Management
* 📂 CSV and Excel Dataset Upload
* 🗄️ PostgreSQL / Neon Database Integration
* 📊 Dynamic Dataset Selection
* 🧹 Automatic Data Cleaning
* 🔍 Dataset Validation and Profiling
* 📈 Dynamic Business KPIs
* 📊 Interactive Sales and Profit Analysis
* 🌍 Regional and Category Analysis
* 🏆 Top Product Analysis
* 🤖 AI Business Insights
* 🧠 AI Decision Support
* 🚨 Dynamic Anomaly Detection
* 🔮 Sales Forecasting
* 💬 Natural Language Business Questions
* ☁️ Streamlit Cloud Deployment

## 🛠️ Technology Stack

### Programming

* Python

### Data Analysis

* Pandas
* NumPy

### Visualization

* Plotly
* Matplotlib
* Seaborn

### Machine Learning

* Scikit-learn
* Statsmodels

### Database

* PostgreSQL
* Neon PostgreSQL
* SQLAlchemy
* Psycopg2

### Application

* Streamlit

### Authentication

* bcrypt
* Argon2

### Development & Deployment

* Git
* GitHub
* Streamlit Cloud
* Neon Cloud Database

## 🏗️ Application Architecture

```text
User
  ↓
Streamlit Web Application
  ↓
Authentication
  ↓
Company / User Management
  ↓
Dataset Management
  ↓
Neon PostgreSQL
  ↓
Data Loading & Validation
  ↓
Data Cleaning & Feature Engineering
  ↓
Business Analytics
  ↓
AI Insights / Decision Support
  ↓
Forecasting / Anomaly Detection
  ↓
Interactive Dashboard
```

## 🗄️ Database Structure

The application uses PostgreSQL through Neon Cloud Database.

Main tables include:

* `companies`
* `users`
* `datasets`
* `business_data`

Dataset records are associated with companies and users, allowing company-specific dataset access.

## 📊 Dashboard Modules

### Dataset Management

Users can upload CSV or Excel business datasets and store them in the PostgreSQL database.

### Dataset Validation

The platform automatically identifies:

* Date columns
* Numeric columns
* Categorical columns
* Missing values
* Duplicate rows
* Dataset dimensions

### Dynamic KPIs

The dashboard dynamically calculates:

* Total Sales
* Total Profit
* Total Quantity
* Customers
* Orders
* Profit Margin

### Business Analytics

Users can analyze:

* Sales by Category
* Profit by Category
* Sales by Region
* Monthly Sales Trends
* Top Products
* Dynamic Business Dimensions

### AI Business Insights

The platform automatically generates insights such as:

* Highest sales category
* Highest sales region
* Highest profit region
* Lowest-profit category
* Average discount
* Overall profit margin

### AI Decision Support

The system generates business recommendations based on sales, profit, regional performance, category performance, and discount relationships.

### Anomaly Detection

The platform identifies unusual changes in business metrics such as sales over time.

### Forecasting

The application generates future sales forecasts using historical business data and time-series forecasting.

### Business Q&A

Users can ask business-related questions about:

* Sales
* Profit
* Customers
* Orders
* Categories
* Regions
* Discounts
* Forecasting
* Business recommendations

## 📁 Project Structure

```text
AI_Business_Intellligence_Platform/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── dashboard/
│   ├── dashboard.py
│   └── charts.py
│
├── database/
│   ├── connection.py
│   └── create_tables.py
│
├── models/
│   ├── sales_forecasting.py
│   └── dynamic_anomaly.py
│
├── utils/
│   ├── auth.py
│   ├── auth_ui.py
│   ├── data_cleaner.py
│   ├── data_loader.py
│   ├── database_loader.py
│   ├── dataset_manager.py
│   ├── dataset_selector.py
│   ├── dataset_profile.py
│   ├── data_validator.py
│   ├── dynamic_kpi.py
│   ├── feature_engineering.py
│   ├── ai_insights.py
│   ├── decision_engine.py
│   └── business_qa.py
│
└── data/
    └── datasets
```

## ⚙️ Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/meghanasuresh870/AI_Business_Intelligence_Platform.git
```

### 2. Navigate to the project

```bash
cd AI_Business_Intelligence_Platform
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the database

Create a `.env` file in the project root:

```text
DATABASE_URL=your_neon_postgresql_connection_string
```

Do not commit `.env` to GitHub.

### 7. Run the application

```bash
streamlit run app.py
```

## ☁️ Deployment

The application is deployed using:

* GitHub for source-code management
* Streamlit Cloud for application hosting
* Neon PostgreSQL for cloud database storage

The database connection is configured securely using Streamlit Secrets in the deployed application.

## 🔐 Security

* Database credentials are stored using environment variables / Streamlit Secrets.
* `.env` is excluded through `.gitignore`.
* User passwords are securely hashed.
* Dataset access is associated with company IDs.
* Local database credentials are not stored in source code.

## 📌 Current Dataset Example

The platform has been tested with the **Superstore dataset containing 9,994 rows and 21 original columns**.

The deployed application successfully loads the dataset from Neon PostgreSQL and performs dynamic analysis, KPI generation, visualization, anomaly detection, forecasting, and business decision support.

## 🎯 Project Objective

The main objective of this project is to build an end-to-end business intelligence platform that goes beyond traditional dashboards by combining:

**Data Management + Business Analytics + AI Insights + Decision Support + Forecasting**

into one interactive application.

## 👩‍💻 Author

**Meghana kolla**

BCA | Aspiring Data Analyst / Data Scientist

## 📄 License

This project is developed for educational, portfolio, and demonstration purposes.

