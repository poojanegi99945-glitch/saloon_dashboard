import pandas as pd
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Load the data
df = pd.read_csv('Saloon_Sales_Data_3M.csv')

# Convert Appointment Date to datetime
df['Appointment Date'] = pd.to_datetime(df['Appointment Date'], format='%d %b, %Y')

# Reference date (Today: March 17, 2026)
today = datetime(2026, 3, 17)
cutoff_date = today - timedelta(days=45)  # 45 days ago = February 1, 2026

print(f"Today's Date: {today.strftime('%d %b, %Y')}")
print(f"Cutoff Date (45 days ago): {cutoff_date.strftime('%d %b, %Y')}")
print("=" * 100)

# Get the last booking date for each customer
customer_last_booking = df.groupby('Customer ID').agg({
    'Customer Name': 'first',
    'Phone': 'first',
    'Appointment Date': 'max',
    'Service': lambda x: list(x)  # Keep list of all services taken
}).reset_index()

customer_last_booking.columns = ['Customer ID', 'Customer Name', 'Phone', 'Last Booking Date', 'Service History']

# Find inactive customers (last booking before cutoff date)
inactive_customers = customer_last_booking[customer_last_booking['Last Booking Date'] < cutoff_date].copy()

print(f"\nTotal Customers: {len(customer_last_booking)}")
print(f"Inactive Customers (45+ days): {len(inactive_customers)}")
print("\n" + "=" * 100)
print("INACTIVE CUSTOMERS REPORT")
print("=" * 100)

# Function to recommend services based on service history
def recommend_service(service_history):
    """
    Recommend services based on customer's previous service history
    """
    from collections import Counter
    
    service_counts = Counter(service_history)
    most_common = service_counts.most_common(2)  # Top 2 services
    
    # Service recommendations based on previous services
    recommendations_map = {
        'Upper Lip Thread': ['Under Arm Shera', 'Chin Wax Or Thread', 'Face Thread'],
        'Eyebrows Thread': ['Upper Lip Thread', 'Face Thread', 'Chin Wax Or Thread'],
        'Face Thread': ['Upper Lip Thread', 'Eyebrows Thread', 'Chin Wax Or Thread'],
        'Manicare Padicare Xpress': ['Pedicure', 'Nail Polish Hand', 'Foot Pedicare'],
        'Face Facial': ['Facial masks', 'Eye treatment', 'Neck Massage'],
        'Hair Color Roots From Customer': ['Hair Treatment', 'Blowedry', 'Hair Cut'],
        'Wax Foot': ['Pedicure', 'Foot Massage'],
        'Wax Hand And Arms': ['Under Arm Shera', 'Manicure'],
    }
    
    recommendations = set()
    for service, count in most_common:
        if service in recommendations_map:
            recommendations.update(recommendations_map[service][:2])  # Get top 2 recommendations
    
    if not recommendations:
        # Default recommendations if no specific mapping found
        recommendations = ['Threading', 'Facial', 'Manicure/Pedicure']
    
    return ', '.join(list(recommendations)[:3])

# Add recommendation column
inactive_customers['Service Recommendation'] = inactive_customers['Service History'].apply(recommend_service)

# Sort by days inactive (descending)
inactive_customers['Days Inactive'] = (today - inactive_customers['Last Booking Date']).dt.days
inactive_customers = inactive_customers.sort_values('Days Inactive', ascending=False)

# Display the report
display_df = inactive_customers[['Customer Name', 'Phone', 'Last Booking Date', 'Days Inactive', 'Service Recommendation']].copy()
display_df['Last Booking Date'] = display_df['Last Booking Date'].dt.strftime('%d %b, %Y')

print(display_df.to_string(index=False))

# Save to CSV
output_file = 'Inactive_Customers_45Days_Recommendations.csv'
inactive_customers[['Customer ID', 'Customer Name', 'Phone', 'Last Booking Date', 'Days Inactive', 'Service Recommendation']].to_csv(
    output_file, index=False
)

print("\n" + "=" * 100)
print(f"✓ Report saved to: {output_file}")
print(f"✓ Total Inactive Customers: {len(inactive_customers)}")
print("=" * 100)
