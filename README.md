# E-commerce Business Analytics Dashboard

A comprehensive, configurable analytics framework for e-commerce business intelligence featuring both Jupyter notebook analysis and an interactive Streamlit dashboard.

## Overview

This refactored analytics dashboard provides a structured approach to analyzing e-commerce performance across multiple dimensions including revenue, product performance, geographic analysis, customer experience, and operational metrics.

### Key Improvements from Original Analysis

- **Modular Architecture**: Separated data loading, business logic, and visualization concerns
- **Configurable Analysis**: Easy switching between different time periods and comparison scenarios  
- **Reusable Components**: Functions can be applied to different datasets and time ranges
- **Professional Visualizations**: Consistent styling and business-appropriate chart designs
- **Comprehensive Documentation**: Clear structure with business context and insights

## Dashboard Preview

![E-commerce Analytics Dashboard Preview](assets/dashboard-preview.png)

*Interactive dashboard with real-time filtering, KPI tracking, and business insights*

## Project Structure

```
E-commerce Business Analytics Dashboard/
│
├── streamlit_dashboard.py        # Main Streamlit dashboard application
├── dashboard_utils.py            # Dashboard utilities and styling
├── EDA_Refactored.ipynb          # Jupyter notebook analysis
├── data_loader.py                # Data loading and preprocessing
├── business_metrics.py           # Business metrics calculations
├── requirements.txt              # Python dependencies
├── README.md                     # This documentation
│
└── ecommerce_data/              # Data directory
    ├── orders_dataset.csv
    ├── order_items_dataset.csv
    ├── products_dataset.csv
    ├── customers_dataset.csv
    ├── order_reviews_dataset.csv
    └── order_payments_dataset.csv
```

## Quick Start

### 1. Environment Setup

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install required dependencies
pip install -r requirements.txt
```

### 2. Launch Dashboard Options

#### Option A: Interactive Streamlit Dashboard (Recommended)
```bash
# Launch the interactive dashboard
streamlit run streamlit_dashboard.py
```
The dashboard will open in your browser at `http://localhost:8501`

#### Option B: Jupyter Notebook Analysis
```bash
# Launch Jupyter notebook
jupyter notebook EDA_Refactored.ipynb
```

## Dashboard Features

### Streamlit Dashboard Layout

**Header Section:**
- **Title**: E-commerce Analytics Dashboard
- **Date Range Filter**: Global filter affecting all visualizations
  - Target Year selector
  - Comparison Year selector  
  - Period selector (Full Year, Q1-Q4, H1-H2)

**KPI Row (4 Cards):**
- Total Revenue with trend indicator
- Monthly Growth rate
- Average Order Value with trend indicator
- Total Orders with trend indicator

**Charts Grid (2x2 Layout):**
- **Revenue Trend**: Line chart comparing current vs previous period
- **Top Categories**: Top 10 product categories bar chart
- **Geographic Revenue**: US choropleth map by state
- **Customer Satisfaction**: Review scores by delivery time

**Bottom Row (2 Cards):**
- Average Delivery Time with performance indicator
- Customer Review Score with star rating

### Interactive Features

- **Real-time Filtering**: All charts update based on selected date range
- **Professional Styling**: Business-ready visualizations with consistent theming
- **Responsive Design**: Adapts to different screen sizes
- **Trend Indicators**: Color-coded arrows showing performance direction
- **Formatted Values**: Currency and numbers displayed as $300K, $2M format