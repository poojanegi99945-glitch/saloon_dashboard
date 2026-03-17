# 🏨 SALON AI DASHBOARD - QUICK START GUIDE

## ⚡ 30-SECOND STARTUP

### Windows:
1. **Double-click** `START.bat`
2. **Wait** for setup (takes ~30 seconds)
3. **Browser opens** automatically
4. **Enjoy!** 🎉

### Mac/Linux:
```bash
chmod +x START.sh
./START.sh
```

**Browser opens:** http://localhost:7860/

---

## 📊 DASHBOARD TOUR - 7 TABS

### 🔴 Tab 1: Overview Metrics
**What you see:**
- Total Revenue (KWD)
- Customer Count
- Appointment Count
- Inactive Customers
- Average Booking Value

**Use case:** Get instant business snapshot

---

### 🔵 Tab 2: Customer Segmentation
**What you see:**
- Pie chart of 4 customer segments
- Detailed metrics table

**Segments:**
- High-value (45 customers)
- Beauty maintenance (32 customers) 
- Luxury (28 customers)
- Occasional (19 customers)

**Use case:** Understand customer types and tailor marketing

---

### 🟣 Tab 3: Inactive Customers
**What you see:**
- All customers inactive 45+ days
- Contact info (name, phone)
- Last booking date
- **Service recommendations** based on history
- Days since last visit

**Features:**
- Filter by days (adjust slider)
- Export to CSV button
- Sortable columns

**Use case:** Re-engage dormant customers with smart recommendations

**Example:** 94 customers inactive ← Huge opportunity!

---

### 🟠 Tab 4: Upsell Recommendations
**What you see:**
- Select customer from dropdown
- View their current services
- See recommended complementary services
- Priority level

**Smart Pairing Logic:**
- Eyebrow Thread → Recommend Upper Lip Thread
- Manicure → Recommend Pedicure
- Facial → Recommend Eye Treatment

**Use case:** Increase average booking value per customer

---

### 🟡 Tab 5: Time-Based Recommendations
**What you see:**
- Bar chart: Appointments by time slot
- Bar chart: Appointments by day of week
- Smart recommendations

**Insights:**
- Most appointments: Evening (6 PM+)
- Recommend facials for evening
- Recommend packages for weekends

**Use case:** Optimize service offers by time

---

### 🟢 Tab 6: Area-Based Analysis
**What you see:**
- Revenue by area (bar chart)
- Area details table
- Top services per location
- Customer count per area

**Example:**
- JABER AL ALI → Top service: Hair Color
- SABAHIYA → Top service: Pedicure
- ASHBELIAH → Top service: Manicure

**Use case:** Location-based marketing & inventory planning

---

### 🔷 Tab 7: Business Analytics
**What you see:**
- Revenue trend (line chart) - see growth over time
- Service popularity (bar chart) - which services sell most
- Staff performance (bar chart) - top earning staff
- Payment methods (pie chart) - KNET vs others

**Insights:**
- Revenue peaks on certain dates
- Some services more popular than others
- Top staff to recognize/incentivize
- Payment trends

**Use case:** Strategic business planning

---

## 🎯 ACTIONABLE INSIGHTS (WHAT TO DO)

### From Inactive Customers Tab:
→ **Action:** Call/SMS 94 inactive customers with personalized service suggestions
→ **Expected Result:** Re-engage 20-30% of dormant customers

### From Upsell Tab:
→ **Action:** Train staff to recommend services using the pairing suggestions
→ **Expected Result:** Increase average booking from KWD 15.60 → KWD 18+

### From Time-Based Tab:
→ **Action:** Promote evening facials and weekend packages more
→ **Expected Result:** Better utilization of staff during peak hours

### From Area-Based Tab:
→ **Action:** Stock inventory & staff for popular services in each area
→ **Expected Result:** Reduce wait times, improve satisfaction

### From Business Analytics Tab:
→ **Action:** Recognize top staff and replicate their sales techniques
→ **Expected Result:** Overall revenue growth

---

## 📥 CSV FILES EXPLANATION

In the `outputs/` folder:

### 1️⃣ Inactive_Customers_45Days.csv
**Use for:** Direct mail campaign, SMS outreach
**Columns:** Name, Phone, Last Visit, Days Inactive, Recommendation

### 2️⃣ Customer_Segmentation.csv
**Use for:** Targeted promotions
**Columns:** Name, Segment, Total Spent, Booking Frequency

### 3️⃣ Upsell_Recommendations.csv
**Use for:** Staff training, point-of-sale suggestions
**Columns:** Customer, Current Service, Recommended Service

### 4️⃣ Time_Based_Recommendations.csv
**Use for:** Dynamic service offering
**Columns:** Time Slot, Popular Service, Recommendation

### 5️⃣ Area_Based_Recommendations.csv
**Use for:** Inventory & marketing planning
**Columns:** Area, Top Service, Customer Count, Revenue

---

## ❓ FAQ

**Q: Can I update the data?**
A: Yes! Replace Saloon_Sales_Data_3M.csv with new data, then re-run START.bat

**Q: Can I change the 45-day threshold?**
A: Yes! Edit `analysis_1_inactive_customers.py`, line 18

**Q: Can I add more recommendations?**
A: Yes! Edit `analysis_3_upsell_recommendations.py`, update the upsell_map

**Q: Dashboard not opening?**
A: Try opening http://localhost:7860/ in your browser manually

**Q: Can I share this with my team?**
A: Yes! All files are included. Just share the entire folder.

---

## 🎓 INTERPRETATION TIPS

### Reading the Charts:
- **Higher bars** = More popular service/area/person
- **Bigger slices** = More customers in this segment
- **Line going up** = Business growing (good!)

### Using the Data:
- **Red flags:** Many inactive customers = need reactivation
- **Opportunities:** Upsell to high-value customers = increase revenue
- **Insights:** Evening busy = add evening staff
- **Trends:** Service X growing = invest in it

---

## 🚀 POWER TIPS

1. **Export & Share:** Click export buttons to share CSV with team
2. **Screenshot:** Take screenshots of insights for presentations
3. **Weekly Check:** Run dashboard every week to track changes
4. **Actionable:** Don't just look - act on the insights!
5. **Train Staff:** Show upsell recommendations to your stylists

---

## 📞 SUPPORT

**Problem:** Dashboard error
**Solution:** Delete `outputs` folder, re-run START.bat

**Problem:** Missing data
**Solution:** Ensure CSV file is in project root

**Problem:** Slow performance
**Solution:** Close other apps, clear browser cache

---

## ✨ YOU ARE READY!

Everything is set up and tested. Simply:

1. **Click START.bat** (Windows) or **run START.sh** (Mac/Linux)
2. **Explore all 7 tabs**
3. **Download the CSV files**
4. **Take action based on insights**
5. **Watch your salon business grow! 📈**

---

**Happy analyzing! 🎉**

*Salon AI Dashboard v1.0*
*March 17, 2026*
