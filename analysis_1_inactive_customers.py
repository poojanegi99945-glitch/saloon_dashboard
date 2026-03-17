"""
REQUIREMENT 1: Inactive Customers Analysis (45 Days)
Identifies customers inactive for 45+ days with personalized recommendations
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')
import pandas as pd
from datetime import datetime, timedelta
from collections import Counter
import warnings
warnings.filterwarnings('ignore')

def analyze_inactive_customers():
    """Analyze inactive customers and provide recommendations"""
    
    # Load data
    df = pd.read_csv('Saloon_Sales_Data_3M.csv')
    df['Appointment Date'] = pd.to_datetime(df['Appointment Date'], format='%d %b, %Y')
    
    # Reference date
    today = datetime(2026, 3, 17)
    cutoff_date = today - timedelta(days=45)  # 45 days ago
    
    # Get last booking date and service history per customer
    customer_data = df.groupby('Customer ID').agg({
        'Customer Name': 'first',
        'Phone': 'first',
        'Area': 'first',
        'Appointment Date': 'max',
        'Service': lambda x: list(x),
        'Service Category': lambda x: list(x)
    }).reset_index()
    
    customer_data.columns = ['Customer ID', 'Customer Name', 'Phone', 'Area', 
                             'Last Booking Date', 'Service History', 'Category History']
    
    # Find inactive customers
    inactive_customers = customer_data[customer_data['Last Booking Date'] < cutoff_date].copy()
    
    # Calculate days inactive
    inactive_customers['Days Inactive'] = (today - inactive_customers['Last Booking Date']).dt.days
    
    # Generate recommendations based on service history
    def recommend_service(service_history):
        """Smart recommendation based on previous services"""
        recommendations_map = {
            'Upper Lip Thread': 'Upper Lip Thread → Recommend: Chin Wax, Face Thread',
            'Eyebrows Thread': 'Eyebrows Thread → Recommend: Upper Lip Thread, Face Thread',
            'Face Thread': 'Face Thread → Recommend: Eyebrows Threading, Upper Lip',
            'Manicare Padicare Xpress': 'Manicure/Pedicure → Recommend: Foot Massage, Nail Design',
            'Face Facial': 'Facial → Recommend: Eye Treatment, Neck Massage',
            'Hair Color Roots From Customer': 'Hair Color → Recommend: Hair Treatment, Styling',
            'Wax Foot': 'Wax Foot → Recommend: Pedicure, Foot Massage',
            'Wax Hand And Arms': 'Wax Arms → Recommend: Underarm Shera, Manicure',
            'Hair Cut': 'Hair Cut → Recommend: Blowdry, Hair Treatment',
            'Hamam Adi': 'Hamam → Recommend: Full Body Massage, Facial'
        }
        
        # Get most common service
        most_common = Counter(service_history).most_common(1)
        if most_common:
            service = most_common[0][0]
            if service in recommendations_map:
                return recommendations_map[service]
        
        return 'Recommend: Facial, Threading, or Manicure Package'
    
    inactive_customers['Service Recommendation'] = inactive_customers['Service History'].apply(recommend_service)
    
    # Sort by days inactive
    inactive_customers = inactive_customers.sort_values('Days Inactive', ascending=False)
    
    # Save results
    output_df = inactive_customers[['Customer ID', 'Customer Name', 'Phone', 'Area', 
                                     'Last Booking Date', 'Days Inactive', 'Service Recommendation']].copy()
    output_df['Last Booking Date'] = output_df['Last Booking Date'].dt.strftime('%d %b, %Y')
    output_df.to_csv('outputs/Inactive_Customers_45Days.csv', index=False)
    
    print("\n" + "="*120)
    print("INACTIVE CUSTOMERS ANALYSIS (45+ Days)")
    print("="*120)
    print(f"Total Inactive Customers: {len(inactive_customers)}")
    print(f"Date Reference: {today.strftime('%d %b, %Y')}")
    print(f"Cutoff Date (45 days ago): {cutoff_date.strftime('%d %b, %Y')}")
    print("\n" + output_df.to_string(index=False))
    print("\n✓ Saved to: outputs/Inactive_Customers_45Days.csv")
    print("="*120)
    
    return inactive_customers

if __name__ == "__main__":
    analyze_inactive_customers()
