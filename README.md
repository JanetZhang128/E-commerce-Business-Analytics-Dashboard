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

## Configuration Options

### Dashboard Configuration
The Streamlit dashboard automatically detects available years in your data and provides intuitive filters for:

- **Target Year**: Primary year for analysis
- **Comparison Year**: Baseline year for trend calculations
- **Period Selection**: 
  - Full Year
  - Q1 (Jan-Mar), Q2 (Apr-Jun), Q3 (Jul-Sep), Q4 (Oct-Dec)
  - H1 (Jan-Jun), H2 (Jul-Dec)

### Notebook Configuration
For Jupyter notebook analysis, modify the configuration section:

```python
# Analysis Configuration
TARGET_YEAR = 2023          # Year to analyze
COMPARISON_YEAR = 2022      # Year for comparison (optional)
MONTH_RANGE = None          # None for full year, or (start_month, end_month)

# Example configurations:
# MONTH_RANGE = (1, 12)     # Full year
# MONTH_RANGE = (10, 12)    # Q4 analysis  
# MONTH_RANGE = (4, 6)      # Q2 analysis
```

## Key Features

### Configurable Time Periods
- Analyze any year or month range
- Compare different time periods
- Flexible date filtering

### Comprehensive Metrics
- **Revenue Analysis**: Total revenue, growth rates, AOV trends
- **Product Performance**: Category analysis, revenue distribution  
- **Geographic Analysis**: State-level performance, market concentration
- **Customer Experience**: Delivery metrics, satisfaction scores, correlations
- **Operational Efficiency**: Order status tracking, fulfillment rates

### Professional Visualizations
- Monthly revenue trends with growth rates
- Product category performance charts
- Geographic choropleth maps
- Customer satisfaction analysis
- Operational metrics dashboards

## Module Documentation

### data_loader.py

Handles all data loading, cleaning, and preprocessing operations.

**Key Classes:**
- `EcommerceDataLoader`: Main data loading and processing class

**Key Functions:**
- `load_raw_data()`: Load CSV files into pandas DataFrames
- `clean_and_prepare_data()`: Process and clean data for analysis
- `filter_by_date_range()`: Filter data by configurable date ranges
- `add_delivery_metrics()`: Calculate delivery-related metrics

### business_metrics.py

Contains business logic for calculating metrics and creating visualizations.

**Key Classes:**
- `BusinessMetricsCalculator`: Calculate business performance metrics
- `BusinessVisualization`: Create professional business charts

**Key Functions:**
- `calculate_revenue_metrics()`: Comprehensive revenue analysis
- `analyze_product_performance()`: Product category performance
- `analyze_geographic_performance()`: Geographic sales analysis  
- `analyze_customer_experience()`: Customer satisfaction and delivery metrics

## Analysis Workflow

### 1. Data Preparation
- Automatic loading of all CSV files
- Data type conversions and cleaning
- Date parsing and period calculations
- Merged dataset creation

### 2. Business Metrics Calculation
- Revenue and growth rate calculations
- Product category performance analysis
- Geographic distribution analysis
- Customer experience correlation analysis

### 3. Visualization and Insights
- Professional chart generation
- Executive summary creation
- Key insights identification
- Actionable recommendations

## Customization Guide

### Adding New Metrics

To add custom business metrics:

1. **Add calculation function to BusinessMetricsCalculator:**
```python
def calculate_custom_metric(self, year, **kwargs):
    # Your calculation logic here
    return custom_metrics_dict
```

2. **Add visualization to BusinessVisualization:**
```python
def plot_custom_chart(self, data, year):
    # Your visualization logic here
    return fig
```

3. **Call in notebook:**
```python
custom_metrics = metrics_calc.calculate_custom_metric(TARGET_YEAR)
fig = viz.plot_custom_chart(custom_metrics, TARGET_YEAR)
```

### Modifying Time Periods

The framework supports various time period configurations:

```python
# Quarterly analysis
MONTH_RANGE = (1, 3)   # Q1
MONTH_RANGE = (4, 6)   # Q2
MONTH_RANGE = (7, 9)   # Q3
MONTH_RANGE = (10, 12) # Q4

# Seasonal analysis
MONTH_RANGE = (12, 2)  # Holiday season (Dec-Feb)
MONTH_RANGE = (6, 8)   # Summer season

# Custom periods
MONTH_RANGE = (3, 5)   # Spring months
```

