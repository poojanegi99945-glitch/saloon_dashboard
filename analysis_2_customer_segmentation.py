"""
REQUIREMENT 2: Customer Segmentation
Segments customers into High-value, Beauty Maintenance, Luxury, and Occasional
"""

import pandas as pd
from datetime import datetime

def segment_customers():
    """Segment customers based on behavior"""
    
    # Load data
    df = pd.read_csv('Saloon_Sales_Data_3M.csv')
    df['Appointment Date'] = pd.to_datetime(df['Appointment Date'], format='%d %b, %Y')
    
    # Calculate metrics per customer
    customer_metrics = df.groupby('Customer ID').agg({
        'Customer Name': 'first',
        'Phone': 'first',
        'Area': 'first',
        'Appointment Code': 'count',  # Number of bookings
        'Price (KWD)': 'sum',  # Total spent
        'Service Category': lambda x: list(x),
        'Service': lambda x: list(x)
    }).reset_index()
    
    customer_metrics.columns = ['Customer ID', 'Customer Name', 'Phone', 'Area', 
                                'Total Bookings', 'Total Spent', 'Categories', 'Services']
    
    # Calculate average booking value
    customer_metrics['Avg Booking Value'] = customer_metrics['Total Spent'] / customer_metrics['Total Bookings']
    
    def categorize_segment(row):
        """Assign customer to segment"""
        bookings = row['Total Bookings']
        spent = row['Total Spent']
        categories = row['Categories']
        
        # Count service category preferences
        beauty_services = sum(1 for cat in categories if cat in ['Eyebrows And Face', 'Shera And Waxing'])
        luxury_services = sum(1 for cat in categories if cat in ['Facial', 'Hamam Magrabe'])
        
        # Segmentation logic
        if bookings >= 3 and spent >= 50:
            # High-value: frequent bookings with high spending
            return 'High-value customers'
        elif beauty_services >= bookings * 0.5:
            # Beauty maintenance: primarily threading, waxing
            return 'Beauty maintenance customers'
        elif luxury_services >= 1 and spent >= 30:
            # Luxury: facials, packages, higher spend
            return 'Luxury customers'
        else:
            # Occasional: rare bookings
            return 'Occasional customers'
    
    customer_metrics['Segment'] = customer_metrics.apply(categorize_segment, axis=1)
    
    # Sort by total spent
    customer_metrics = customer_metrics.sort_values('Total Spent', ascending=False)
    
    # Summary statistics
    segment_summary = customer_metrics.groupby('Segment').agg({
        'Customer ID': 'count',
        'Total Spent': ['sum', 'mean'],
        'Total Bookings': ['sum', 'mean']
    }).round(2)
    
    # Save results
    output_df = customer_metrics[['Customer ID', 'Customer Name', 'Phone', 'Area', 
                                   'Segment', 'Total Bookings', 'Total Spent', 'Avg Booking Value']].copy()
    output_df.to_csv('outputs/Customer_Segmentation.csv', index=False)
    
    print("\n" + "="*120)
    print("CUSTOMER SEGMENTATION ANALYSIS")
    print("="*120)
    print(f"\nTotal Customers: {len(customer_metrics)}")
    print("\n--- SEGMENT SUMMARY ---")
    print(segment_summary)
    
    print("\n--- SEGMENT DISTRIBUTION ---")
    for segment in customer_metrics['Segment'].unique():
        count = len(customer_metrics[customer_metrics['Segment'] == segment])
        pct = (count / len(customer_metrics)) * 100
        print(f"{segment}: {count} customers ({pct:.1f}%)")
    
    print(f"\n✓ Saved to: outputs/Customer_Segmentation.csv")
    print("="*120)
    
    return customer_metrics, segment_summary

if __name__ == "__main__":
    segment_customers()
