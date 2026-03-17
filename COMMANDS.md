# 💻 SALON AI PROJECT - COMMAND REFERENCE

## ⚡ QUICKEST WAY TO START (Copy & Paste Ready)

### Windows Users:
```
START.bat
```
Just double-click the file!

### Mac/Linux Users:
```bash
chmod +x START.sh && ./START.sh
```

---

## 📜 DETAILED COMMAND GUIDE

### 1️⃣ Install Dependencies (Do Once)
```bash
pip install -r requirements.txt
```

**Installs:**
- pandas (data manipulation)
- plotly (visualizations) 
- gradio (web framework)
- numpy, matplotlib, seaborn

---

### 2️⃣ Run All Analyses (Generates Reports)
```bash
python run_all_analyses.py
```

**Output:**
- Inactive_Customers_45Days.csv
- Customer_Segmentation.csv
- Upsell_Recommendations.csv
- Time_Based_Recommendations.csv
- Area_Based_Recommendations.csv
- Time_Based_Analysis.csv

**Time needed:** ~5 seconds

---

### 3️⃣ Launch Dashboard (The Main App)
```bash
python dashboard_gradio.py
```

**Opens:** http://localhost:7860/

**To stop:** Press Ctrl+C in terminal

---

### 4️⃣ Individual Analysis Scripts (If needed)

**Just Inactive Customers:**
```bash
python analysis_1_inactive_customers.py
```

**Just Customer Segmentation:**
```bash
python analysis_2_customer_segmentation.py
```

**Just Upsell Recommendations:**
```bash
python analysis_3_upsell_recommendations.py
```

**Just Time-Based Analysis:**
```bash
python analysis_4_time_based_recommendations.py
```

**Just Area-Based Analysis:**
```bash
python analysis_5_area_based_recommendations.py
```

---

## 🔧 TROUBLESHOOTING COMMANDS

### Check Python Installation
```bash
python --version
```
Should show: Python 3.x.x

### Check Installed Packages
```bash
pip list | find "gradio"
```
Should show: gradio 3.50.0 (or higher)

### Reinstall All Packages
```bash
pip install -r requirements.txt --upgrade
```

### Clear Output & Regenerate
```bash
rmdir outputs /s  (Windows)
rm -r outputs     (Mac/Linux)
python run_all_analyses.py
```

### Use Different Port for Dashboard
```bash
python dashboard_gradio.py --server_port 8000
```
Then open: http://localhost:8000/

### Check if Port 7860 is Busy
```bash
netstat -an | find "7860"  (Windows)
lsof -i :7860              (Mac/Linux)
```

---

## 📂 BASIC FILE OPERATIONS

### List Project Files
```bash
dir                        (Windows)
ls -la                     (Mac/Linux)
```

### List CSV Output Files
```bash
dir outputs\*.csv         (Windows)
ls outputs/*.csv          (Mac/Linux)
```

### Open CSV File with Python
```bash
python -c "import pandas as pd; df = pd.read_csv('outputs/Inactive_Customers_45Days.csv'); print(df.head(10))"
```

### Count Rows in CSV
```bash
python -c "import pandas as pd; df = pd.read_csv('outputs/Inactive_Customers_45Days.csv'); print(f'Records: {len(df)}')"
```

---

## 🎯 WORKFLOW COMMANDS (Copy & Paste Sequences)

### Complete Fresh Setup (Windows)
```batch
pip install -r requirements.txt
python run_all_analyses.py
python dashboard_gradio.py
```

### Complete Fresh Setup (Mac/Linux)
```bash
pip3 install -r requirements.txt
python3 run_all_analyses.py
python3 dashboard_gradio.py
```

### Regenerate Reports Only (No Dashboard)
```bash
python run_all_analyses.py
echo ✓ Done! Check outputs/ folder
```

### Testing Single Analysis
```bash
python analysis_1_inactive_customers.py
echo Review: outputs/Inactive_Customers_45Days.csv
```

---

## 📊 DATA INSPECTION COMMANDS

### View Inactive Customers Preview (First 10)
```bash
python -c "
import pandas as pd
df = pd.read_csv('outputs/Inactive_Customers_45Days.csv')
print(df[['Customer Name', 'Phone', 'Days Inactive', 'Service Recommendation']].head(10))
"
```

### View Segment Distribution
```bash
python -c "
import pandas as pd
df = pd.read_csv('outputs/Customer_Segmentation.csv')
print(df['Segment'].value_counts())
"
```

### View Top 5 Upsell Opportunities
```bash
python -c "
import pandas as pd
df = pd.read_csv('outputs/Upsell_Recommendations.csv')
print(df[df['Priority']=='HIGH'].head(5))
"
```

### View Area Statistics
```bash
python -c "
import pandas as pd
df = pd.read_csv('outputs/Area_Based_Recommendations.csv')
print(df[['Area', 'Total Customers', 'Total Revenue']].sort_values('Total Revenue', ascending=False).head(10))
"
```

---

## 🔍 DEBUGGING COMMANDS

