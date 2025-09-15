"""
Data Loading and Processing Module for E-commerce Analytics

This module provides functions to load, clean, and prepare e-commerce data
for analysis. It handles data type conversions, merging operations, and
filtering based on date ranges.
"""

import pandas as pd
import numpy as np
from typing import Tuple, Dict, Optional
from datetime import datetime
import warnings

warnings.filterwarnings('ignore', category=pd.errors.SettingWithCopyWarning)


class EcommerceDataLoader:
    """
    A class to handle loading and processing e-commerce datasets.
    """
    
    def __init__(self, data_path: str = "ecommerce_data/"):
        """
        Initialize the data loader with the path to data files.
        
        Args:
            data_path (str): Path to the directory containing CSV files
        """
        self.data_path = data_path
        self.raw_data = {}
        self.processed_data = {}
    
    def load_raw_data(self) -> Dict[str, pd.DataFrame]:
        """
        Load all CSV files into pandas DataFrames.
        
        Returns:
            Dict[str, pd.DataFrame]: Dictionary containing all loaded datasets
        """
        datasets = {
            'orders': 'orders_dataset.csv',
            'order_items': 'order_items_dataset.csv',
            'products': 'products_dataset.csv',
            'customers': 'customers_dataset.csv',
            'reviews': 'order_reviews_dataset.csv'
        }
        
        for name, filename in datasets.items():
            filepath = f"{self.data_path}{filename}"
            self.raw_data[name] = pd.read_csv(filepath)
            print(f"Loaded {name}: {self.raw_data[name].shape[0]} rows, {self.raw_data[name].shape[1]} columns")
        
        return self.raw_data
    
    def clean_and_prepare_data(self) -> Dict[str, pd.DataFrame]:
        """
        Clean and prepare the raw data for analysis.
        
        Returns:
            Dict[str, pd.DataFrame]: Dictionary containing cleaned datasets
        """
        # Process orders data
        orders_clean = self.raw_data['orders'].copy()
        orders_clean['order_purchase_timestamp'] = pd.to_datetime(orders_clean['order_purchase_timestamp'])
        orders_clean['order_delivered_customer_date'] = pd.to_datetime(orders_clean['order_delivered_customer_date'])
        orders_clean['year'] = orders_clean['order_purchase_timestamp'].dt.year
        orders_clean['month'] = orders_clean['order_purchase_timestamp'].dt.month
        orders_clean['quarter'] = orders_clean['order_purchase_timestamp'].dt.quarter
        
        # Process reviews data
        reviews_clean = self.raw_data['reviews'].copy()
        reviews_clean['review_creation_date'] = pd.to_datetime(reviews_clean['review_creation_date'])
        
        # Create merged sales dataset
        sales_data = self._create_sales_dataset(orders_clean, self.raw_data['order_items'])
        
        self.processed_data = {
            'orders': orders_clean,
            'order_items': self.raw_data['order_items'],
            'products': self.raw_data['products'],
            'customers': self.raw_data['customers'],
            'reviews': reviews_clean,
            'sales': sales_data
        }
        
        return self.processed_data
    
    def _create_sales_dataset(self, orders: pd.DataFrame, order_items: pd.DataFrame) -> pd.DataFrame:
        """
        Create a comprehensive sales dataset by merging orders and order items.
        
        Args:
            orders (pd.DataFrame): Processed orders data
            order_items (pd.DataFrame): Order items data
            
        Returns:
            pd.DataFrame: Merged sales dataset
        """
        sales_columns = ['order_id', 'order_item_id', 'product_id', 'price']
        order_columns = ['order_id', 'customer_id', 'order_status', 'order_purchase_timestamp', 
                        'order_delivered_customer_date', 'year', 'month', 'quarter']
        
        sales_data = pd.merge(
            left=order_items[sales_columns],
            right=orders[order_columns],
            on='order_id',
            how='left'
        )
        
        return sales_data
    
    def filter_delivered_orders(self, sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Filter sales data to include only delivered orders.
        
        Args:
            sales_data (pd.DataFrame): Sales dataset
            
        Returns:
            pd.DataFrame: Filtered sales data with delivered orders only
        """
        return sales_data[sales_data['order_status'] == 'delivered'].copy()
    
    def filter_by_date_range(self, 
                           data: pd.DataFrame, 
                           start_year: int, 
                           end_year: int,
                           start_month: Optional[int] = None,
                           end_month: Optional[int] = None) -> pd.DataFrame:
        """
        Filter data by date range.
        
        Args:
            data (pd.DataFrame): Dataset to filter
            start_year (int): Starting year
            end_year (int): Ending year
            start_month (Optional[int]): Starting month (1-12)
            end_month (Optional[int]): Ending month (1-12)
            
        Returns:
            pd.DataFrame: Filtered dataset
        """
        filtered_data = data[(data['year'] >= start_year) & (data['year'] <= end_year)].copy()
        
        if start_month is not None and end_month is not None:
            if start_year == end_year:
                filtered_data = filtered_data[
                    (filtered_data['month'] >= start_month) & 
                    (filtered_data['month'] <= end_month)
                ].copy()
            else:
                # For multi-year ranges with month filters, include full months
                filtered_data = filtered_data[
                    ((filtered_data['year'] == start_year) & (filtered_data['month'] >= start_month)) |
                    ((filtered_data['year'] == end_year) & (filtered_data['month'] <= end_month)) |
                    ((filtered_data['year'] > start_year) & (filtered_data['year'] < end_year))
                ].copy()
        
        return filtered_data
    
    def add_delivery_metrics(self, sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Add delivery-related metrics to the sales dataset.
        
        Args:
            sales_data (pd.DataFrame): Sales dataset
            
        Returns:
            pd.DataFrame: Sales data with delivery metrics
        """
        result = sales_data.copy()
        
        # Calculate delivery speed in days
        result['delivery_days'] = (
            result['order_delivered_customer_date'] - result['order_purchase_timestamp']
        ).dt.days
        
        # Categorize delivery speed
        def categorize_delivery_speed(days):
            if pd.isna(days):
                return 'Unknown'
            elif days <= 3:
                return '1-3 days'
            elif days <= 7:
                return '4-7 days'
            else:
                return '8+ days'
        
        result['delivery_category'] = result['delivery_days'].apply(categorize_delivery_speed)
        
        return result
    
    def get_product_categories_data(self, sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Merge sales data with product category information.
        
        Args:
            sales_data (pd.DataFrame): Sales dataset
            
        Returns:
            pd.DataFrame: Sales data with product categories
        """
        return pd.merge(
            left=self.processed_data['products'][['product_id', 'product_category_name']],
            right=sales_data,
            on='product_id',
            how='inner'
        )
    
    def get_customer_geographic_data(self, sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Merge sales data with customer geographic information.
        
        Args:
            sales_data (pd.DataFrame): Sales dataset
            
        Returns:
            pd.DataFrame: Sales data with customer geographic info
        """
        # First merge with orders to get customer_id if not present
        if 'customer_id' not in sales_data.columns:
            sales_with_customers = pd.merge(
                left=sales_data,
                right=self.processed_data['orders'][['order_id', 'customer_id']],
                on='order_id',
                how='left'
            )
        else:
            sales_with_customers = sales_data.copy()
        
        # Then merge with customer geographic data
        return pd.merge(
            left=sales_with_customers,
            right=self.processed_data['customers'][['customer_id', 'customer_state', 'customer_city']],
            on='customer_id',
            how='left'
        )
    
    def get_sales_with_reviews(self, sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Merge sales data with review information.
        
        Args:
            sales_data (pd.DataFrame): Sales dataset
            
        Returns:
            pd.DataFrame: Sales data with review scores
        """
        return pd.merge(
            left=sales_data,
            right=self.processed_data['reviews'][['order_id', 'review_score']],
            on='order_id',
            how='left'
        )


def load_and_prepare_data(data_path: str = "ecommerce_data/") -> Tuple[EcommerceDataLoader, Dict[str, pd.DataFrame]]:
    """
    Convenience function to load and prepare all e-commerce data.
    
    Args:
        data_path (str): Path to the directory containing CSV files
        
    Returns:
        Tuple[EcommerceDataLoader, Dict[str, pd.DataFrame]]: Data loader instance and processed data
    """
    loader = EcommerceDataLoader(data_path)
    raw_data = loader.load_raw_data()
    processed_data = loader.clean_and_prepare_data()
    
    print("\nData preparation complete!")
    print("Available datasets:", list(processed_data.keys()))
    
    return loader, processed_data


if __name__ == "__main__":
    # Example usage
    loader, data = load_and_prepare_data()
    
    # Show sample data info
    print(f"\nSample sales data shape: {data['sales'].shape}")
    print(f"Date range: {data['sales']['order_purchase_timestamp'].min()} to {data['sales']['order_purchase_timestamp'].max()}")
    print(f"Order statuses: {data['sales']['order_status'].value_counts().to_dict()}")