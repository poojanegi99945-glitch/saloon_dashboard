"""
REQUIREMENT 4: Time-Based Recommendations
Recommend services based on appointment timing (evening, weekend)
"""

import pandas as pd
from datetime import datetime

def analyze_time_based_recommendations():
    """Analyze appointments by time and provide recommendations"""
    
    # Load data
    df = pd.read_csv('Saloon_Sales_Data_3M.csv')
    df['Appointment Date'] = pd.to_datetime(df['Appointment Date'], format='%d %b, %Y')
    
    # Extract time from appointment time
    df['Hour'] = df['Appointment Time'].str.extract(r'(\d+)').astype(int)
    
    # Determine day of week
    df['Day of Week'] = df['Appointment Date'].dt.day_name()
    
    # Categorize time slots
    def categorize_time(hour):
        if hour >= 18:  # 6 PM or later
            return 'Evening (6 PM+)'
        elif hour >= 12:
            return 'Afternoon (12-6 PM)'
        else:
            return 'Morning (Before 12 PM)'
    
    df['Time Slot'] = df['Hour'].apply(categorize_time)
    
    # Categorize weekend vs weekday
    df['Is Weekend'] = df['Day of Week'].isin(['Saturday', 'Sunday'])
    
    # Analyze service popularity by time slot
    time_service_analysis = df.groupby('Time Slot').agg({
        'Service': lambda x: x.value_counts().head(5).index.tolist(),
        'Service Category': lambda x: x.value_counts().head(3).index.tolist(),
        'Appointment Code': 'count',
        'Price (KWD)': 'sum'
    }).reset_index()
    
    time_service_analysis.columns = ['Time Slot', 'Top Services', 'Top Categories', 
                                      'Total Appointments', 'Total Revenue']
    
    # Analyze weekend appointments
    weekend_analysis = df[df['Is Weekend']].groupby('Service Category').size().reset_index(name='Count')
    weekend_analysis = weekend_analysis.sort_values('Count', ascending=False)
    
    # Recommendations
    recommendations = []
    
    # Evening recommendations
    evening_services = df[df['Time Slot'] == 'Evening (6 PM+)']['Service'].value_counts().head(3)
    for service, count in evening_services.items():
        recommendations.append({
            'Time Slot': 'Evening (6 PM+)',
            'Recommendation': service,
            'Bookings': count,
            'Reason': 'Popular evening service - Recommend for relaxation'
        })
    
    # Weekend recommendations
    weekend_services = df[df['Is Weekend']]['Service'].value_counts().head(3)
    for service, count in weekend_services.items():
        recommendations.append({
            'Time Slot': 'Weekend',
            'Recommendation': service,
            'Bookings': count,
            'Reason': 'Popular weekend package - Recommend for full treatments'
        })
    
    # Morning recommendations
    morning_services = df[df['Time Slot'] == 'Morning (Before 12 PM)']['Service'].value_counts().head(2)
    for service, count in morning_services.items():
        recommendations.append({
            'Time Slot': 'Morning',
            'Recommendation': service,
            'Bookings': count,
            'Reason': 'Quick morning service'
        })
    
    rec_df = pd.DataFrame(recommendations)
    
    # Save results
    time_service_analysis.to_csv('outputs/Time_Based_Analysis.csv', index=False)
    rec_df.to_csv('outputs/Time_Based_Recommendations.csv', index=False)
    
    print("\n" + "="*120)
    print("TIME-BASED RECOMMENDATIONS ANALYSIS")
    print("="*120)
    
    print("\n--- APPOINTMENTS BY TIME SLOT ---")
    print(df['Time Slot'].value_counts().to_string())
    
    print("\n--- TOP SERVICES BY TIME SLOT ---")
    for time_slot in ['Morning (Before 12 PM)', 'Afternoon (12-6 PM)', 'Evening (6 PM+)']:
        services = df[df['Time Slot'] == time_slot]['Service'].value_counts().head(3)
        print(f"\n{time_slot}:")
        print(services.to_string())
    
    print("\n--- WEEKEND vs WEEKDAY ANALYSIS ---")
    print(f"Weekend Appointments: {df[df['Is Weekend']].shape[0]}")
    print(f"Weekday Appointments: {df[~df['Is Weekend']].shape[0]}")
    
    print(f"\n✓ Saved to: outputs/Time_Based_Recommendations.csv")
    print("="*120)
    
    return rec_df

if __name__ == "__main__":
    analyze_time_based_recommendations()
