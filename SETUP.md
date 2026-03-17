# 🏨 SALON AI PROJECT - QUICK SETUP GUIDE

## ⚡ Installation & Launch (3 Steps)

### Windows Users:
```
1. Double-click: START.bat
2. Wait for setup to complete
3. Browser opens automatically at http://localhost:7860/
```

### Mac/Linux Users:
```bash
1. chmod +x START.sh
2. ./START.sh
3. Open http://localhost:7860/ in browser
```

---

## 📦 Manual Setup (if auto-script fails)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Generate Reports
```bash
python run_all_analyses.py
```

### Step 3: Launch Dashboard
```bash
python dashboard_gradio.py
```

Then open: **http://localhost:7860/**

---

## 📊 Generated Output Files

After running analyses, check the `outputs/` folder:
- ✅ `Inactive_Customers_45Days.csv` - Inactive customers with recommendations
- ✅ `Customer_Segmentation.csv` - Customer segments and metrics
- ✅ `Upsell_Recommendations.csv` - Cross-sell opportunities
- ✅ `Time_Based_Recommendations.csv` - Time slot analysis
- ✅ `Area_Based_Recommendations.csv` - Geographic analysis

---

## 🎯 What the Dashboard Does

### 7 Interactive Tabs:
1. **📊 Overview** - Key performance indicators
2. **👥 Segmentation** - Customer segments breakdown
3. **💤 Inactive Customers** - 45+ days inactive list with recommendations
4. **🎯 Upsell** - Smart service recommendations per customer
5. **⏰ Time-Based** - Optimize services by time slot
6. **📍 Area-Based** - Top services by location
7. **📈 Analytics** - Revenue trends, staff performance, etc.

---

## ❓ Troubleshooting

**Q: Dashboard won't open**
- Check if port 7860 is available
- Try: `python dashboard_gradio.py --server_port 8000`

**Q: "ModuleNotFoundError: No module named 'gradio'"**
- Run: `pip install --upgrade gradio pandas plotly`

**Q: CSV file not found**
- Ensure `Saloon_Sales_Data_3M.csv` is in the project folder

**Q: No data appearing**
- Delete `outputs/` folder: `rmdir outputs` (or `rm -r outputs/` on Mac/Linux)
- Rerun: `python run_all_analyses.py`

---

## 📞 Project Structure

```
Saloon AI Project/
├── START.bat (Windows)
├── START.sh (Mac/Linux)
├── Saloon_Sales_Data_3M.csv (Your data)
├── analysis_1_inactive_customers.py
├── analysis_2_customer_segmentation.py
├── analysis_3_upsell_recommendations.py
├── analysis_4_time_based_recommendations.py
├── analysis_5_area_based_recommendations.py
├── run_all_analyses.py
├── dashboard_gradio.py (Main dashboard app)
├── requirements.txt
├── README.md
├── SETUP.md (This file)
└── outputs/ (Generated reports)
```

---

## 🚀 Next Steps

1. ✅ Run START.bat (or START.sh)
2. ✅ Wait for dashboard to launch
3. ✅ Explore all 7 tabs
4. ✅ Download CSV reports from outputs/
5. ✅ Use insights to improve salon operations

---

**Enjoy your Salon AI Dashboard! 🎉**
