"""
Business Metrics Calculation Module for E-commerce Analytics

This module provides functions to calculate key business metrics including
revenue analysis, growth rates, customer metrics, product performance,
and operational metrics.
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, Tuple, List, Optional
import warnings

warnings.filterwarnings('ignore')

# Set consistent styling
plt.style.use('default')
sns.set_palette("husl")


class BusinessMetricsCalculator:
    """
    A class to calculate and visualize business metrics for e-commerce data.
    """
    
    def __init__(self, data_loader):
        """
        Initialize with a data loader instance.
        
        Args:
            data_loader: EcommerceDataLoader instance with processed data
        """
        self.data_loader = data_loader
        self.data = data_loader.processed_data
        
    def calculate_revenue_metrics(self, 
                                year: int, 
                                comparison_year: Optional[int] = None,
                                month_range: Optional[Tuple[int, int]] = None) -> Dict:
        """
        Calculate comprehensive revenue metrics for a given period.
        
        Args:
            year (int): Target year for analysis
            comparison_year (Optional[int]): Year to compare against
            month_range (Optional[Tuple[int, int]]): Month range (start_month, end_month)
            
        Returns:
            Dict: Dictionary containing revenue metrics
        """
        # Get delivered sales data
        sales_delivered = self.data_loader.filter_delivered_orders(self.data['sales'])
        
        # Filter for target period
        if month_range:
            target_data = self.data_loader.filter_by_date_range(
                sales_delivered, year, year, month_range[0], month_range[1]
            )
        else:
            target_data = self.data_loader.filter_by_date_range(
                sales_delivered, year, year
            )
        
        metrics = {
            'target_year': year,
            'total_revenue': target_data['price'].sum(),
            'total_orders': target_data['order_id'].nunique(),
            'total_items_sold': len(target_data),
            'average_order_value': target_data.groupby('order_id')['price'].sum().mean(),
            'average_item_price': target_data['price'].mean()
        }
        
        # Add comparison metrics if comparison year provided
        if comparison_year:
            if month_range:
                comparison_data = self.data_loader.filter_by_date_range(
                    sales_delivered, comparison_year, comparison_year, month_range[0], month_range[1]
                )
            else:
                comparison_data = self.data_loader.filter_by_date_range(
                    sales_delivered, comparison_year, comparison_year
                )
            
            prev_revenue = comparison_data['price'].sum()
            prev_orders = comparison_data['order_id'].nunique()
            prev_aov = comparison_data.groupby('order_id')['price'].sum().mean()
            
            metrics.update({
                'comparison_year': comparison_year,
                'revenue_growth_rate': ((metrics['total_revenue'] - prev_revenue) / prev_revenue) * 100,
                'order_growth_rate': ((metrics['total_orders'] - prev_orders) / prev_orders) * 100,
                'aov_growth_rate': ((metrics['average_order_value'] - prev_aov) / prev_aov) * 100,
                'previous_revenue': prev_revenue,
                'previous_orders': prev_orders,
                'previous_aov': prev_aov
            })
        
        return metrics
    
    def calculate_monthly_growth_trend(self, year: int) -> pd.DataFrame:
        """
        Calculate month-over-month growth for a specific year.
        
        Args:
            year (int): Year to analyze
            
        Returns:
            pd.DataFrame: Monthly revenue and growth rates
        """
        sales_delivered = self.data_loader.filter_delivered_orders(self.data['sales'])
        year_data = self.data_loader.filter_by_date_range(sales_delivered, year, year)
        
        monthly_revenue = year_data.groupby('month')['price'].sum().reset_index()
        monthly_revenue['growth_rate'] = monthly_revenue['price'].pct_change() * 100
        monthly_revenue['year'] = year
        
        return monthly_revenue
    
    def analyze_product_performance(self, 
                                  year: int,
                                  month_range: Optional[Tuple[int, int]] = None,
                                  top_n: int = 10) -> Dict:
        """
        Analyze product category performance.
        
        Args:
            year (int): Year to analyze
            month_range (Optional[Tuple[int, int]]): Month range filter
            top_n (int): Number of top categories to return
            
        Returns:
            Dict: Product performance metrics
        """
        sales_delivered = self.data_loader.filter_delivered_orders(self.data['sales'])
        
        if month_range:
            period_data = self.data_loader.filter_by_date_range(
                sales_delivered, year, year, month_range[0], month_range[1]
            )
        else:
            period_data = self.data_loader.filter_by_date_range(sales_delivered, year, year)
        
        # Get product categories data
        sales_with_categories = self.data_loader.get_product_categories_data(period_data)
        
        # Calculate category metrics
        category_metrics = sales_with_categories.groupby('product_category_name').agg({
            'price': ['sum', 'mean', 'count'],
            'order_id': 'nunique'
        }).round(2)
        
        category_metrics.columns = ['total_revenue', 'avg_item_price', 'items_sold', 'orders']
        category_metrics = category_metrics.sort_values('total_revenue', ascending=False)
        
        return {
            'top_categories': category_metrics.head(top_n),
            'category_revenue_share': (category_metrics['total_revenue'] / 
                                     category_metrics['total_revenue'].sum() * 100).round(2)
        }
    
    def analyze_geographic_performance(self, 
                                     year: int,
                                     month_range: Optional[Tuple[int, int]] = None,
                                     top_n: int = 10) -> Dict:
        """
        Analyze sales performance by geographic location.
        
        Args:
            year (int): Year to analyze
            month_range (Optional[Tuple[int, int]]): Month range filter
            top_n (int): Number of top states to return
            
        Returns:
            Dict: Geographic performance metrics
        """
        sales_delivered = self.data_loader.filter_delivered_orders(self.data['sales'])
        
        if month_range:
            period_data = self.data_loader.filter_by_date_range(
                sales_delivered, year, year, month_range[0], month_range[1]
            )
        else:
            period_data = self.data_loader.filter_by_date_range(sales_delivered, year, year)
        
        # Get geographic data
        sales_with_geo = self.data_loader.get_customer_geographic_data(period_data)
        
        # State-level analysis
        state_metrics = sales_with_geo.groupby('customer_state').agg({
            'price': 'sum',
            'order_id': 'nunique'
        }).round(2)
        state_metrics.columns = ['total_revenue', 'total_orders']
        state_metrics = state_metrics.sort_values('total_revenue', ascending=False)
        
        return {
            'top_states': state_metrics.head(top_n),
            'state_data_for_map': state_metrics.reset_index()
        }
    
    def analyze_customer_experience(self, 
                                  year: int,
                                  month_range: Optional[Tuple[int, int]] = None) -> Dict:
        """
        Analyze customer experience metrics including delivery and reviews.
        
        Args:
            year (int): Year to analyze
            month_range (Optional[Tuple[int, int]]): Month range filter
            
        Returns:
            Dict: Customer experience metrics
        """
        sales_delivered = self.data_loader.filter_delivered_orders(self.data['sales'])
        
        if month_range:
            period_data = self.data_loader.filter_by_date_range(
                sales_delivered, year, year, month_range[0], month_range[1]
            )
        else:
            period_data = self.data_loader.filter_by_date_range(sales_delivered, year, year)
        
        # Add delivery metrics
        period_data = self.data_loader.add_delivery_metrics(period_data)
        
        # Get review data
        sales_with_reviews = self.data_loader.get_sales_with_reviews(period_data)
        
        # Remove duplicates for order-level analysis
        order_level = sales_with_reviews.groupby('order_id').agg({
            'delivery_days': 'first',
            'delivery_category': 'first',
            'review_score': 'first'
        }).reset_index()
        
        # Calculate metrics
        delivery_metrics = {
            'avg_delivery_days': order_level['delivery_days'].mean(),
            'delivery_distribution': order_level['delivery_category'].value_counts().to_dict()
        }
        
        review_metrics = {
            'avg_review_score': order_level['review_score'].mean(),
            'review_distribution': order_level['review_score'].value_counts().sort_index().to_dict()
        }
        
        # Delivery vs Review correlation
        delivery_review = order_level.groupby('delivery_category')['review_score'].mean().to_dict()
        
        return {
            'delivery_metrics': delivery_metrics,
            'review_metrics': review_metrics,
            'delivery_review_correlation': delivery_review,
            'order_level_data': order_level
        }
    
    def analyze_order_status_distribution(self, year: int) -> Dict:
        """
        Analyze the distribution of order statuses.
        
        Args:
            year (int): Year to analyze
            
        Returns:
            Dict: Order status distribution
        """
        year_orders = self.data_loader.filter_by_date_range(self.data['orders'], year, year)
        status_dist = year_orders['order_status'].value_counts(normalize=True) * 100
        
        return {
            'status_distribution': status_dist.to_dict(),
            'status_counts': year_orders['order_status'].value_counts().to_dict()
        }


class BusinessVisualization:
    """
    A class to create business-focused visualizations.
    """
    
    def __init__(self, figsize: Tuple[int, int] = (12, 8)):
        """
        Initialize visualization settings.
        
        Args:
            figsize (Tuple[int, int]): Default figure size for matplotlib plots
        """
        self.figsize = figsize
        self.color_palette = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', 
                             '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf']
    
    def plot_monthly_revenue_trend(self, monthly_data: pd.DataFrame, year: int) -> plt.Figure:
        """
        Create a monthly revenue trend plot.
        
        Args:
            monthly_data (pd.DataFrame): Monthly revenue data
            year (int): Year being analyzed
            
        Returns:
            plt.Figure: Matplotlib figure object
        """
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=self.figsize, height_ratios=[2, 1])
        
        # Revenue trend
        ax1.plot(monthly_data['month'], monthly_data['price'], 
                marker='o', linewidth=2, markersize=6, color=self.color_palette[0])
        ax1.set_title(f'Monthly Revenue Trend - {year}', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Revenue ($)', fontsize=12)
        ax1.grid(True, alpha=0.3)
        ax1.ticklabel_format(style='plain', axis='y')
        
        # Growth rate
        ax2.bar(monthly_data['month'], monthly_data['growth_rate'], 
                color=self.color_palette[1], alpha=0.7)
        ax2.axhline(y=0, color='black', linestyle='-', alpha=0.3)
        ax2.set_title('Month-over-Month Growth Rate (%)', fontsize=12)
        ax2.set_xlabel('Month', fontsize=12)
        ax2.set_ylabel('Growth Rate (%)', fontsize=12)
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def plot_category_performance(self, category_data: pd.DataFrame, year: int) -> plt.Figure:
        """
        Create a product category performance chart.
        
        Args:
            category_data (pd.DataFrame): Category performance data
            year (int): Year being analyzed
            
        Returns:
            plt.Figure: Matplotlib figure object
        """
        fig, ax = plt.subplots(figsize=self.figsize)
        
        bars = ax.barh(category_data.index, category_data['total_revenue'], 
                      color=self.color_palette[:len(category_data)])
        
        ax.set_title(f'Revenue by Product Category - {year}', fontsize=14, fontweight='bold')
        ax.set_xlabel('Revenue ($)', fontsize=12)
        ax.ticklabel_format(style='plain', axis='x')
        
        # Add value labels on bars
        for bar, value in zip(bars, category_data['total_revenue']):
            ax.text(value, bar.get_y() + bar.get_height()/2, 
                   f'${value:,.0f}', ha='left', va='center', fontsize=10)
        
        plt.tight_layout()
        return fig
    
    def plot_geographic_choropleth(self, state_data: pd.DataFrame, year: int):
        """
        Create a choropleth map of revenue by state.
        
        Args:
            state_data (pd.DataFrame): State-level revenue data
            year (int): Year being analyzed
            
        Returns:
            plotly figure object
        """
        fig = px.choropleth(
            state_data,
            locations='customer_state',
            color='total_revenue',
            locationmode='USA-states',
            scope='usa',
            title=f'Revenue by State - {year}',
            color_continuous_scale='Reds',
            labels={'total_revenue': 'Revenue ($)'}
        )
        
        fig.update_layout(
            title_font_size=16,
            title_x=0.5,
            geo=dict(bgcolor='rgba(0,0,0,0)')
        )
        
        return fig
    
    def plot_delivery_vs_reviews(self, order_data: pd.DataFrame, year: int) -> plt.Figure:
        """
        Create a delivery time vs review score analysis plot.
        
        Args:
            order_data (pd.DataFrame): Order-level data with delivery and review info
            year (int): Year being analyzed
            
        Returns:
            plt.Figure: Matplotlib figure object
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=self.figsize)
        
        # Delivery category vs review score
        delivery_reviews = order_data.groupby('delivery_category')['review_score'].mean()
        bars1 = ax1.bar(delivery_reviews.index, delivery_reviews.values, 
                       color=self.color_palette[:len(delivery_reviews)])
        ax1.set_title('Average Review Score by Delivery Speed', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Average Review Score', fontsize=11)
        ax1.set_ylim(0, 5)
        
        # Add value labels
        for bar, value in zip(bars1, delivery_reviews.values):
            ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05, 
                    f'{value:.2f}', ha='center', va='bottom', fontsize=10)
        
        # Review score distribution
        review_counts = order_data['review_score'].value_counts().sort_index()
        bars2 = ax2.bar(review_counts.index, review_counts.values, 
                       color=self.color_palette[3], alpha=0.7)
        ax2.set_title(f'Review Score Distribution - {year}', fontsize=12, fontweight='bold')
        ax2.set_xlabel('Review Score', fontsize=11)
        ax2.set_ylabel('Number of Orders', fontsize=11)
        
        plt.tight_layout()
        return fig
    
    def plot_order_status_distribution(self, status_data: Dict, year: int) -> plt.Figure:
        """
        Create an order status distribution pie chart.
        
        Args:
            status_data (Dict): Order status distribution data
            year (int): Year being analyzed
            
        Returns:
            plt.Figure: Matplotlib figure object
        """
        fig, ax = plt.subplots(figsize=(10, 8))
        
        statuses = list(status_data['status_distribution'].keys())
        percentages = list(status_data['status_distribution'].values())
        
        wedges, texts, autotexts = ax.pie(percentages, labels=statuses, autopct='%1.1f%%',
                                         colors=self.color_palette[:len(statuses)])
        
        ax.set_title(f'Order Status Distribution - {year}', fontsize=14, fontweight='bold')
        
        # Make percentage text bold
        for autotext in autotexts:
            autotext.set_weight('bold')
            autotext.set_color('white')
        
        plt.tight_layout()
        return fig


