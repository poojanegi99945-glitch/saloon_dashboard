"""
Central Data Processing Module
Loads and processes all salon data for analysis
"""

import pandas as pd
from datetime import datetime, timedelta
import pickle
import warnings
warnings.filterwarnings('ignore')

def load_and_prepare_data():
    """Load CSV and prepare main dataframe"""
    df = pd.read_csv('Saloon_Sales_Data_3M.csv')
    
    # Convert Appointment Date to datetime
    df['Appointment Date'] = pd.to_datetime(df['Appointment Date'], format='%d %b, %Y')
    
    return df

def get_reference_date():
    """Get reference date (March 17, 2026)"""
    return datetime(2026, 3, 17)

def save_pickle(data, filename):
    """Save data as pickle"""
    with open(f'outputs/{filename}', 'wb') as f:
        pickle.dump(data, f)

def load_pickle(filename):
    """Load pickle file"""
    with open(f'outputs/{filename}', 'rb') as f:
        return pickle.load(f)

if __name__ == "__main__":
    print("Data Processor Module Ready")