### Adding New Data Sources

To integrate additional datasets:

1. **Add to data_loader.py:**
```python
# In load_raw_data method
datasets['new_data'] = 'new_dataset.csv'
```

2. **Create merge function:**
```python
def get_new_data_merged(self, sales_data):
    return pd.merge(sales_data, self.processed_data['new_data'], on='key')
```

3. **Use in analysis:**
```python
enhanced_data = data_loader.get_new_data_merged(sales_data)
```

## Running the Dashboard

### Streamlit Dashboard

1. **Activate Virtual Environment:**
```bash
cd "E-commerce Business Analytics Dashboard"
source venv/bin/activate
```

2. **Install Streamlit (if not already installed):**
```bash
pip install streamlit
```

3. **Launch Dashboard:**
```bash
streamlit run streamlit_dashboard.py
```

4. **Access Dashboard:**
- Open your browser to `http://localhost:8501`
- Use the date filter controls in the header
- All charts will update automatically based on your selections

### Dashboard Troubleshooting

**Common Issues:**

- **"ModuleNotFoundError"**: Ensure virtual environment is activated and all dependencies are installed
- **"FileNotFoundError"**: Verify that `ecommerce_data/` directory exists with CSV files
- **Port Already in Use**: Use `streamlit run streamlit_dashboard.py --server.port 8502`
- **Data Loading Issues**: Check that CSV files are properly formatted and accessible

**Performance Tips:**
- Dashboard data is cached for improved performance
- First load may take longer while processing data
- Use smaller date ranges for faster rendering with large datasets

## Business Applications

### Executive Reporting
- **Real-time Dashboards**: Live business performance monitoring
- **Monthly/quarterly Reviews**: Automated report generation
- **Year-over-year Analysis**: Trend identification and forecasting
- **Board Presentations**: Professional visualizations ready for executive meetings

### Operational Planning
- **Product Strategy**: Data-driven category performance insights
- **Geographic Expansion**: Market opportunity identification
- **Customer Experience**: Service quality optimization
- **Resource Allocation**: Performance-based investment decisions

### Marketing Strategy
- **Market Segmentation**: Regional and product-based targeting
- **Customer Journey**: Satisfaction correlation analysis
- **Campaign Planning**: Historical performance benchmarking
- **ROI Analysis**: Channel and category effectiveness measurement

## Technical Requirements

- **Python 3.7+**
- **Pandas 1.5.0+** for data manipulation
- **Matplotlib/Seaborn** for static visualizations  
- **Plotly 5.0.0+** for interactive charts
- **Jupyter Notebook** for interactive analysis

## Data Requirements

The analysis expects CSV files with the following structure:

- **orders_dataset.csv**: Order information with timestamps and status
- **order_items_dataset.csv**: Item-level details with pricing
- **products_dataset.csv**: Product information with categories
- **customers_dataset.csv**: Customer geographic information
- **order_reviews_dataset.csv**: Customer satisfaction ratings

## Support and Maintenance

### Common Issues

**"Module not found" errors:**
```bash
pip install -r requirements.txt
```

**Date parsing issues:**
- Ensure timestamp columns are in ISO format
- Check for missing or invalid dates

**Performance with large datasets:**
- Consider sampling for initial analysis
- Use date filtering to reduce data size
- Monitor memory usage

### Best Practices

1. **Always backup original data** before running analysis
2. **Test with small date ranges** before full analysis
3. **Validate metrics** against known business numbers
4. **Document custom modifications** for future reference
5. **Regular updates** of dependencies for security

## Contributing

This framework is designed to be extended and customized. When making modifications:

1. **Follow existing code patterns** and documentation standards
2. **Add docstrings** to new functions and classes
3. **Update README** with new features or requirements
4. **Test thoroughly** with different date ranges and datasets

## License

This project is designed for business analytics and internal use. Modify and distribute according to your organization's policies.

---

**Version**: 1.0  
**Last Updated**: 2024  
**Created by**: E-commerce Analytics Team

For questions or support, please refer to the notebook documentation or contact the analytics team.