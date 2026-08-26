# 📊 AI Business Intelligence Platform

> **Smart Business Analytics • AI Insights • Decision Support • Forecasting**

A web-based **AI Business Intelligence Platform** that allows users to upload their own business datasets, analyze business performance, discover actionable insights, detect anomalies, generate forecasts, and receive AI-assisted business recommendations.

The platform is designed for **students, analysts, professionals, business users, and organizations** who want to turn raw business data into meaningful insights through an interactive dashboard.

---

## 🚀 Live Demo

🌐 **Streamlit Application:**
https://ai-business-intelligence-platform20.streamlit.app/

💻 **GitHub Repository:**
https://github.com/meghanasuresh870/AI_Business_Intelligence_Platform

---

## 🎯 Project Overview

Traditional business analysis often requires users to manually clean datasets, calculate KPIs, create visualizations, identify trends, and interpret business performance.

This platform brings these activities together into a single application.

Users can:

* Create an account and securely log in
* Upload CSV or Excel datasets
* Store datasets under their own user account
* Validate and profile datasets
* Automatically detect data structures
* Clean and transform data
* Generate dynamic KPIs
* Analyze sales, profit, quantity, customers, and orders
* Visualize business trends
* Generate AI-powered business insights
* Detect unusual changes and anomalies
* Generate future forecasts
* Receive decision-support recommendations
* Ask business questions using the platform

---

## ✨ Key Features

### 🔐 Authentication & User Management

* User registration and login
* Password hashing
* Role-based user management
* Session-based authentication
* Logout functionality
* User-specific dataset access

### 📂 Dataset Management

* Upload CSV files
* Upload Excel (`.xlsx`) files
* Dataset validation
* Dataset preview
* Dataset profiling
* User-based dataset ownership
* Dataset selection
* Dataset storage in PostgreSQL
* Duplicate dataset detection

### 🧹 Data Processing

The platform automatically performs data preparation tasks such as:

* Data validation
* Missing-value analysis
* Duplicate detection
* Date-column detection
* Numeric-column detection
* Categorical-column detection
* Feature engineering
* Business-column detection

### 📊 Business Analytics

The platform provides interactive analysis for:

* Sales
* Profit
* Quantity
* Customers
* Orders
* Categories
* Regions
* Products
* Cities
* Discounts
* Time-based performance

### 📈 Dynamic KPIs

KPIs are generated dynamically according to the selected dataset.

Examples include:

* Total Sales
* Total Profit
* Total Quantity
* Number of Customers
* Number of Orders
* Profit Margin
* Dataset Rows
* Dataset Columns

### 📊 Interactive Visualizations

The dashboard provides visual analysis including:

* Sales by Category
* Sales by Region
* Profit by Category
* Monthly Sales Trends
* Top Products by Sales
* Dynamic business analysis

### 🤖 AI Business Insights

The platform automatically identifies important business patterns such as:

* Highest-performing category
* Highest-performing region
* Highest-profit region
* Lowest-profit category
* Average discount
* Overall profit margin
* Business performance observations

### 🧠 AI Decision Support

The decision-support module converts analytical results into understandable business recommendations.

Examples include:

* Strongest category
* Weakest category
* Strongest region
* Region requiring attention
* Discount-related observations
* Profit-margin recommendations

### 🚨 Dynamic Anomaly Detection

Users can select:

* Date column
* Business metric

The system detects unusual changes or patterns in the selected metric.

### 🔮 Dynamic Forecasting

The forecasting module supports:

* Date-column selection
* Metric selection
* Future-period prediction
* Forecast trend visualization

The current dashboard demonstrates **6-month forecasting**.

### 💬 Business Question Answering

Users can ask business-related questions about:

* Sales
* Profit
* Customers
* Orders
* Categories
* Regions
* Discounts
* Forecasting
* Anomalies
* Business recommendations

---

## 🏗️ System Architecture

```text
                    ┌──────────────────────────┐
                    │        User              │
                    └────────────┬─────────────┘
                                 │
                                 ▼
                    ┌──────────────────────────┐
                    │   Streamlit Frontend     │
                    │   Dashboard / UI         │
                    └────────────┬─────────────┘
                                 │
             ┌───────────────────┼───────────────────┐
             ▼                   ▼                   ▼
      Authentication      Dataset Management   Analytics Layer
             │                   │                   │
             ▼                   ▼                   ▼
       User Account       Upload / Validate      KPIs / EDA
                           / Profile             AI Insights
                                                   │
                                                   ▼
                                          Decision Support
                                                   │
                                                   ▼
                                          Anomaly Detection
                                                   │
                                                   ▼
                                             Forecasting
                                 │
                                 ▼
                    ┌──────────────────────────┐
                    │      PostgreSQL          │
                    │       Database           │
                    └──────────────────────────┘
```

---

## 🛠️ Technology Stack

### Frontend / Application

* Python
* Streamlit

### Data Processing

* Pandas
* NumPy

### Database

* PostgreSQL
* SQLAlchemy
* Psycopg2

### Machine Learning / Analytics

* Scikit-learn
* Statistical and analytical techniques
* Time-series forecasting

### Visualization

* Streamlit charts
* Matplotlib
* Plotly / visualization libraries used by the application

### Authentication

* Password hashing
* Session management
* Role-based access

### Deployment

* GitHub
* Streamlit Community Cloud
* PostgreSQL database

---

## 📁 Project Structure

