"""
E-commerce Business Analytics Streamlit Dashboard

A professional dashboard for comprehensive e-commerce business intelligence
with configurable date ranges and interactive visualizations.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, date
import calendar
from data_loader import EcommerceDataLoader, load_and_prepare_data
from business_metrics import BusinessMetricsCalculator
from dashboard_utils import DashboardUtils

# Page configuration
st.set_page_config(
    page_title="E-commerce Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f2937;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
        border: 1px solid #e5e7eb;
        height: 150px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    .metric-title {
        font-size: 0.875rem;
        color: #6b7280;
        font-weight: 500;
        margin-bottom: 0.5rem;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #1f2937;
        margin-bottom: 0.25rem;
    }
    .metric-trend {
        font-size: 0.875rem;
        font-weight: 500;
    }
    .trend-positive {
        color: #059669;
    }
    .trend-negative {
        color: #dc2626;
    }
    .chart-container {
        background: white;
        border-radius: 0.5rem;
        padding: 1.5rem;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
        border: 1px solid #e5e7eb;
        height: 400px;
    }
    .bottom-card {
        background: white;
        padding: 2rem;
        border-radius: 0.5rem;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
        border: 1px solid #e5e7eb;
        height: 180px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
    }
    .card-title {
        font-size: 1.125rem;
        font-weight: 600;
        color: #1f2937;
        margin-bottom: 1rem;
    }
    .large-number {
        font-size: 3rem;
        font-weight: 700;
        color: #1f2937;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        font-size: 0.875rem;
        color: #6b7280;
        margin-bottom: 0.5rem;
    }
    .stars {
        color: #f59e0b;
        font-size: 1.5rem;
        margin-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_dashboard_data():
    """Load and cache the data for the dashboard"""
    data_loader, processed_data = load_and_prepare_data()
    return data_loader, processed_data

def format_currency(value):
    """Format currency values for display"""
    if value >= 1_000_000:
        return f"${value/1_000_000:.1f}M"
    elif value >= 1_000:
        return f"${value/1_000:.0f}K"
    else:
        return f"${value:.0f}"

def format_number(value):
    """Format large numbers for display"""
    if value >= 1_000_000:
        return f"{value/1_000_000:.1f}M"
    elif value >= 1_000:
        return f"{value/1_000:.0f}K"
    else:
        return f"{value:.0f}"

def get_trend_indicator(current, previous):
    """Get trend indicator arrow and color"""
    if previous == 0:
        return "", "trend-neutral"
    
    change = ((current - previous) / previous) * 100
    if change > 0:
        return f"↗ +{change:.2f}%", "trend-positive"
    else:
        return f"↘ {change:.2f}%", "trend-negative"

def create_revenue_trend_chart(data_loader, target_year, comparison_year, month_range):
    """Create revenue trend line chart with comparison"""
    sales_delivered = data_loader.filter_delivered_orders(data_loader.processed_data['sales'])
    
    # Current period data
    if month_range:
        current_data = data_loader.filter_by_date_range(
            sales_delivered, target_year, target_year, month_range[0], month_range[1]
        )
    else:
        current_data = data_loader.filter_by_date_range(sales_delivered, target_year, target_year)
    
    current_monthly = current_data.groupby('month')['price'].sum().reset_index()
    current_monthly['period'] = f'{target_year}'
    
    # Comparison period data
    if month_range:
        comparison_data = data_loader.filter_by_date_range(
            sales_delivered, comparison_year, comparison_year, month_range[0], month_range[1]
        )
    else:
        comparison_data = data_loader.filter_by_date_range(sales_delivered, comparison_year, comparison_year)
    
    comparison_monthly = comparison_data.groupby('month')['price'].sum().reset_index()
    comparison_monthly['period'] = f'{comparison_year}'
    
    # Create chart
    fig = go.Figure()
    
    # Current period - solid line
    fig.add_trace(go.Scatter(
        x=current_monthly['month'],
        y=current_monthly['price'],
        mode='lines+markers',
        name=f'{target_year}',
        line=dict(color='#3b82f6', width=3),
        marker=dict(size=6)
    ))
    
    # Comparison period - dashed line
    fig.add_trace(go.Scatter(
        x=comparison_monthly['month'],
        y=comparison_monthly['price'],
        mode='lines+markers',
        name=f'{comparison_year}',
        line=dict(color='#6b7280', width=2, dash='dash'),
        marker=dict(size=4)
    ))
    
    fig.update_layout(
        title="Monthly Revenue Trend",
        xaxis_title="Month",
        yaxis_title="Revenue",
        height=350,
        showlegend=True,
        plot_bgcolor='white',
        xaxis=dict(
            gridcolor='#f3f4f6',
            showgrid=True,
            tickmode='array',
            tickvals=list(range(1, 13)),
            ticktext=[calendar.month_abbr[i] for i in range(1, 13)]
        ),
        yaxis=dict(
            gridcolor='#f3f4f6',
            showgrid=True,
            tickformat='$.0s'
        ),
        margin=dict(l=0, r=0, t=40, b=0)
    )
    
    return fig

def create_category_chart(data_loader, target_year, month_range):
    """Create top 10 categories bar chart"""
    sales_delivered = data_loader.filter_delivered_orders(data_loader.processed_data['sales'])
    
    if month_range:
        period_data = data_loader.filter_by_date_range(
            sales_delivered, target_year, target_year, month_range[0], month_range[1]
        )
    else:
        period_data = data_loader.filter_by_date_range(sales_delivered, target_year, target_year)
    
    sales_with_categories = data_loader.get_product_categories_data(period_data)
    category_revenue = sales_with_categories.groupby('product_category_name')['price'].sum().sort_values(ascending=True).tail(10)
    
    # Create color gradient
    colors = [f'rgba(59, 130, 246, {0.3 + (i * 0.07)})' for i in range(len(category_revenue))]
    
    fig = go.Figure(go.Bar(
        x=category_revenue.values,
        y=category_revenue.index,
        orientation='h',
        marker_color=colors,
        text=[format_currency(v) for v in category_revenue.values],
        textposition='outside'
    ))
    
    fig.update_layout(
        title="Top 10 Product Categories",
        xaxis_title="Revenue",
        height=350,
        plot_bgcolor='white',
        xaxis=dict(
            gridcolor='#f3f4f6',
            showgrid=True,
            tickformat='$.0s'
        ),
        yaxis=dict(gridcolor='#f3f4f6'),
        margin=dict(l=0, r=0, t=40, b=0)
    )
    
    return fig

def create_choropleth_map(data_loader, target_year, month_range):
    """Create US choropleth map for revenue by state"""
    sales_delivered = data_loader.filter_delivered_orders(data_loader.processed_data['sales'])
    
    if month_range:
        period_data = data_loader.filter_by_date_range(
            sales_delivered, target_year, target_year, month_range[0], month_range[1]
        )
    else:
        period_data = data_loader.filter_by_date_range(sales_delivered, target_year, target_year)
    
    sales_with_geo = data_loader.get_customer_geographic_data(period_data)
    state_revenue = sales_with_geo.groupby('customer_state')['price'].sum().reset_index()
    
    fig = px.choropleth(
        state_revenue,
        locations='customer_state',
        color='price',
        locationmode='USA-states',
        scope='usa',
        title='Revenue by State',
        color_continuous_scale='Blues',
        labels={'price': 'Revenue'}
    )
    
    fig.update_layout(
        height=350,
        margin=dict(l=0, r=0, t=40, b=0),
        coloraxis_colorbar=dict(
            tickformat='$.0s'
        )
    )
    
    return fig

def create_satisfaction_delivery_chart(data_loader, target_year, month_range):
    """Create satisfaction vs delivery time bar chart"""
    sales_delivered = data_loader.filter_delivered_orders(data_loader.processed_data['sales'])
    
    if month_range:
        period_data = data_loader.filter_by_date_range(
            sales_delivered, target_year, target_year, month_range[0], month_range[1]
        )
    else:
        period_data = data_loader.filter_by_date_range(sales_delivered, target_year, target_year)
    
    period_data = data_loader.add_delivery_metrics(period_data)
    sales_with_reviews = data_loader.get_sales_with_reviews(period_data)
    
    order_level = sales_with_reviews.groupby('order_id').agg({
        'delivery_category': 'first',
        'review_score': 'first'
    }).reset_index()
    
    delivery_satisfaction = order_level.groupby('delivery_category')['review_score'].mean().reset_index()
    
    # Sort by delivery speed
    order = ['1-3 days', '4-7 days', '8+ days']
    delivery_satisfaction = delivery_satisfaction.set_index('delivery_category').reindex(order).reset_index()
    
    fig = go.Figure(go.Bar(
        x=delivery_satisfaction['delivery_category'],
        y=delivery_satisfaction['review_score'],
        marker_color='#3b82f6',
        text=[f'{v:.2f}' for v in delivery_satisfaction['review_score']],
        textposition='outside'
    ))
    
    fig.update_layout(
        title="Average Review Score by Delivery Time",
        xaxis_title="Delivery Time",
        yaxis_title="Average Review Score",
        height=350,
        plot_bgcolor='white',
        yaxis=dict(range=[0, 5], gridcolor='#f3f4f6', showgrid=True),
        xaxis=dict(gridcolor='#f3f4f6'),
        margin=dict(l=0, r=0, t=40, b=0)
    )
    
    return fig

def main():
    """Main dashboard application"""
    
    # Load data
    data_loader, processed_data = load_dashboard_data()
    metrics_calc = BusinessMetricsCalculator(data_loader)
    
    # Header section
    header_col1, header_col2 = st.columns([2, 1])
    
    with header_col1:
        st.markdown('<h1 class="main-header">E-commerce Analytics Dashboard</h1>', unsafe_allow_html=True)
    
    with header_col2:
        st.markdown("### Date Range Filter")
        
        # Get available years from data
        available_years = sorted(processed_data['sales']['year'].unique(), reverse=True)
        
        # Set default year to 2023 if available, otherwise use first available year
        default_target_idx = 0
        if 2023 in available_years:
            default_target_idx = available_years.index(2023)
        
        target_year = st.selectbox("Target Year", available_years, index=default_target_idx)
        comparison_year = st.selectbox("Comparison Year", available_years, 
                                     index=1 if len(available_years) > 1 else 0)
        
        # Period filter options
        period_options = {
            "Full Year": None,
            "Q1 (Jan-Mar)": (1, 3),
            "Q2 (Apr-Jun)": (4, 6),
            "Q3 (Jul-Sep)": (7, 9),
            "Q4 (Oct-Dec)": (10, 12),
            "H1 (Jan-Jun)": (1, 6),
            "H2 (Jul-Dec)": (7, 12)
        }
        
        selected_period = st.selectbox("Period", list(period_options.keys()))
        period_range = period_options[selected_period]
        
        # Individual month filters
        month_names = ["All Months"] + [calendar.month_name[i] for i in range(1, 13)]
        start_month = st.selectbox("Start Month", month_names, index=0)
        end_month = st.selectbox("End Month", month_names, index=0)
        
        # Determine final month range based on filters
        if start_month != "All Months" and end_month != "All Months":
            start_idx = month_names.index(start_month)
            end_idx = month_names.index(end_month)
            month_range = (start_idx, end_idx)
        elif start_month != "All Months":
            start_idx = month_names.index(start_month)
            month_range = (start_idx, 12)
        elif end_month != "All Months":
            end_idx = month_names.index(end_month)
            month_range = (1, end_idx)
        else:
            month_range = period_range
    
    st.markdown("---")
    
    # Calculate metrics
    revenue_metrics = metrics_calc.calculate_revenue_metrics(
        year=target_year,
        comparison_year=comparison_year,
        month_range=month_range
    )
    
    # KPI Row - 4 cards
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
    
    with kpi_col1:
        trend_text, trend_class = get_trend_indicator(
            revenue_metrics['total_revenue'], 
            revenue_metrics.get('previous_revenue', 0)
        )
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Total Revenue</div>
            <div class="metric-value">{format_currency(revenue_metrics['total_revenue'])}</div>
            <div class="metric-trend {trend_class}">{trend_text}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with kpi_col2:
        monthly_growth = metrics_calc.calculate_monthly_growth_trend(target_year)
        avg_growth = monthly_growth['growth_rate'].mean()
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Monthly Growth</div>
            <div class="metric-value">{avg_growth:.2f}%</div>
            <div class="metric-trend {'trend-positive' if avg_growth >= 0 else 'trend-negative'}">
                {'↗' if avg_growth >= 0 else '↘'} Average MoM
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with kpi_col3:
        trend_text, trend_class = get_trend_indicator(
            revenue_metrics['average_order_value'], 
            revenue_metrics.get('previous_aov', 0)
        )
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Average Order Value</div>
            <div class="metric-value">{format_currency(revenue_metrics['average_order_value'])}</div>
            <div class="metric-trend {trend_class}">{trend_text}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with kpi_col4:
        trend_text, trend_class = get_trend_indicator(
            revenue_metrics['total_orders'], 
            revenue_metrics.get('previous_orders', 0)
        )
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Total Orders</div>
            <div class="metric-value">{format_number(revenue_metrics['total_orders'])}</div>
            <div class="metric-trend {trend_class}">{trend_text}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Charts Grid - 2x2 layout
    chart_row1_col1, chart_row1_col2 = st.columns(2)
    chart_row2_col1, chart_row2_col2 = st.columns(2)
    
    with chart_row1_col1:
        revenue_chart = create_revenue_trend_chart(data_loader, target_year, comparison_year, month_range)
        st.plotly_chart(revenue_chart, use_container_width=True, config={'displayModeBar': False})
    
    with chart_row1_col2:
        category_chart = create_category_chart(data_loader, target_year, month_range)
        st.plotly_chart(category_chart, use_container_width=True, config={'displayModeBar': False})
    
    with chart_row2_col1:
        choropleth_map = create_choropleth_map(data_loader, target_year, month_range)
        st.plotly_chart(choropleth_map, use_container_width=True, config={'displayModeBar': False})
    
    with chart_row2_col2:
        satisfaction_chart = create_satisfaction_delivery_chart(data_loader, target_year, month_range)
        st.plotly_chart(satisfaction_chart, use_container_width=True, config={'displayModeBar': False})
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Bottom Row - 2 cards
    bottom_col1, bottom_col2 = st.columns(2)
    
    # Calculate customer experience metrics
    experience_metrics = metrics_calc.analyze_customer_experience(target_year, month_range)
    
    with bottom_col1:
        avg_delivery = experience_metrics['delivery_metrics']['avg_delivery_days']
        # Simple trend indicator (could be enhanced with comparison period)
        trend_color = "trend-positive" if avg_delivery <= 7 else "trend-negative"
        trend_arrow = "↗" if avg_delivery <= 7 else "↘"
        
        st.markdown(f"""
        <div class="bottom-card">
            <div class="card-title">Average Delivery Time</div>
            <div class="large-number">{avg_delivery:.1f}</div>
            <div class="subtitle">days</div>
            <div class="metric-trend {trend_color}">{trend_arrow} Delivery Performance</div>
        </div>
        """, unsafe_allow_html=True)
    
    with bottom_col2:
        avg_review = experience_metrics['review_metrics']['avg_review_score']
        stars = "★" * int(avg_review) + "☆" * (5 - int(avg_review))
        
        st.markdown(f"""
        <div class="bottom-card">
            <div class="card-title">Customer Satisfaction</div>
            <div class="large-number">{avg_review:.2f}</div>
            <div class="stars">{stars}</div>
            <div class="subtitle">Average Review Score</div>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()