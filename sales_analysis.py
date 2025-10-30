"""
Sales Performance, Customer Behavior, and Operational Efficiency Analysis

This script analyzes transaction data to provide insights on:
1. Sales trends
2. Payment preferences
3. Discount impact
4. Fulfillment methods
5. Return patterns
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Set up plotting style
plt.style.use('default')
sns.set_palette("husl")

class SalesAnalyzer:
    def __init__(self, file_path):
        """Initialize the analyzer with the dataset"""
        self.file_path = file_path
        self.df = None
        self.load_data()
    
    def load_data(self):
        """Load and examine the dataset"""
        try:
            # Try to load Excel file
            self.df = pd.read_excel(self.file_path)
            print("[OK] Dataset loaded successfully!")
            print(f"Dataset shape: {self.df.shape}")
            print("\n" + "="*50)
            print("DATASET OVERVIEW")
            print("="*50)
            print(f"Columns: {list(self.df.columns)}")
            print(f"\nData types:\n{self.df.dtypes}")
            print(f"\nFirst few rows:")
            print(self.df.head())
            print(f"\nBasic statistics:")
            print(self.df.describe())
            print(f"\nMissing values:")
            print(self.df.isnull().sum())
            
        except Exception as e:
            print(f"[ERROR] Error loading dataset: {e}")
            return
    
    def preprocess_data(self):
        """Clean and preprocess the data"""
        if self.df is None:
            print("[ERROR] No data loaded")
            return
        
        print("\n" + "="*50)
        print("DATA PREPROCESSING")
        print("="*50)
        
        # Make a copy for processing
        self.df_clean = self.df.copy()
        
        # Try to identify common column patterns and standardize them
        columns = self.df_clean.columns.str.lower()
        
        # Identify date columns (common patterns)
        date_patterns = ['date', 'time', 'created', 'order', 'purchase']
        date_cols = []
        for col in self.df_clean.columns:
            if any(pattern in col.lower() for pattern in date_patterns):
                try:
                    self.df_clean[col] = pd.to_datetime(self.df_clean[col])
                    date_cols.append(col)
                    print(f"[OK] Converted {col} to datetime")
                except:
                    print(f"[WARNING] Could not convert {col} to datetime")
        
        # Identify numeric columns that might be stored as strings
        for col in self.df_clean.columns:
            if self.df_clean[col].dtype == 'object':
                # Try to convert to numeric
                try:
                    self.df_clean[col] = pd.to_numeric(self.df_clean[col], errors='ignore')
                except:
                    pass
        
        print(f"[OK] Data preprocessing completed")
        print(f"Date columns identified: {date_cols}")
        
        return self.df_clean
    
    def analyze_sales_trends(self):
        """Analyze sales trends over time"""
        if not hasattr(self, 'df_clean') or self.df_clean is None:
            self.preprocess_data()
        
        print("\n" + "="*50)
        print("SALES TRENDS ANALYSIS")
        print("="*50)
        
        # Try to identify sales/revenue columns
        sales_cols = []
        for col in self.df_clean.columns:
            if any(keyword in col.lower() for keyword in ['sales', 'revenue', 'amount', 'total', 'price', 'value']):
                if self.df_clean[col].dtype in ['int64', 'float64']:
                    sales_cols.append(col)
        
        # Try to identify date columns
        date_cols = []
        for col in self.df_clean.columns:
            if self.df_clean[col].dtype == 'datetime64[ns]':
                date_cols.append(col)
        
        if not sales_cols:
            print("[WARNING] No clear sales/revenue columns identified")
            print("Available numeric columns:", [col for col in self.df_clean.columns if self.df_clean[col].dtype in ['int64', 'float64']])
            return
        
        if not date_cols:
            print("[WARNING] No date columns identified")
            print("Available columns:", list(self.df_clean.columns))
            return
        
        # Use the first identified sales and date columns
        sales_col = sales_cols[0]
        date_col = date_cols[0]
        
        print(f"[ANALYSIS] Analyzing sales trends using:")
        print(f"   Sales column: {sales_col}")
        print(f"   Date column: {date_col}")
        
        # Create time-based aggregations
        df_analysis = self.df_clean.copy()
        df_analysis['year'] = df_analysis[date_col].dt.year
        df_analysis['month'] = df_analysis[date_col].dt.month
        df_analysis['day_of_week'] = df_analysis[date_col].dt.dayofweek
        df_analysis['day_name'] = df_analysis[date_col].dt.day_name()
        
        # Sales trends visualization
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('Sales Trends Analysis', fontsize=16, fontweight='bold')
        
        # Monthly sales trend
        monthly_sales = df_analysis.groupby(['year', 'month'])[sales_col].sum().reset_index()
        monthly_sales['year_month'] = monthly_sales['year'].astype(str) + '-' + monthly_sales['month'].astype(str).str.zfill(2)
        axes[0,0].plot(range(len(monthly_sales)), monthly_sales[sales_col], marker='o')
        axes[0,0].set_title('Monthly Sales Trend')
        axes[0,0].set_xlabel('Time Period')
        axes[0,0].set_ylabel('Sales Amount')
        axes[0,0].tick_params(axis='x', rotation=45)
        
        # Daily sales pattern
        daily_sales = df_analysis.groupby('day_name')[sales_col].mean().reindex(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'])
        axes[0,1].bar(daily_sales.index, daily_sales.values)
        axes[0,1].set_title('Average Sales by Day of Week')
        axes[0,1].set_xlabel('Day of Week')
        axes[0,1].set_ylabel('Average Sales')
        axes[0,1].tick_params(axis='x', rotation=45)
        
        # Sales distribution
        axes[1,0].hist(df_analysis[sales_col], bins=30, alpha=0.7)
        axes[1,0].set_title('Sales Amount Distribution')
        axes[1,0].set_xlabel('Sales Amount')
        axes[1,0].set_ylabel('Frequency')
        
        # Cumulative sales over time
        df_analysis_sorted = df_analysis.sort_values(date_col)
        df_analysis_sorted['cumulative_sales'] = df_analysis_sorted[sales_col].cumsum()
        axes[1,1].plot(df_analysis_sorted[date_col], df_analysis_sorted['cumulative_sales'])
        axes[1,1].set_title('Cumulative Sales Over Time')
        axes[1,1].set_xlabel('Date')
        axes[1,1].set_ylabel('Cumulative Sales')
        
        plt.tight_layout()
        plt.savefig('sales_trends_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # Print key insights
        print(f"\n[INSIGHTS] KEY SALES INSIGHTS:")
        print(f"   Total Sales: ${df_analysis[sales_col].sum():,.2f}")
        print(f"   Average Sale: ${df_analysis[sales_col].mean():.2f}")
        print(f"   Median Sale: ${df_analysis[sales_col].median():.2f}")
        print(f"   Highest Sale: ${df_analysis[sales_col].max():.2f}")
        print(f"   Best Day: {daily_sales.idxmax()} (${daily_sales.max():.2f} avg)")
        print(f"   Worst Day: {daily_sales.idxmin()} (${daily_sales.min():.2f} avg)")
    
    def analyze_payment_preferences(self):
        """Analyze customer payment method preferences"""
        if not hasattr(self, 'df_clean') or self.df_clean is None:
            self.preprocess_data()
        
        print("\n" + "="*50)
        print("PAYMENT PREFERENCES ANALYSIS")
        print("="*50)
        
        # Try to identify payment method columns
        payment_cols = []
        for col in self.df_clean.columns:
            if any(keyword in col.lower() for keyword in ['payment', 'pay', 'method', 'card', 'cash']):
                payment_cols.append(col)
        
        if not payment_cols:
            print("[WARNING] No clear payment method columns identified")
            print("Available columns:", list(self.df_clean.columns))
            return
        
        payment_col = payment_cols[0]
        print(f"[PAYMENT] Analyzing payment preferences using: {payment_col}")
        
        # Payment method distribution
        payment_dist = self.df_clean[payment_col].value_counts()
        payment_pct = self.df_clean[payment_col].value_counts(normalize=True) * 100
        
        # Visualization
        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        fig.suptitle('Payment Method Analysis', fontsize=16, fontweight='bold')
        
        # Payment method distribution (pie chart)
        axes[0].pie(payment_dist.values, labels=payment_dist.index, autopct='%1.1f%%', startangle=90)
        axes[0].set_title('Payment Method Distribution')
        
        # Payment method distribution (bar chart)
        axes[1].bar(payment_dist.index, payment_dist.values)
        axes[1].set_title('Payment Method Usage Count')
        axes[1].set_xlabel('Payment Method')
        axes[1].set_ylabel('Count')
        axes[1].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.savefig('payment_preferences_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print(f"\n[PAYMENT] PAYMENT INSIGHTS:")
        for method, count in payment_dist.items():
            pct = payment_pct[method]
            print(f"   {method}: {count} transactions ({pct:.1f}%)")
    
    def analyze_discount_impact(self):
        """Analyze the impact of discounts on sales"""
        if not hasattr(self, 'df_clean') or self.df_clean is None:
            self.preprocess_data()
        
        print("\n" + "="*50)
        print("DISCOUNT IMPACT ANALYSIS")
        print("="*50)
        
        # Try to identify discount/coupon columns
        discount_cols = []
        for col in self.df_clean.columns:
            if any(keyword in col.lower() for keyword in ['discount', 'coupon', 'promo', 'offer']):
                discount_cols.append(col)
        
        # Try to identify sales columns
        sales_cols = []
        for col in self.df_clean.columns:
            if any(keyword in col.lower() for keyword in ['sales', 'revenue', 'amount', 'total', 'price']):
                if self.df_clean[col].dtype in ['int64', 'float64']:
                    sales_cols.append(col)
        
        if not discount_cols or not sales_cols:
            print("[WARNING] Could not identify discount or sales columns clearly")
            print("Discount-related columns found:", discount_cols)
            print("Sales-related columns found:", sales_cols)
            return
        
        discount_col = discount_cols[0]
        sales_col = sales_cols[0]
        
        print(f"[DISCOUNT] Analyzing discount impact using:")
        print(f"   Discount column: {discount_col}")
        print(f"   Sales column: {sales_col}")
        
        # Analyze discount impact
        df_analysis = self.df_clean.copy()
        
        # Create discount categories
        if df_analysis[discount_col].dtype in ['int64', 'float64']:
            # Numeric discount values
            df_analysis['has_discount'] = df_analysis[discount_col] > 0
            df_analysis['discount_category'] = pd.cut(df_analysis[discount_col], 
                                                    bins=[-np.inf, 0, 10, 20, 50, np.inf], 
                                                    labels=['No Discount', '1-10%', '11-20%', '21-50%', '50%+'])
        else:
            # Categorical discount values
            df_analysis['has_discount'] = df_analysis[discount_col].notna() & (df_analysis[discount_col] != 'None')
            df_analysis['discount_category'] = df_analysis[discount_col]
        
        # Visualization
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('Discount Impact Analysis', fontsize=16, fontweight='bold')
        
        # Sales with vs without discount
        discount_sales = df_analysis.groupby('has_discount')[sales_col].agg(['mean', 'count'])
        axes[0,0].bar(['No Discount', 'With Discount'], discount_sales['mean'], color=['lightcoral', 'lightblue'])
        axes[0,0].set_title('Average Sales: Discount vs No Discount')
        axes[0,0].set_ylabel('Average Sales Amount')
        
        # Discount category analysis
        if 'discount_category' in df_analysis.columns:
            cat_sales = df_analysis.groupby('discount_category')[sales_col].mean()
            axes[0,1].bar(range(len(cat_sales)), cat_sales.values)
            axes[0,1].set_title('Average Sales by Discount Category')
            axes[0,1].set_xticks(range(len(cat_sales)))
            axes[0,1].set_xticklabels(cat_sales.index, rotation=45)
            axes[0,1].set_ylabel('Average Sales Amount')
        
        # Transaction count with/without discount
        axes[1,0].bar(['No Discount', 'With Discount'], discount_sales['count'], color=['lightcoral', 'lightblue'])
        axes[1,0].set_title('Transaction Count: Discount vs No Discount')
        axes[1,0].set_ylabel('Number of Transactions')
        
        # Discount distribution
        if df_analysis[discount_col].dtype in ['int64', 'float64']:
            discount_values = df_analysis[df_analysis[discount_col] > 0][discount_col]
            axes[1,1].hist(discount_values, bins=20, alpha=0.7)
            axes[1,1].set_title('Discount Amount Distribution')
            axes[1,1].set_xlabel('Discount Amount/Percentage')
            axes[1,1].set_ylabel('Frequency')
        
        plt.tight_layout()
        plt.savefig('discount_impact_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # Calculate impact metrics
        with_discount = df_analysis[df_analysis['has_discount']][sales_col]
        without_discount = df_analysis[~df_analysis['has_discount']][sales_col]
        
        print(f"\n[DISCOUNT] DISCOUNT IMPACT INSIGHTS:")
        print(f"   Transactions with discount: {len(with_discount)} ({len(with_discount)/len(df_analysis)*100:.1f}%)")
        print(f"   Transactions without discount: {len(without_discount)} ({len(without_discount)/len(df_analysis)*100:.1f}%)")
        print(f"   Average sale with discount: ${with_discount.mean():.2f}")
        print(f"   Average sale without discount: ${without_discount.mean():.2f}")
        
        if len(with_discount) > 0 and len(without_discount) > 0:
            impact = ((with_discount.mean() - without_discount.mean()) / without_discount.mean()) * 100
            print(f"   Discount impact on average sale: {impact:+.1f}%")
    
    def analyze_fulfillment_methods(self):
        """Analyze fulfillment methods and operational efficiency"""
        if not hasattr(self, 'df_clean') or self.df_clean is None:
            self.preprocess_data()
        
        print("\n" + "="*50)
        print("FULFILLMENT METHODS ANALYSIS")
        print("="*50)
        
        # Try to identify fulfillment/delivery columns
        fulfillment_cols = []
        for col in self.df_clean.columns:
            if any(keyword in col.lower() for keyword in ['fulfillment', 'delivery', 'shipping', 'ship', 'fulfill']):
                fulfillment_cols.append(col)
        
        if not fulfillment_cols:
            print("[WARNING] No clear fulfillment method columns identified")
            print("Available columns:", list(self.df_clean.columns))
            return
        
        fulfillment_col = fulfillment_cols[0]
        print(f"[FULFILLMENT] Analyzing fulfillment methods using: {fulfillment_col}")
        
        # Fulfillment method distribution
        fulfillment_dist = self.df_clean[fulfillment_col].value_counts()
        fulfillment_pct = self.df_clean[fulfillment_col].value_counts(normalize=True) * 100
        
        # Try to find sales column for efficiency analysis
        sales_cols = []
        for col in self.df_clean.columns:
            if any(keyword in col.lower() for keyword in ['sales', 'revenue', 'amount', 'total', 'price']):
                if self.df_clean[col].dtype in ['int64', 'float64']:
                    sales_cols.append(col)
        
        # Visualization
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('Fulfillment Methods Analysis', fontsize=16, fontweight='bold')
        
        # Fulfillment method distribution
        axes[0,0].pie(fulfillment_dist.values, labels=fulfillment_dist.index, autopct='%1.1f%%', startangle=90)
        axes[0,0].set_title('Fulfillment Method Distribution')
        
        # Fulfillment method usage count
        axes[0,1].bar(fulfillment_dist.index, fulfillment_dist.values)
        axes[0,1].set_title('Fulfillment Method Usage Count')
        axes[0,1].set_xlabel('Fulfillment Method')
        axes[0,1].set_ylabel('Count')
        axes[0,1].tick_params(axis='x', rotation=45)
        
        # Sales by fulfillment method (if sales column available)
        if sales_cols:
            sales_col = sales_cols[0]
            fulfillment_sales = self.df_clean.groupby(fulfillment_col)[sales_col].mean()
            axes[1,0].bar(fulfillment_sales.index, fulfillment_sales.values)
            axes[1,0].set_title('Average Sales by Fulfillment Method')
            axes[1,0].set_xlabel('Fulfillment Method')
            axes[1,0].set_ylabel('Average Sales Amount')
            axes[1,0].tick_params(axis='x', rotation=45)
            
            # Total sales by fulfillment method
            fulfillment_total_sales = self.df_clean.groupby(fulfillment_col)[sales_col].sum()
            axes[1,1].bar(fulfillment_total_sales.index, fulfillment_total_sales.values)
            axes[1,1].set_title('Total Sales by Fulfillment Method')
            axes[1,1].set_xlabel('Fulfillment Method')
            axes[1,1].set_ylabel('Total Sales Amount')
            axes[1,1].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.savefig('fulfillment_methods_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print(f"\n[FULFILLMENT] FULFILLMENT INSIGHTS:")
        for method, count in fulfillment_dist.items():
            pct = fulfillment_pct[method]
            print(f"   {method}: {count} orders ({pct:.1f}%)")
            
        if sales_cols:
            print(f"\n[FULFILLMENT] FULFILLMENT EFFICIENCY:")
            for method in fulfillment_sales.index:
                avg_sale = fulfillment_sales[method]
                total_sale = fulfillment_total_sales[method]
                print(f"   {method}: Avg ${avg_sale:.2f}, Total ${total_sale:,.2f}")
    
    def analyze_return_patterns(self):
        """Analyze return patterns"""
        if not hasattr(self, 'df_clean') or self.df_clean is None:
            self.preprocess_data()
        
        print("\n" + "="*50)
        print("RETURN PATTERNS ANALYSIS")
        print("="*50)
        
        # Try to identify return/refund columns
        return_cols = []
        for col in self.df_clean.columns:
            if any(keyword in col.lower() for keyword in ['return', 'refund', 'cancel', 'exchange']):
                return_cols.append(col)
        
        if not return_cols:
            print("[WARNING] No clear return/refund columns identified")
            print("Available columns:", list(self.df_clean.columns))
            return
        
        return_col = return_cols[0]
        print(f"[RETURNS] Analyzing return patterns using: {return_col}")
        
        # Analyze return patterns
        df_analysis = self.df_clean.copy()
        
        # Determine return status
        if df_analysis[return_col].dtype == 'bool':
            df_analysis['has_return'] = df_analysis[return_col]
        else:
            # Try to identify return indicators
            df_analysis['has_return'] = df_analysis[return_col].notna() & (df_analysis[return_col] != 'No')
        
        return_rate = df_analysis['has_return'].mean() * 100
        
        # Try to find other relevant columns for return analysis
        category_cols = []
        for col in self.df_clean.columns:
            if any(keyword in col.lower() for keyword in ['category', 'product', 'item', 'type']):
                category_cols.append(col)
        
        # Visualization
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('Return Patterns Analysis', fontsize=16, fontweight='bold')
        
        # Overall return rate
        return_counts = df_analysis['has_return'].value_counts()
        
        # Handle case where there might be only one category (e.g., no returns)
        if len(return_counts) == 1:
            # Only one category exists
            if return_counts.index[0]:
                # Only returns exist (unlikely)
                labels = ['Return']
                colors = ['lightcoral']
            else:
                # No returns exist
                labels = ['No Return']
                colors = ['lightblue']
            axes[0,0].pie(return_counts.values, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
        else:
            # Both categories exist
            labels = ['No Return', 'Return'] if False in return_counts.index else ['Return', 'No Return']
            axes[0,0].pie(return_counts.values, labels=labels, autopct='%1.1f%%', startangle=90)
        
        axes[0,0].set_title(f'Overall Return Rate: {return_rate:.1f}%')
        
        # Returns by category (if available)
        if category_cols:
            category_col = category_cols[0]
            category_returns = df_analysis.groupby(category_col)['has_return'].agg(['count', 'sum', 'mean'])
            category_returns['return_rate'] = category_returns['mean'] * 100
            
            if len(category_returns) > 0:
                axes[0,1].bar(category_returns.index, category_returns['return_rate'])
                axes[0,1].set_title('Return Rate by Category')
                axes[0,1].set_xlabel('Category')
                axes[0,1].set_ylabel('Return Rate (%)')
                axes[0,1].tick_params(axis='x', rotation=45)
                
                # Return volume by category
                axes[1,0].bar(category_returns.index, category_returns['sum'])
                axes[1,0].set_title('Total Returns by Category')
                axes[1,0].set_xlabel('Category')
                axes[1,0].set_ylabel('Number of Returns')
                axes[1,0].tick_params(axis='x', rotation=45)
            else:
                axes[0,1].text(0.5, 0.5, 'No category data available', ha='center', va='center', transform=axes[0,1].transAxes)
                axes[0,1].set_title('Return Rate by Category')
                axes[1,0].text(0.5, 0.5, 'No category data available', ha='center', va='center', transform=axes[1,0].transAxes)
                axes[1,0].set_title('Total Returns by Category')
        else:
            axes[0,1].text(0.5, 0.5, 'No category columns found', ha='center', va='center', transform=axes[0,1].transAxes)
            axes[0,1].set_title('Return Rate by Category')
            axes[1,0].text(0.5, 0.5, 'No category columns found', ha='center', va='center', transform=axes[1,0].transAxes)
            axes[1,0].set_title('Total Returns by Category')
        
        # Return reasons (if available)
        if len(return_cols) > 1 and df_analysis['has_return'].sum() > 0:
            reason_col = return_cols[1]  # Assume second column might be reason
            reason_dist = df_analysis[df_analysis['has_return']][reason_col].value_counts()
            if len(reason_dist) > 0:
                axes[1,1].bar(reason_dist.index, reason_dist.values)
                axes[1,1].set_title('Return Reasons')
                axes[1,1].set_xlabel('Reason')
                axes[1,1].set_ylabel('Count')
                axes[1,1].tick_params(axis='x', rotation=45)
            else:
                axes[1,1].text(0.5, 0.5, 'No return data available', ha='center', va='center', transform=axes[1,1].transAxes)
                axes[1,1].set_title('Return Reasons')
        else:
            axes[1,1].text(0.5, 0.5, 'No return reason data available', ha='center', va='center', transform=axes[1,1].transAxes)
            axes[1,1].set_title('Return Reasons')
        
        plt.tight_layout()
        plt.savefig('return_patterns_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print(f"\n[RETURNS] RETURN INSIGHTS:")
        print(f"   Overall return rate: {return_rate:.1f}%")
        print(f"   Total returns: {df_analysis['has_return'].sum()}")
        print(f"   Total transactions: {len(df_analysis)}")
        
        if category_cols:
            print(f"\n[RETURNS] RETURNS BY CATEGORY:")
            for category in category_returns.index:
                rate = category_returns.loc[category, 'return_rate']
                count = category_returns.loc[category, 'sum']
                print(f"   {category}: {count} returns ({rate:.1f}% rate)")
    
    def generate_comprehensive_report(self):
        """Generate a comprehensive analysis report"""
        print("\n" + "="*60)
        print("COMPREHENSIVE SALES ANALYSIS REPORT")
        print("="*60)
        
        if not hasattr(self, 'df_clean') or self.df_clean is None:
            self.preprocess_data()
        
        # Run all analyses
        self.analyze_sales_trends()
        self.analyze_payment_preferences()
        self.analyze_discount_impact()
        self.analyze_fulfillment_methods()
        self.analyze_return_patterns()
        
        # Generate summary dashboard
        self.create_summary_dashboard()
        
        print("\n" + "="*60)
        print("[COMPLETE] ANALYSIS COMPLETE!")
        print("="*60)
        print("[INFO] Generated visualizations:")
        print("   - sales_trends_analysis.png")
        print("   - payment_preferences_analysis.png")
        print("   - discount_impact_analysis.png")
        print("   - fulfillment_methods_analysis.png")
        print("   - return_patterns_analysis.png")
        print("   - comprehensive_dashboard.png")
        print("\nAll insights have been displayed above. Use these findings to make data-driven business decisions!")
    
    def create_summary_dashboard(self):
        """Create a comprehensive summary dashboard"""
        if not hasattr(self, 'df_clean') or self.df_clean is None:
            return
        
        fig = plt.figure(figsize=(20, 12))
        gs = fig.add_gridspec(3, 4, hspace=0.3, wspace=0.3)
        
        # Main title
        fig.suptitle('Comprehensive Sales Analysis Dashboard', fontsize=20, fontweight='bold', y=0.98)
        
        # Dataset overview
        ax1 = fig.add_subplot(gs[0, 0])
        overview_data = [
            f"Total Records: {len(self.df_clean):,}",
            f"Columns: {len(self.df_clean.columns)}",
            f"Date Range: {self.get_date_range()}",
            f"Missing Data: {self.df_clean.isnull().sum().sum()}"
        ]
        ax1.text(0.1, 0.5, '\n'.join(overview_data), fontsize=12, transform=ax1.transAxes, verticalalignment='center')
        ax1.set_title('Dataset Overview', fontweight='bold')
        ax1.axis('off')
        
        # Try to add key metrics in remaining subplots
        # This is a template - specific implementations depend on available columns
        
        plt.savefig('comprehensive_dashboard.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def get_date_range(self):
        """Get the date range of the dataset"""
        date_cols = [col for col in self.df_clean.columns if self.df_clean[col].dtype == 'datetime64[ns]']
        if date_cols:
            date_col = date_cols[0]
            min_date = self.df_clean[date_col].min().strftime('%Y-%m-%d')
            max_date = self.df_clean[date_col].max().strftime('%Y-%m-%d')
            return f"{min_date} to {max_date}"
        return "Not available"

def main():
    """Main function to run the analysis"""
    print("[START] Starting Sales Performance Analysis...")
    print("="*60)
    
    # Initialize analyzer
    analyzer = SalesAnalyzer("DA+Workshop+Dataset.xlsx")
    
    # Generate comprehensive report
    analyzer.generate_comprehensive_report()

if __name__ == "__main__":
    main()
