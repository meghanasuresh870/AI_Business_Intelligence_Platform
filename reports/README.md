# AI Business Intelligence & Decision Intelligence Platform

## 📊 Overview

The **AI Business Intelligence & Decision Intelligence Platform** is a dynamic business analytics application designed to help organizations analyze business datasets, monitor key performance indicators, identify trends and anomalies, generate AI-driven insights, forecast future performance, and support data-driven business decisions.

The platform supports **CSV and Excel datasets** and dynamically adapts its analysis based on the structure and available columns of the uploaded dataset.

## 🚀 Key Features

* 🔐 User Authentication and Role-Based Access
* 🏢 Company-Based Dataset Management
* 📂 CSV and Excel Dataset Upload
* 🗄️ PostgreSQL Database Integration
* 📊 Dynamic Dataset Selection
* 🧹 Automatic Data Validation and Processing
* 🔍 Automatic Column Detection
* 📈 Dynamic Business KPIs
* 📊 Sales and Profit Analysis
* 🌍 Category, Region and Dimension Analysis
* 📅 Date-Based Business Analysis
* 🏆 Top Product Analysis
* 🚨 Dynamic Anomaly Detection
* 🧠 AI Decision Support
* 🔮 Sales Forecasting
* 💬 Natural-Language Business Questions
* 📊 Interactive Streamlit Dashboard

## 🛠️ Technology Stack

| Technology   | Purpose                          |
| ------------ | -------------------------------- |
| Python       | Core programming                 |
| Streamlit    | Web application and dashboard    |
| Pandas       | Data processing                  |
| NumPy        | Numerical computation            |
| Scikit-learn | Machine Learning and forecasting |
| SQLAlchemy   | Database connectivity            |
| PostgreSQL   | Data storage                     |
| Matplotlib   | Data visualization               |
| Seaborn      | Statistical visualization        |
| Plotly       | Interactive visualization        |
| OpenPyXL     | Excel file processing            |

## 🏗️ Project Structure

```text
AI_Business_Intelligence_Platform/
│
├── assets/
├── dashboard/
├── data/
├── database/
├── frontend/
├── models/
├── notebooks/
├── reports/
├── tests/
├── utils/
│
├── .streamlit/
│   └── secrets.toml
│
├── .gitignore
├── README.md
├── requirements.txt
├── app.py
│
└── test_*.py
```

## 🔄 Application Workflow

```text
User Login
    ↓
Company Selection
    ↓
Upload Business Dataset
    ↓
PostgreSQL Database
    ↓
Select Dataset
    ↓
Automatic Data Validation
    ↓
Column Detection
    ↓
Dynamic KPI Analysis
    ↓
Business Visualizations
    ↓
Anomaly Detection
    ↓
AI Decision Support
    ↓
Sales Forecasting
    ↓
Business Questions & Insights
```

## 📂 Supported Datasets

The platform is designed to work with different business datasets rather than a single hard-coded dataset.

Examples include:

* Superstore Sales Dataset
* E-commerce Sales Dataset
* Retail Sales Dataset
* Online Retail Dataset
* Custom business datasets

The dashboard dynamically detects available date, numeric, and categorical columns and adjusts the analysis accordingly.

## 🗄️ Database

The application uses **PostgreSQL** for storing:

* Companies
* Users
* Dataset information
* Uploaded business data
* Dataset ownership and relationships

Business datasets are associated with a company and dataset ID, allowing users to upload and select different datasets independently.

## 📊 Dynamic Analytics

The platform automatically identifies relevant columns and generates business metrics such as:

* Total Sales
* Total Profit
* Total Quantity
* Customer Count
* Order Count
* Profit Margin
* Category Performance
* Regional Performance
* Product Performance

## 🚨 Anomaly Detection

The platform performs dynamic month-to-month analysis on selected numerical metrics and identifies unusual changes using statistical analysis.

## 🔮 Forecasting

The forecasting module uses available date and numerical metric columns to generate future business performance forecasts.

## 💡 AI Decision Support

The platform converts analytical results into business-oriented insights and recommendations, helping users identify:

* Strong-performing categories
* High-performing regions
* Low-performing segments
* Profitability concerns
* Discount-related observations
* Areas requiring further investigation

## 💬 Business Questions

Users can ask natural-language business questions related to:

* Sales
* Revenue
* Profit
* Customers
* Orders
* Categories
* Regions
* Discounts
* Forecasting
* Anomalies
* Business recommendations

## ▶️ Running the Application Locally

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd AI_Business_Intelligence_Platform
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure database credentials

Create:

```text
.streamlit/secrets.toml
```

Add the required PostgreSQL connection details.

### 5. Run the application

```bash
streamlit run app.py
```

## 🧪 Testing

The project includes tests for important application components such as:

* Authentication
* Database connectivity
* Dataset loading
* Dataset validation
* Column detection
* Dynamic KPI calculations
* Multiple dataset analysis

Example:

```bash
python test_database.py
```

## 🔒 Security

Sensitive credentials should never be committed to GitHub.

The following files are excluded using `.gitignore`:

```text
.streamlit/secrets.toml
.env
venv/
__pycache__/
```

## 🎯 Project Goal

The goal of this project is to build a **dynamic, scalable and intelligent business analytics platform** that can analyze different business datasets without relying on a hard-coded dashboard.

## 👩‍💻 Author

**Meghana Kolla**

BCA | Data Analytics | Data Science

---

⭐ If you find this project useful, consider giving the repository a star.
