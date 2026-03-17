"""
REQUIREMENT 5: Area-Based Recommendations
Analyze and recommend services based on geographic areas
"""

import pandas as pd

def analyze_area_based_recommendations():
    """Analyze services popular by area"""
    
    # Load data
    df = pd.read_csv('Saloon_Sales_Data_3M.csv')
    
    # Remove rows with missing area
    df = df.dropna(subset=['Area'])
    df['Area'] = df['Area'].str.strip()
    
    # Get unique areas
    areas = df['Area'].unique()
    
    area_analysis = []
    
    for area in sorted(areas):
        area_data = df[df['Area'] == area]
        
        # Top services in this area
        top_services = area_data['Service'].value_counts().head(3)
        top_categories = area_data['Service Category'].value_counts().head(2)
        
        # Calculate metrics
        total_customers = area_data['Customer ID'].nunique()
        total_appointments = len(area_data)
        total_revenue = area_data['Price (KWD)'].sum()
        avg_spend = total_revenue / total_customers if total_customers > 0 else 0
        
        # Get recommendation
        recommendation = top_services.index[0] if len(top_services) > 0 else 'N/A'
        
        area_analysis.append({
            'Area': area,
            'Total Customers': total_customers,
            'Total Appointments': total_appointments,
            'Total Revenue': round(total_revenue, 2),
            'Avg Spend Per Customer': round(avg_spend, 2),
            'Top Service Recommendation': recommendation,
            'Top Service Count': top_services.iloc[0] if len(top_services) > 0 else 0,
            'Second Service': top_services.index[1] if len(top_services) > 1 else 'N/A',
            'Top Category': top_categories.index[0] if len(top_categories) > 0 else 'N/A'
        })
    
    # Create dataframe
    area_df = pd.DataFrame(area_analysis)
    area_df = area_df.sort_values('Total Revenue', ascending=False)
    
    # Save results
    area_df.to_csv('outputs/Area_Based_Recommendations.csv', index=False)
    
    print("\n" + "="*120)
    print("AREA-BASED RECOMMENDATIONS ANALYSIS")
    print("="*120)
    print(f"Total Areas: {len(areas)}")
    
    print("\n--- AREA ANALYSIS (TOP 10 BY REVENUE) ---")
    print(area_df.head(10).to_string(index=False))
    
    print("\n--- AREA-WISE SERVICE RECOMMENDATIONS ---")
    for idx, row in area_df.iterrows():
        print(f"\n{row['Area']}:")
        print(f"  Customers: {row['Total Customers']}")
        print(f"  Revenue: KWD {row['Total Revenue']:.2f}")
        print(f"  Recommended Service: {row['Top Service Recommendation']} ({int(row['Top Service Count'])} bookings)")
        print(f"  Top Category: {row['Top Category']}")
    
    print(f"\n✓ Saved to: outputs/Area_Based_Recommendations.csv")
    print("="*120)
    
    return area_df

if __name__ == "__main__":
    analyze_area_based_recommendations()