```text
AI_Business_Intelligence_Platform/
│
├── app.py
│
├── database/
│   └── connection.py
│
├── models/
│   ├── sales_forecasting.py
│   └── dynamic_anomaly.py
│
├── utils/
│   ├── ai_insights.py
│   ├── auth.py
│   ├── auth_ui.py
│   ├── business_qa.py
│   ├── column_detector.py
│   ├── column_mapping.py
│   ├── data_cleaner.py
│   ├── data_validator.py
│   ├── database_loader.py
│   ├── dataset_manager.py
│   ├── dataset_profile.py
│   ├── dataset_selector.py
│   ├── decision_engine.py
│   ├── dynamic_kpi.py
│   ├── feature_engineering.py
│   └── upload_ui.py
│
├── requirements.txt
├── README.md
└── ...
```

> The exact project structure may evolve as additional features are developed.

---

# 📊 Dataset Guidelines

## Supported File Types

The platform currently supports:

* `.csv`
* `.xlsx`

### Recommended Dataset Characteristics

The platform is designed for **structured business datasets**.

For the best results, datasets may contain some of the following columns:

```text
Date
Sales
Profit
Quantity
Category
Sub-Category
Region
City
Customer
Product
Discount
Order
```

A dataset does **not** need to contain all these columns.

The platform dynamically detects available columns and performs analysis based on the data provided.

---

## 📌 Recommended Dataset Types

Users can experiment with datasets such as:

### Retail / Superstore

Examples:

* Superstore Sales
* Retail Sales
* Store Sales

### E-Commerce

Examples:

* Online Sales
* Customer Orders
* Product Sales
* E-commerce Transactions

### Business Performance

Examples:

* Regional Sales
* Product Performance
* Monthly Revenue
* Profit Analysis

### Customer Analytics

Examples:

* Customer Purchases
* Customer Orders
* Customer Segmentation Data

### Financial / Business Data

Examples:

* Revenue datasets
* Expense datasets
* Profit/Loss datasets
* Business transaction datasets

---

## 🧪 Tested Dataset

The application has been tested using the **Superstore dataset** containing approximately:

* 9,994 rows
* 21 original columns

The dataset includes business fields such as:

* Sales
* Profit
* Category
* Region
* Quantity
* Discount
* Order Date
* Ship Date
* Product
* Customer
* City
* State

This dataset is a good example for demonstrating the platform's analytics capabilities.

---

# 🔒 Dataset & Security Precautions

Please do **not** upload sensitive or confidential information.

Avoid uploading:

* Passwords
* API keys
* Authentication tokens
* Bank account information
* Credit/debit card information
* Highly sensitive personal information
* Confidential company information
* Private customer records

Use anonymized or publicly available datasets whenever possible.

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/meghanasuresh870/AI_Business_Intelligence_Platform.git
```

```bash
cd AI_Business_Intelligence_Platform
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🗄️ Database Configuration

The application uses **PostgreSQL** for persistent storage.

Database connection settings should be stored securely using environment variables or Streamlit secrets.

Do not commit passwords, database credentials, API keys, or other secrets to GitHub.

---

# ▶️ Run the Application Locally

After configuring the database:

```bash
streamlit run app.py
```

The application will open in your browser.

---

# 🌐 Deployment

The project is deployed using:

* GitHub for source-code management
* Streamlit Community Cloud for application hosting
* PostgreSQL for database storage

### Live Application

https://ai-business-intelligence-platform20.streamlit.app/

---

# 🔄 Application Workflow

```text
User Registration / Login
          ↓
User Dashboard
          ↓
Upload Dataset
          ↓
Dataset Validation
          ↓
Dataset Profiling
          ↓
Data Cleaning
          ↓
Feature Engineering
          ↓
Dynamic KPI Generation
          ↓
Business Analytics
          ↓
AI Insights
          ↓
Anomaly Detection
          ↓
Decision Support
          ↓
Forecasting
          ↓
Business Question Answering
```

---

# 🔐 User-Based Dataset Management

Datasets are associated with the **user who uploaded them**.

The current architecture does not require company-based dataset ownership.

This allows:

* Students to use personal datasets
* Individual analysts to upload datasets
* Professionals to analyze business data
* Different users to maintain their own datasets

A logged-in user can access datasets belonging to that user.

---

# 📈 Example Business Insights

Using a suitable business dataset, the platform can identify insights such as:

```text
Highest Sales Category
Highest Profit Category
Best Performing Region
Lowest Profit Category
Average Discount
Overall Profit Margin
Top Products
Top Cities
Sales Trends
Unusual Metric Changes
Future Sales Forecast
```

---

# 🎯 Project Objectives

The main objectives of this project are to:

1. Simplify business data analysis.
2. Reduce manual data-processing effort.
3. Provide dynamic business KPIs.
4. Generate understandable AI-assisted insights.
5. Detect unusual business patterns.
6. Support future sales forecasting.
7. Provide actionable business recommendations.
8. Allow users to analyze their own datasets.

---

# 🚀 Future Enhancements

Possible future improvements include:

* Advanced machine-learning models
* More forecasting algorithms
* Natural-language analytics
* Automated report generation
* PDF / Excel report export
* Email alerts
* Advanced dashboards
* More anomaly-detection techniques
* Advanced customer segmentation
* Recommendation systems
* Cloud-scale data processing
* Additional database and authentication enhancements

---

# 📸 Screenshots

Add screenshots of the following sections to showcase the project:

1. Login / Signup
2. Dashboard
3. Dataset Upload
4. Dataset Profile
5. KPI Dashboard
6. Business Charts
7. AI Insights
8. Decision Support
9. Anomaly Detection
10. Forecasting
11. Business Q&A

---

# 👩‍💻 Author

**Meghana Kolla**

AI / Data Analytics Project

---

## ⭐ Project Links

🌐 **Live Demo:**
https://ai-business-intelligence-platform20.streamlit.app/

💻 **GitHub:**
https://github.com/meghanasuresh870/AI_Business_Intelligence_Platform

---

## 📜 License

This project is developed for educational, portfolio, and demonstration purposes.

```
