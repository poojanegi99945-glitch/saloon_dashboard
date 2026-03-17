"""
REQUIREMENT 3: Smart Upsell Recommendations
Recommends complementary/upgrade services based on service history
"""

import pandas as pd
from collections import Counter

def generate_upsell_recommendations():
    """Generate smart upsell recommendations"""
    
    # Load data
    df = pd.read_csv('Saloon_Sales_Data_3M.csv')
    
    # Service pairing recommendations
    upsell_map = {
        'Upper Lip Thread': ['Chin Wax Or Thread', 'Face Thread', 'Eyebrows Thread'],
        'Eyebrows Thread': ['Upper Lip Thread', 'Face Thread', 'Chin Wax Or Thread'],
        'Face Thread': ['Upper Lip Thread', 'Eyebrows Thread', 'Chin Wax Or Thread'],
        'Chin Wax Or Thread': ['Upper Lip Thread', 'Face Thread', 'Eyebrows Bleach Without Color'],
        'Manicare Padicare Xpress': ['Foot Pedicare', 'Nail Polish Hand', 'Manicare Hands'],
        'Manicare Hands': ['Foot Pedicare', 'Nail Polish Hand', 'Manicare Padicare Xpress'],
        'Foot Pedicare': ['Manicare Hands', 'Nail Polish Hand', 'Manicare Padicare Xpress'],
        'Face Facial': ['Eye Treatment', 'Neck Massage', 'Facial masks'],
        'Hair Color Roots From Customer': ['Hair Treatment', 'Blowedry Mediam Hair Half Back', 'Style Haircut'],
        'Hair Treatment': ['Blowedry Mediam Hair Half Back', 'Style Haircut', 'Hair Color Roots From Customer'],
        'Wax Foot': ['Foot Pedicare', 'Pedicare', 'Manicare Padicare Xpress'],
        'Wax Hand And Arms': ['Under Arm Shera', 'Manicare Hands', 'Eyebrows Bleach Without Color'],
        'Under Arm Shera': ['Wax Hand And Arms', 'Shera Foots And Thighs', 'Manicare Hands'],
        'Shera Foots And Thighs': ['Under Arm Shera', 'Wax Foot', 'Foot Pedicare'],
        'Hamam Adi': ['Manicare Padicare Xpress', 'Face Facial', 'Hair Washing']
    }
    
    # Get customer service history
    customer_services = df.groupby('Customer ID').agg({
        'Customer Name': 'first',
        'Phone': 'first',
        'Service': lambda x: list(x),
        'Service Category': lambda x: list(x)
    }).reset_index()
    
    # Generate recommendations
    recommendations_list = []
    
    for idx, row in customer_services.iterrows():
        customer_id = row['Customer ID']
        customer_name = row['Customer Name']
        phone = row['Phone']
        services = row['Service']
        
        # Get most recent service
        if services:
            most_common_services = Counter(services).most_common(3)
            
            for service, count in most_common_services:
                if service in upsell_map:
                    recommended = upsell_map[service]
                    # Only recommend services not already booked
                    for rec_service in recommended:
                        if rec_service not in services:
                            recommendations_list.append({
                                'Customer ID': customer_id,
                                'Customer Name': customer_name,
                                'Phone': phone,
                                'Current Service': service,
                                'Recommended Service': rec_service,
                                'Times Booked': count,
                                'Priority': 'High' if count >= 2 else 'Medium'
                            })
                            break  # One recommendation per current service
    
    # Create dataframe
    upsell_df = pd.DataFrame(recommendations_list)
    
    # Remove duplicates and keep top recommendations
    upsell_df = upsell_df.drop_duplicates(subset=['Customer ID', 'Current Service'])
    
    # Sort by priority
    upsell_df = upsell_df.sort_values(['Priority', 'Times Booked'], ascending=[False, False])
    
    # Save results
    upsell_df.to_csv('outputs/Upsell_Recommendations.csv', index=False)
    
    print("\n" + "="*120)
    print("SMART UPSELL RECOMMENDATIONS")
    print("="*120)
    print(f"Total Recommendations: {len(upsell_df)}")
    print("\n--- TOP RECOMMENDATIONS (HIGH PRIORITY) ---")
    high_priority = upsell_df[upsell_df['Priority'] == 'High'].head(10)
    print(high_priority.to_string(index=False))
    
    print(f"\n✓ Saved to: outputs/Upsell_Recommendations.csv")
    print("="*120)
    
    return upsell_df

if __name__ == "__main__":
    generate_upsell_recommendations()