### Check Data File Integrity
```bash
python -c "
import pandas as pd
df = pd.read_csv('Saloon_Sales_Data_3M.csv')
print(f'Rows: {len(df)}, Columns: {len(df.columns)}')
print(f'Missing values: {df.isna().sum().sum()}')
print('✓ Data file OK' if len(df) > 0 else '✗ Data file empty')
"
```

### Test Dashboard Only
```bash
python -c "from dashboard_gradio import dashboard; print('✓ Dashboard imports OK')"
```

### Test All Imports
```bash
python -c "
import pandas, numpy, plotly, gradio
print('✓ All packages loaded successfully')
"
```

### Show Current Directory
```bash
cd                  (Windows)
pwd                 (Mac/Linux)
```

---

## 🚀 ADVANCED USAGE

### Run Analyses with Console Output
```bash
python run_all_analyses.py 2>&1 | tee output.log
```
Saves console output to output.log file

### Schedule Daily Analysis (Windows Task Scheduler)
```batch
schtasks /create /tn "Salon AI Daily Analysis" /tr "python run_all_analyses.py" /sc daily /st 08:00:00
```

### Schedule Daily Analysis (Mac/Linux Cron)
```bash
0 8 * * * cd /path/to/salon/ai && python3 run_all_analyses.py
```
Runs at 8 AM every day

---

## 📈 PERFORMANCE COMMANDS

### Measure Analysis Time
```bash
python -c "
import time
start = time.time()
exec(open('run_all_analyses.py').read())
print(f'Total time: {time.time() - start:.2f} seconds')
"
```

### Monitor Dashboard Performance
```bash
python dashboard_gradio.py --share
```
Creates sharable link + shows logs

---

## 🎯 BATCH OPERATIONS

### Backup All Output Files
```bash
copy outputs\*.csv backup\  (Windows)
cp outputs/*.csv backup/    (Mac/Linux)
```

### Delete All Reports (Reset)
```bash
rmdir outputs /s /q         (Windows)
rm -rf outputs/             (Mac/Linux)
```

### Archive Entire Project
```bash
tar -czf salon_ai_backup.tar.gz .  (Mac/Linux)
powershell Compress-Archive .  salon_ai_backup.zip  (Windows)
```

---

## 💡 TIPS & TRICKS

### Run Dashboard in Background (Windows)
```batch
start pythonw dashboard_gradio.py
```

### Run Dashboard in Background (Mac/Linux)
```bash
nohup python3 dashboard_gradio.py > dashboard.log 2>&1 &
```

### Open CSV in Excel Directly
```batch
excel outputs\Inactive_Customers_45Days.csv
```

### Create Quick Report Summary
```bash
python -c "
import os
files = os.listdir('outputs')
print('Generated Files:')
for f in sorted(files):
    size = os.path.getsize(f'outputs/{f}') / 1024
    print(f'  ✓ {f} ({size:.1f} KB)')
"
```

---

## 📝 IMPORTANT NOTES

1. **Always run from project directory**
   - `cd d:\Saloon AI Project` (Windows)
   - `cd /path/to/Saloon\ AI\ Project` (Mac/Linux)

2. **Python must be in PATH**
   - Test with: `python --version`

3. **Saloon_Sales_Data_3M.csv must exist**
   - Place in project root directory

4. **Port 7860 must be available**
   - If busy, use: `python dashboard_gradio.py --server_port 8001`

5. **First run takes longer**
   - Dependencies install, analyses run
   - Subsequent runs are faster

---

## 🆘 QUICK SOS COMMANDS

**Nothing works?**
```bash
pip install -r requirements.txt --upgrade
rm -rf outputs/
python run_all_analyses.py
python dashboard_gradio.py
```

**Dashboard won't open?**
```bash
python dashboard_gradio.py --server_port 8000
# Then open: http://localhost:8000/
```

**How big is a CSV?**
```bash
python -c "import pandas as pd; df = pd.read_csv('outputs/Inactive_Customers_45Days.csv'); print(len(df))"
```

**Where am I?**
```bash
cd  (Windows)
pwd (Mac/Linux)
```

---

## ✅ COMMAND CHECKLIST

- [ ] `pip install -r requirements.txt` - Install packages
- [ ] `python run_all_analyses.py` - Generate reports
- [ ] `python dashboard_gradio.py` - Launch dashboard
- [ ] Open http://localhost:7860/ in browser
- [ ] Explore all 7 tabs
- [ ] Download CSVs from outputs/
- [ ] Share insights with team

---

## 🎓 REFERENCE

**File Locations:**
- Startup: `START.bat` or `START.sh`
- Dashboard: `dashboard_gradio.py`
- Data: `Saloon_Sales_Data_3M.csv`
- Outputs: `outputs/` folder
- Docs: `README.md`, `QUICK_START.md`, `VISUAL_GUIDE.md`

**Key URLs:**
- Dashboard: http://localhost:7860/
- Alternative port: http://localhost:8000/ (if 7860 busy)

**Port forwarding for remote access:**
```bash
python dashboard_gradio.py --share
```
Creates a public Gradio link (expires in 72 hours)

---

**That's all the commands you'll ever need! 🚀**

Keep this file handy for quick reference.
