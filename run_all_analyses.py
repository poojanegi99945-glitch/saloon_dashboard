"""
Master Data Processing Script
Runs all analyses and prepares data for Gradio dashboard
"""

import pandas as pd
from datetime import datetime, timedelta
import sys
sys.stdout.reconfigure(encoding='utf-8')

def run_all_analyses():
    """Run all analysis scripts"""
    
    print("\n" + "="*120)
    print("SALON AI - RUNNING ALL ANALYSES")
    print("="*120)
    
    try:
        print("\n[1/5] Running Inactive Customers Analysis...")
        from analysis_1_inactive_customers import analyze_inactive_customers
        inactive_df = analyze_inactive_customers()
        
        print("\n[2/5] Running Customer Segmentation...")
        from analysis_2_customer_segmentation import segment_customers
        segment_df, segment_summary = segment_customers()
        
        print("\n[3/5] Running Upsell Recommendations...")
        from analysis_3_upsell_recommendations import generate_upsell_recommendations
        upsell_df = generate_upsell_recommendations()
        
        print("\n[4/5] Running Time-Based Recommendations...")
        from analysis_4_time_based_recommendations import analyze_time_based_recommendations
        time_df = analyze_time_based_recommendations()
        
        print("\n[5/5] Running Area-Based Recommendations...")
        from analysis_5_area_based_recommendations import analyze_area_based_recommendations
        area_df = analyze_area_based_recommendations()
        
        print("\n" + "="*120)
        print("✓ ALL ANALYSES COMPLETED SUCCESSFULLY")
        print("="*120)
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = run_all_analyses()
    sys.exit(0 if success else 1)
