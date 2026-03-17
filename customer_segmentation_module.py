"""
Customer Segmentation Distribution Module
Lists all customers with their segment tags and key metrics
"""

import pandas as pd
from collections import defaultdict

def display_customer_segmentation():
    """Display customers grouped by segment with detailed information"""
    
    # Load segmentation data
    try:
        segment_df = pd.read_csv('outputs/Customer_Segmentation.csv')
    except FileNotFoundError:
        print("❌ Error: Customer_Segmentation.csv not found in outputs/")
        print("Run: python run_all_analyses.py")
        return
    
    # Group customers by segment
    segments = {
        'High-value customers': [],
        'Beauty maintenance customers': [],
        'Luxury customers': [],
        'Occasional customers': []
    }
    
    # Populate segments
    for idx, row in segment_df.iterrows():
        segment_info = {
            'name': row['Customer Name'],
            'phone': row['Phone'],
            'area': row['Area'],
            'bookings': row['Total Bookings'],
            'spent': row['Total Spent'],
            'avg_value': row['Avg Booking Value']
        }
        
        segment = row['Segment']
        if segment in segments:
            segments[segment].append(segment_info)
    
    # Display results
    print("\n" + "="*140)
    print("🏨 CUSTOMER SEGMENTATION DISTRIBUTION MODULE")
    print("="*140)
    
    total_customers = len(segment_df)
    
    # High-value Customers
    print(f"\n{'='*140}")
    print(f"🌟 HIGH-VALUE CUSTOMERS ({len(segments['High-value customers'])}/{total_customers} customers = {len(segments['High-value customers'])/total_customers*100:.1f}%)")
    print(f"{'='*140}")
    print(f"{'Customer Name':<30} {'Phone':<15} {'Area':<20} {'Bookings':<10} {'Total Spent':<15} {'Avg Value':<12}")
    print("-"*140)
    
    for customer in sorted(segments['High-value customers'], key=lambda x: x['spent'], reverse=True):
        print(f"{customer['name']:<30} {str(customer['phone']):<15} {customer['area']:<20} {int(customer['bookings']):<10} KWD {customer['spent']:<13.2f} KWD {customer['avg_value']:.2f}")
    
    if len(segments['High-value customers']) > 0:
        total_revenue_high = sum(c['spent'] for c in segments['High-value customers'])
        print(f"\n📊 Segment Stats: Total Revenue: KWD {total_revenue_high:.2f} | Avg Revenue/Customer: KWD {total_revenue_high/len(segments['High-value customers']):.2f}")
    
    # Beauty Maintenance Customers
    print(f"\n{'='*140}")
    print(f"💇 BEAUTY MAINTENANCE CUSTOMERS ({len(segments['Beauty maintenance customers'])}/{total_customers} customers = {len(segments['Beauty maintenance customers'])/total_customers*100:.1f}%)")
    print(f"{'='*140}")
    print(f"{'Customer Name':<30} {'Phone':<15} {'Area':<20} {'Bookings':<10} {'Total Spent':<15} {'Avg Value':<12}")
    print("-"*140)
    
    for customer in sorted(segments['Beauty maintenance customers'], key=lambda x: x['spent'], reverse=True):
        print(f"{customer['name']:<30} {str(customer['phone']):<15} {customer['area']:<20} {int(customer['bookings']):<10} KWD {customer['spent']:<13.2f} KWD {customer['avg_value']:.2f}")
    
    if len(segments['Beauty maintenance customers']) > 0:
        total_revenue_beauty = sum(c['spent'] for c in segments['Beauty maintenance customers'])
        print(f"\n📊 Segment Stats: Total Revenue: KWD {total_revenue_beauty:.2f} | Avg Revenue/Customer: KWD {total_revenue_beauty/len(segments['Beauty maintenance customers']):.2f}")
    
    # Luxury Customers
    print(f"\n{'='*140}")
    print(f"💎 LUXURY CUSTOMERS ({len(segments['Luxury customers'])}/{total_customers} customers = {len(segments['Luxury customers'])/total_customers*100:.1f}%)")
    print(f"{'='*140}")
    print(f"{'Customer Name':<30} {'Phone':<15} {'Area':<20} {'Bookings':<10} {'Total Spent':<15} {'Avg Value':<12}")
    print("-"*140)
    
    for customer in sorted(segments['Luxury customers'], key=lambda x: x['spent'], reverse=True):
        print(f"{customer['name']:<30} {str(customer['phone']):<15} {customer['area']:<20} {int(customer['bookings']):<10} KWD {customer['spent']:<13.2f} KWD {customer['avg_value']:.2f}")
    
    if len(segments['Luxury customers']) > 0:
        total_revenue_luxury = sum(c['spent'] for c in segments['Luxury customers'])
        print(f"\n📊 Segment Stats: Total Revenue: KWD {total_revenue_luxury:.2f} | Avg Revenue/Customer: KWD {total_revenue_luxury/len(segments['Luxury customers']):.2f}")
    
    # Occasional Customers
    print(f"\n{'='*140}")
    print(f"🎫 OCCASIONAL CUSTOMERS ({len(segments['Occasional customers'])}/{total_customers} customers = {len(segments['Occasional customers'])/total_customers*100:.1f}%)")
    print(f"{'='*140}")
    print(f"{'Customer Name':<30} {'Phone':<15} {'Area':<20} {'Bookings':<10} {'Total Spent':<15} {'Avg Value':<12}")
    print("-"*140)
    
    for customer in sorted(segments['Occasional customers'], key=lambda x: x['spent'], reverse=True):
        print(f"{customer['name']:<30} {str(customer['phone']):<15} {customer['area']:<20} {int(customer['bookings']):<10} KWD {customer['spent']:<13.2f} KWD {customer['avg_value']:.2f}")
    
    if len(segments['Occasional customers']) > 0:
        total_revenue_occasional = sum(c['spent'] for c in segments['Occasional customers'])
        print(f"\n📊 Segment Stats: Total Revenue: KWD {total_revenue_occasional:.2f} | Avg Revenue/Customer: KWD {total_revenue_occasional/len(segments['Occasional customers']):.2f}")
    
    # Summary
    print(f"\n{'='*140}")
    print("📊 OVERALL SEGMENTATION SUMMARY")
    print(f"{'='*140}")
    
    summary_data = []
    for segment_name in segments:
        count = len(segments[segment_name])
        total_spent = sum(c['spent'] for c in segments[segment_name])
        avg_spent = total_spent / count if count > 0 else 0
        pct = (count / total_customers) * 100
        
        summary_data.append({
            'Segment': segment_name,
            'Count': count,
            'Percentage': f"{pct:.1f}%",
            'Total Revenue': f"KWD {total_spent:.2f}",
            'Avg/Customer': f"KWD {avg_spent:.2f}"
        })
    
    summary_df = pd.DataFrame(summary_data)
    print(summary_df.to_string(index=False))
    
    print(f"\n✅ Total Customers: {total_customers}")
    print(f"✅ Total Revenue: KWD {segment_df['Total Spent'].sum():.2f}")
    print(f"{'='*140}\n")

def export_segmentation_by_tag():
    """Export segmented customers to separate CSV files"""
    
    try:
        segment_df = pd.read_csv('outputs/Customer_Segmentation.csv')
    except FileNotFoundError:
        print("❌ Error: Customer_Segmentation.csv not found")
        return
    
    segments = {
        'High-value customers': 'outputs/Segment_HighValue.csv',
        'Beauty maintenance customers': 'outputs/Segment_BeautyMaintenance.csv',
        'Luxury customers': 'outputs/Segment_Luxury.csv',
        'Occasional customers': 'outputs/Segment_Occasional.csv'
    }
    
    print("\n📥 Exporting segmented customer lists...")
    
    for segment_name, filename in segments.items():
        segment_data = segment_df[segment_df['Segment'] == segment_name]
        segment_data.to_csv(filename, index=False)
        print(f"✅ {filename} ({len(segment_data)} customers)")
    
    print("\n📁 All segment files exported to outputs/ folder")

if __name__ == "__main__":
    display_customer_segmentation()
    export_segmentation_by_tag()
