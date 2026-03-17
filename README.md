# 🏨 SALON AI PROJECT

## 📋 Project Overview

A comprehensive AI-powered salon management and analytics platform featuring:
- **Inactive Customer Analysis** - Identify and re-engage dormant customers
- **Customer Segmentation** - Classify customers into 4 strategic segments
- **Smart Upsell Recommendations** - Recommend complementary services
- **Time-Based Recommendations** - Optimize services by appointment timing
- **Area-Based Analysis** - Identify patterns by geographic location
- **Interactive Dashboard** - Beautiful Gradio-based analytics interface

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run All Analyses

```bash
python run_all_analyses.py
```

This will:
- Process the CSV data
- Generate all 5 analysis reports
- Save results to `outputs/` folder

### 3. Launch Dashboard

```bash
python dashboard_gradio.py
```

Then open your browser to: **http://localhost:7860/**

---

## 📁 Project Structure

```
Saloon AI Project/
├── Saloon_Sales_Data_3M.csv                    # Raw data
├── 
├── analysis_1_inactive_customers.py            # Inactive customer analysis
├── analysis_2_customer_segmentation.py         # Customer segmentation
├── analysis_3_upsell_recommendations.py        # Upsell recommendations
├── analysis_4_time_based_recommendations.py    # Time-based analysis
├── analysis_5_area_based_recommendations.py    # Area-based analysis
├── 
├── run_all_analyses.py                         # Master script (RUN THIS FIRST)
├── dashboard_gradio.py                         # Gradio dashboard (RUN THIS SECOND)
├── data_processor.py                           # Data utilities
├── requirements.txt                            # Dependencies
├── README.md                                   # This file
└── outputs/                                    # Generated reports
    ├── Inactive_Customers_45Days.csv
    ├── Customer_Segmentation.csv
    ├── Upsell_Recommendations.csv
    ├── Time_Based_Recommendations.csv
    ├── Area_Based_Recommendations.csv
    └── Time_Based_Analysis.csv
```

---

## 📊 Dashboard Features

### Tab 1: 📊 Overview Metrics
- Total Revenue (KWD)
- Total Customers
- Total Appointments
- Inactive Customers Count
- Average Booking Value

### Tab 2: 👥 Customer Segmentation
- **Segments:**
  - High-value customers (Frequent bookings)
  - Beauty maintenance (Threading, waxing)
  - Luxury customers (Facials, packages)
  - Occasional customers (Rare bookings)
- Distribution pie chart
- Detailed metrics table

### Tab 3: 💤 Inactive Customers (45+ Days)
- List of inactive customers
- Contact information
- Last booking date
- Recommended services based on history
- Filterable by days
- Export to CSV

### Tab 4: 🎯 Smart Upsell Recommendations
- Select customer by name
- View current services booked
- See recommended complementary services
- Priority level indicator

### Tab 5: ⏰ Time-Based Recommendations
- Appointments by time slot (Morning/Afternoon/Evening)
- Weekend vs weekday analysis
- Popular services by time
- Smart recommendations for each time slot

### Tab 6: 📍 Area-Based Analysis
- Top areas by revenue
- Service recommendations per area
- Customer distribution by location
- Revenue breakdown

### Tab 7: 📈 Business Analytics
- Revenue trend over time
- Service category popularity
- Staff performance leaderboard
- Payment method distribution
- Top customers by revenue

---

## 🔍 Analysis Details

### Requirement 1: Inactive Customers (45 Days)
**Output:** `Inactive_Customers_45Days.csv`

Identifies customers with no bookings in the last 45 days and recommends services based on their history.

**Columns:**
- Customer ID
- Customer Name
- Phone
- Area
- Last Booking Date
- Days Inactive
- Service Recommendation

---

### Requirement 2: Customer Segmentation
**Output:** `Customer_Segmentation.csv`

Segments customers into 4 categories based on booking frequency and service type.

**Logic:**
- **High-value:** ≥3 bookings, ≥KWD 50 spent
- **Beauty maintenance:** Primarily threading/waxing services
- **Luxury:** Facials/packages with ≥KWD 30 spent
- **Occasional:** All others

---

### Requirement 3: Smart Upsell Recommendations
**Output:** `Upsell_Recommendations.csv`

Recommends complementary services based on customer's booking history.

**Example Pairings:**
- Eyebrow Thread → Upper Lip Thread, Face Thread
- Manicure → Pedicure, Nail Design
- Facial → Eye Treatment, Neck Massage

---

### Requirement 4: Time-Based Recommendations
**Output:** `Time_Based_Recommendations.csv`

Analyzes service popularity by time slot.

**Recommendations:**
- **Morning:** Quick services, maintenance
- **Afternoon:** Flexible options
- **Evening (6 PM+):** Facials, relaxation packages
- **Weekend:** Full packages, luxury treatments

---

### Requirement 5: Area-Based Recommendations
**Output:** `Area_Based_Recommendations.csv`

Identifies most popular services in each geographic area.

**Includes:**
- Top service per area
- Customer count
- Total revenue
- Average spend per customer

---

## 📈 Key Metrics

- **Total Revenue:** Sum of all service prices
- **Total Customers:** Unique customer count
- **Average Booking Value:** Total revenue / Total appointments
- **Inactive Rate:** Customers with no activity in 45 days
- **Segment Distribution:** Percentage breakdown by segment

---

## 🛠️ Customization

### Change Inactive Days Threshold
Edit `analysis_1_inactive_customers.py`:
```python
cutoff_date = today - timedelta(days=45)  # Change 45 to desired days
```

### Add New Service Recommendations
Edit `analysis_3_upsell_recommendations.py`:
```python
upsell_map = {
    'Your Service': ['Recommended Service 1', 'Recommended Service 2']
}
```

### Modify Time Slots
Edit `analysis_4_time_based_recommendations.py`:
```python
def categorize_time(hour):
    if hour >= 18:  # Change 18 to desired hour
        return 'Evening'
```

---

## 🐛 Troubleshooting

### Dashboard won't launch
```bash
# Check if port 7860 is available
# Or use a different port:
# python -c "from dashboard_gradio import dashboard; dashboard.launch(server_port=8000)"
```

### Missing CSV files
Ensure `Saloon_Sales_Data_3M.csv` is in the project root directory.

### Gradio connection issues
Update Gradio:
```bash
pip install --upgrade gradio
```

---

## 📞 Support

For issues or questions, check:
1. All CSV files are properly formatted
2. Dependencies are installed: `pip install -r requirements.txt`
3. Run analyses first: `python run_all_analyses.py`

---

## 📝 License

This project is owned by the Salon owner. All data and insights are confidential.

---

**Last Updated:** March 17, 2026