def generate_business_summary(metrics: Dict, year: int, comparison_year: Optional[int] = None) -> str:
    """
    Generate a text summary of business performance.
    
    Args:
        metrics (Dict): Business metrics dictionary
        year (int): Target year
        comparison_year (Optional[int]): Comparison year
        
    Returns:
        str: Formatted business summary
    """
    summary = f"\n{'='*60}\n"
    summary += f"BUSINESS PERFORMANCE SUMMARY - {year}\n"
    summary += f"{'='*60}\n\n"
    
    summary += f"Revenue: ${metrics['total_revenue']:,.2f}\n"
    summary += f"Total Orders: {metrics['total_orders']:,}\n"
    summary += f"Average Order Value: ${metrics['average_order_value']:.2f}\n"
    summary += f"Items Sold: {metrics['total_items_sold']:,}\n\n"
    
    if comparison_year and 'revenue_growth_rate' in metrics:
        summary += f"YEAR-OVER-YEAR COMPARISON ({comparison_year} vs {year}):\n"
        summary += f"Revenue Growth: {metrics['revenue_growth_rate']:+.2f}%\n"
        summary += f"Order Growth: {metrics['order_growth_rate']:+.2f}%\n"
        summary += f"AOV Growth: {metrics['aov_growth_rate']:+.2f}%\n"
    
    summary += f"\n{'='*60}\n"
    return summary