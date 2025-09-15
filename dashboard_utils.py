"""
Dashboard Utilities Module for Streamlit E-commerce Analytics

This module provides utility functions and styling components for the
Streamlit dashboard including formatting, styling, and component creation.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from typing import Dict, Tuple, List, Optional
import calendar


class DashboardUtils:
    """
    Utility class for dashboard styling and component creation.
    """
    
    # Color schemes
    COLORS = {
        'primary': '#3b82f6',
        'secondary': '#6b7280', 
        'success': '#059669',
        'danger': '#dc2626',
        'warning': '#f59e0b',
        'light_gray': '#f3f4f6',
        'dark_gray': '#1f2937'
    }
    
    @staticmethod
    def load_custom_css():
        """Load custom CSS styling for the dashboard"""
        css = """
        <style>
            /* Main container styling */
            .main > div {
                padding-top: 2rem;
            }
            
            /* Remove default streamlit styling */
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            
            /* Custom metric cards */
            .metric-card {
                background: white;
                padding: 1.5rem;
                border-radius: 0.75rem;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
                border: 1px solid #e5e7eb;
                height: 150px;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                transition: transform 0.2s ease-in-out;
            }
            
            .metric-card:hover {
                transform: translateY(-2px);
                box-shadow: 0 8px 12px -2px rgba(0, 0, 0, 0.15);
            }
            
            /* Chart containers */
            .chart-container {
                background: white;
                border-radius: 0.75rem;
                padding: 1.5rem;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
                border: 1px solid #e5e7eb;
                height: 400px;
                margin-bottom: 1rem;
            }
            
            /* Bottom cards */
            .bottom-card {
                background: white;
                padding: 2rem;
                border-radius: 0.75rem;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
                border: 1px solid #e5e7eb;
                height: 180px;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                text-align: center;
                transition: transform 0.2s ease-in-out;
            }
            
            .bottom-card:hover {
                transform: translateY(-2px);
                box-shadow: 0 8px 12px -2px rgba(0, 0, 0, 0.15);
            }
            
            /* Typography */
            .main-header {
                font-size: 2.5rem;
                font-weight: 700;
                color: #1f2937;
                margin-bottom: 2rem;
                text-align: left;
            }
            
            .metric-title {
                font-size: 0.875rem;
                color: #6b7280;
                font-weight: 600;
                margin-bottom: 0.5rem;
                text-transform: uppercase;
                letter-spacing: 0.05em;
            }
            
            .metric-value {
                font-size: 2rem;
                font-weight: 700;
                color: #1f2937;
                margin-bottom: 0.25rem;
                line-height: 1.1;
            }
            
            .metric-trend {
                font-size: 0.875rem;
                font-weight: 600;
            }
            
            .trend-positive {
                color: #059669;
                background: #d1fae5;
                padding: 0.25rem 0.5rem;
                border-radius: 0.375rem;
                display: inline-block;
            }
            
            .trend-negative {
                color: #dc2626;
                background: #fee2e2;
                padding: 0.25rem 0.5rem;
                border-radius: 0.375rem;
                display: inline-block;
            }
            
            .trend-neutral {
                color: #6b7280;
                background: #f3f4f6;
                padding: 0.25rem 0.5rem;
                border-radius: 0.375rem;
                display: inline-block;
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
                line-height: 1;
            }
            
            .subtitle {
                font-size: 0.875rem;
                color: #6b7280;
                font-weight: 500;
                margin-bottom: 0.5rem;
            }
            
            .stars {
                color: #f59e0b;
                font-size: 1.5rem;
                margin-bottom: 0.5rem;
            }
            
            /* Date filter styling */
            .date-filter-container {
                background: #f8fafc;
                padding: 1rem;
                border-radius: 0.5rem;
                border: 1px solid #e2e8f0;
            }
            
            /* Responsive adjustments */
            @media (max-width: 768px) {
                .main-header {
                    font-size: 2rem;
                    text-align: center;
                }
                
                .metric-card, .bottom-card {
                    margin-bottom: 1rem;
                }
                
                .chart-container {
                    height: 350px;
                }
            }
        </style>
        """
        st.markdown(css, unsafe_allow_html=True)
    
    @staticmethod
    def format_currency(value: float) -> str:
        """
        Format currency values for display.
        
        Args:
            value (float): Currency value to format
            
        Returns:
            str: Formatted currency string
        """
        if value >= 1_000_000:
            return f"${value/1_000_000:.1f}M"
        elif value >= 1_000:
            return f"${value/1_000:.0f}K"
        else:
            return f"${value:.0f}"
    
    @staticmethod
    def format_number(value: float) -> str:
        """
        Format large numbers for display.
        
        Args:
            value (float): Number to format
            
        Returns:
            str: Formatted number string
        """
        if value >= 1_000_000:
            return f"{value/1_000_000:.1f}M"
        elif value >= 1_000:
            return f"{value/1_000:.0f}K"
        else:
            return f"{value:.0f}"
    
    @staticmethod
    def get_trend_indicator(current: float, previous: float) -> Tuple[str, str]:
        """
        Get trend indicator arrow and color class.
        
        Args:
            current (float): Current period value
            previous (float): Previous period value
            
        Returns:
            Tuple[str, str]: Trend text and CSS class
        """
        if previous == 0:
            return "N/A", "trend-neutral"
        
        change = ((current - previous) / previous) * 100
        if change > 0:
            return f"↗ +{change:.2f}%", "trend-positive"
        elif change < 0:
            return f"↘ {change:.2f}%", "trend-negative"
        else:
            return f"→ {change:.2f}%", "trend-neutral"
    
    @staticmethod
    def create_metric_card(title: str, value: str, trend: str = "", trend_class: str = "") -> str:
        """
        Create HTML for metric card component.
        
        Args:
            title (str): Metric title
            value (str): Metric value
            trend (str): Trend indicator text
            trend_class (str): CSS class for trend styling
            
        Returns:
            str: HTML string for metric card
        """
        trend_html = f'<div class="metric-trend {trend_class}">{trend}</div>' if trend else ""
        
        return f"""
        <div class="metric-card">
            <div class="metric-title">{title}</div>
            <div class="metric-value">{value}</div>
            {trend_html}
        </div>
        """
    
    @staticmethod
    def create_bottom_card(title: str, main_value: str, subtitle: str = "", 
                          additional_content: str = "") -> str:
        """
        Create HTML for bottom card component.
        
        Args:
            title (str): Card title
            main_value (str): Main display value
            subtitle (str): Subtitle text
            additional_content (str): Additional HTML content
            
        Returns:
            str: HTML string for bottom card
        """
        subtitle_html = f'<div class="subtitle">{subtitle}</div>' if subtitle else ""
        
        return f"""
        <div class="bottom-card">
            <div class="card-title">{title}</div>
            <div class="large-number">{main_value}</div>
            {subtitle_html}
            {additional_content}
        </div>
        """
    
    @staticmethod  
    def create_plotly_theme() -> Dict:
        """
        Create consistent Plotly theme configuration.
        
        Returns:
            Dict: Plotly layout configuration
        """
        return {
            'plot_bgcolor': 'white',
            'paper_bgcolor': 'white',
            'font': {
                'family': 'Arial, sans-serif',
                'size': 12,
                'color': '#1f2937'
            },
            'title': {
                'font': {
                    'size': 16,
                    'color': '#1f2937'
                }
            },
            'xaxis': {
                'gridcolor': '#f3f4f6',
                'showgrid': True,
                'linecolor': '#e5e7eb',
                'tickfont': {
                    'color': '#6b7280'
                }
            },
            'yaxis': {
                'gridcolor': '#f3f4f6', 
                'showgrid': True,
                'linecolor': '#e5e7eb',
                'tickfont': {
                    'color': '#6b7280'
                }
            },
            'margin': dict(l=0, r=0, t=40, b=0)
        }
    
    @staticmethod
    def generate_color_gradient(n_colors: int, base_color: str = '#3b82f6') -> List[str]:
        """
        Generate color gradient for charts.
        
        Args:
            n_colors (int): Number of colors needed
            base_color (str): Base color in hex format
            
        Returns:
            List[str]: List of color values
        """
        # Convert hex to RGB
        base_color = base_color.lstrip('#')
        r, g, b = int(base_color[0:2], 16), int(base_color[2:4], 16), int(base_color[4:6], 16)
        
        colors = []
        for i in range(n_colors):
            alpha = 0.3 + (i * 0.7 / max(1, n_colors - 1))  # Alpha from 0.3 to 1.0
            colors.append(f'rgba({r}, {g}, {b}, {alpha})')
        
        return colors
    
    @staticmethod
    def format_axis_labels(fig: go.Figure, x_format: str = None, y_format: str = None) -> go.Figure:
        """
        Apply consistent axis formatting to Plotly figures.
        
        Args:
            fig (go.Figure): Plotly figure to format
            x_format (str): X-axis tick format
            y_format (str): Y-axis tick format
            
        Returns:
            go.Figure: Formatted figure
        """
        if y_format:
            fig.update_yaxes(tickformat=y_format)
        if x_format:
            fig.update_xaxes(tickformat=x_format)
            
        return fig
    
    @staticmethod
    def add_chart_annotations(fig: go.Figure, annotations: List[Dict]) -> go.Figure:
        """
        Add annotations to Plotly charts.
        
        Args:
            fig (go.Figure): Plotly figure
            annotations (List[Dict]): List of annotation configurations
            
        Returns:
            go.Figure: Figure with annotations
        """
        for annotation in annotations:
            fig.add_annotation(
                x=annotation.get('x'),
                y=annotation.get('y'),
                text=annotation.get('text', ''),
                showarrow=annotation.get('showarrow', False),
                font=dict(
                    size=annotation.get('font_size', 12),
                    color=annotation.get('font_color', '#6b7280')
                )
            )
        
        return fig


class ChartFactory:
    """
    Factory class for creating standardized charts.
    """
    
    @staticmethod
    def create_line_chart(data, x_col: str, y_col: str, color_col: str = None,
                         title: str = "", x_title: str = "", y_title: str = "") -> go.Figure:
        """Create standardized line chart"""
        fig = px.line(data, x=x_col, y=y_col, color=color_col, title=title)
        
        fig.update_layout(
            **DashboardUtils.create_plotly_theme(),
            xaxis_title=x_title,
            yaxis_title=y_title
        )
        
        return fig
    
    @staticmethod
    def create_bar_chart(data, x_col: str, y_col: str, orientation: str = 'v',
                        title: str = "", x_title: str = "", y_title: str = "") -> go.Figure:
        """Create standardized bar chart"""
        fig = px.bar(data, x=x_col, y=y_col, orientation=orientation, title=title)
        
        fig.update_layout(
            **DashboardUtils.create_plotly_theme(),
            xaxis_title=x_title,
            yaxis_title=y_title
        )
        
        return fig
    
    @staticmethod
    def create_choropleth_map(data, locations_col: str, color_col: str,
                             title: str = "", scope: str = 'usa') -> go.Figure:
        """Create standardized choropleth map"""
        fig = px.choropleth(
            data,
            locations=locations_col,
            color=color_col,
            locationmode='USA-states',
            scope=scope,
            title=title,
            color_continuous_scale='Blues'
        )
        
        fig.update_layout(**DashboardUtils.create_plotly_theme())
        
        return fig