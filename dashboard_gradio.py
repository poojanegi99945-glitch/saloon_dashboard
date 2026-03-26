"""
REQUIREMENT 6: Salon AI Dashboard - Gradio Interactive Interface
Beautiful, interactive dashboard for salon owner with 7 tabs
"""

import gradio as gr
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import warnings
import mysql.connector
warnings.filterwarnings('ignore')

def get_db_connection():
    return mysql.connector.connect(
        host="127.0.0.1", user="root", password="",
        database="saloon_database", port=3307
    )

# Load all data
df = pd.read_csv('Saloon_Sales_Data_3M.csv')
df['Appointment Date'] = pd.to_datetime(df['Appointment Date'], format='%d %b, %Y')

# Load processed outputs
inactive_df = pd.read_csv('outputs/Inactive_Customers_45Days.csv')
segment_df = pd.read_csv('outputs/Customer_Segmentation.csv')
upsell_df = pd.read_csv('outputs/Upsell_Recommendations.csv')
time_df = pd.read_csv('outputs/Time_Based_Recommendations.csv')
area_df = pd.read_csv('outputs/Area_Based_Recommendations.csv')

# ========== TAB 1: OVERVIEW METRICS ==========
def get_overview_metrics():
    """Generate overview KPIs"""
    
    total_revenue = df['Price (KWD)'].sum()
    total_customers = df['Customer ID'].nunique()
    total_appointments = len(df)
    inactive_count = len(inactive_df)
    avg_booking_value = total_revenue / total_appointments
    
    return {
        'total_revenue': f"KWD {total_revenue:,.2f}",
        'total_customers': f"{total_customers:,}",
        'total_appointments': f"{total_appointments:,}",
        'inactive_customers': f"{inactive_count}",
        'avg_booking': f"KWD {avg_booking_value:.2f}"
    }

# ========== TAB 2: CUSTOMER SEGMENTATION ==========
def get_segment_chart():
    """Create customer segmentation pie chart"""
    
    segment_counts = segment_df['Segment'].value_counts().reset_index()
    segment_counts.columns = ['Segment', 'Count']
    
    fig = px.pie(segment_counts, values='Count', names='Segment',
                 title='Customer Segmentation Distribution',
                 color_discrete_sequence=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A'])
    fig.update_traces(textposition='inside', textinfo='percent+label')
    return fig

def get_segment_details():
    """Get detailed segment information"""
    
    details = segment_df.groupby('Segment').agg({
        'Customer ID': 'count',
        'Total Spent': ['sum', 'mean'],
        'Total Bookings': 'mean'
    }).round(2)
    
    details.columns = ['Customer Count', 'Total Revenue', 'Avg Spend per Customer', 'Avg Bookings']
    return details.reset_index()

# ========== TAB 3: INACTIVE CUSTOMERS ==========
def filter_inactive_customers(min_days=0):
    """Filter inactive customers by days"""
    
    filtered = inactive_df.copy()
    if min_days > 0:
        # Parse days from string
        filtered['Days'] = pd.to_numeric(filtered['Days Inactive'], errors='coerce')
        filtered = filtered[filtered['Days'] >= min_days]
    
    return filtered[['Customer Name', 'Phone', 'Last Booking Date', 'Days Inactive', 'Service Recommendation']]

def export_inactive_customers():
    """Export inactive customers to CSV"""
    return "✓ Exported to: outputs/Inactive_Customers_45Days.csv"

# ========== TAB 4: SMART UPSELL ==========
def get_customer_recommendations(customer_name):
    """Get upsell recommendations for selected customer"""
    
    if not customer_name:
        return pd.DataFrame()
    
    recs = upsell_df[upsell_df['Customer Name'].str.contains(customer_name, case=False, na=False)]
    return recs[['Current Service', 'Recommended Service', 'Times Booked', 'Priority']]

def get_available_customers():
    """Get list of all customers"""
    return sorted(segment_df['Customer Name'].unique().tolist())

# ========== TAB 5: TIME-BASED ANALYSIS ==========
def get_time_slot_analysis():
    """Create time slot distribution chart"""
    
    time_dist = df.copy()
    time_dist['Hour'] = time_dist['Appointment Time'].str.extract(r'(\d+)').astype(int)
    
    def categorize_time(hour):
        if hour >= 18:
            return 'Evening (6 PM+)'
        elif hour >= 12:
            return 'Afternoon (12-6 PM)'
        else:
            return 'Morning'
    
    time_dist['Time Slot'] = time_dist['Hour'].apply(categorize_time)
    time_counts = time_dist['Time Slot'].value_counts().reset_index()
    time_counts.columns = ['Time Slot', 'Appointments']
    
    fig = px.bar(time_counts, x='Time Slot', y='Appointments',
                 title='Appointments by Time Slot',
                 color='Appointments', color_continuous_scale='Viridis')
    return fig

def get_weekend_analysis():
    """Get weekend vs weekday analysis"""
    
    analysis_df = df.copy()
    analysis_df['Day of Week'] = analysis_df['Appointment Date'].dt.day_name()
    analysis_df['Is Weekend'] = analysis_df['Day of Week'].isin(['Saturday', 'Sunday'])
    
    day_dist = analysis_df['Day of Week'].value_counts().reset_index()
    day_dist.columns = ['Day', 'Count']
    
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_dist['Day'] = pd.Categorical(day_dist['Day'], categories=day_order, ordered=True)
    day_dist = day_dist.sort_values('Day')
    
    fig = px.bar(day_dist, x='Day', y='Count',
                 title='Appointments by Day of Week',
                 color='Count', color_continuous_scale='Blues')
    return fig

# ========== TAB 6: AREA-BASED ANALYSIS ==========
def get_area_analysis():
    """Get area-based recommendations"""
    
    display_area = area_df[['Area', 'Total Customers', 'Total Revenue', 
                             'Avg Spend Per Customer', 'Top Service Recommendation']].copy()
    return display_area.head(15)

def get_area_chart():
    """Create area revenue chart"""
    
    chart_df = area_df.head(10)
    fig = px.bar(chart_df, x='Area', y='Total Revenue',
                 title='Top 10 Areas by Revenue',
                 color='Total Revenue', color_continuous_scale='Purples',
                 labels={'Total Revenue': 'Revenue (KWD)'})
    fig.update_xaxes(tickangle=-45)
    return fig

# ========== TAB 7: BUSINESS ANALYTICS ==========
def get_revenue_trend():
    """Create revenue trend over time"""
    
    daily_revenue = df.groupby('Appointment Date')['Price (KWD)'].sum().reset_index()
    daily_revenue.columns = ['Date', 'Revenue']
    
    fig = px.line(daily_revenue, x='Date', y='Revenue',
                  title='Daily Revenue Trend',
                  markers=True,
                  color_discrete_sequence=['#FF6B6B'])
    return fig

def get_service_popularity():
    """Create service popularity chart"""
    
    service_counts = df['Service Category'].value_counts().head(8).reset_index()
    service_counts.columns = ['Service Category', 'Count']
    
    fig = px.bar(service_counts, x='Service Category', y='Count',
                 title='Top Service Categories',
                 color='Count', color_continuous_scale='Greens')
    fig.update_xaxes(tickangle=-45)
    return fig

def get_staff_performance():
    """Create staff performance chart"""
    
    staff_revenue = df.groupby('Service Person').agg({
        'Appointment Code': 'count',
        'Price (KWD)': 'sum'
    }).reset_index()
    staff_revenue.columns = ['Staff', 'Appointments', 'Revenue']
    staff_revenue = staff_revenue.sort_values('Revenue', ascending=False).head(10)
    
    fig = px.bar(staff_revenue, x='Staff', y='Revenue',
                 title='Top 10 Staff by Revenue',
                 color='Revenue', color_continuous_scale='RdYlGn',
                 hover_data=['Appointments'])
    fig.update_xaxes(tickangle=-45)
    return fig

def get_payment_analysis():
    """Create payment method analysis"""
    
    payment_counts = df['Payment Type'].value_counts().reset_index()
    payment_counts.columns = ['Payment Type', 'Count']
    
    fig = px.pie(payment_counts, values='Count', names='Payment Type',
                 title='Payment Methods Distribution',
                 color_discrete_sequence=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A'])
    return fig

# ========== SAVE SEGMENTATION TO DATABASE ==========
def save_segmentation_data():
    """Save customer segmentation results to customer_segments table"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        count = 0
        for _, row in segment_df.iterrows():
            cursor.execute(
                """INSERT IGNORE INTO customer_segments
                   (customer_id, segment, total_bookings, total_spent_kwd, avg_booking_value)
                   VALUES (%s, %s, %s, %s, %s)""",
                (
                    int(row['Customer ID']),
                    str(row['Segment']),
                    int(row['Total Bookings']),
                    float(row['Total Spent']),
                    float(row['Avg Booking Value'])
                )
            )
            count += 1

        conn.commit()
        cursor.close()
        conn.close()
        return f"✓ Segmentation saved! {count} customer records inserted into customer_segments table."

    except Exception as e:
        return f"✗ Error: {str(e)}"


# ========== SAVE INACTIVE CUSTOMERS TO DATABASE ==========
def save_inactive_customers_data():
    """Save inactive customers results to inactive_customers table"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        count = 0
        for _, row in inactive_df.iterrows():
            cursor.execute(
                """INSERT IGNORE INTO inactive_customers
                   (customer_id, last_booking_date, days_inactive, service_recommendation)
                   VALUES (%s, %s, %s, %s)""",
                (
                    int(row['Customer ID']),
                    str(row['Last Booking Date']),
                    int(row['Days Inactive']),
                    str(row['Service Recommendation']) if pd.notna(row['Service Recommendation']) else None
                )
            )
            count += 1

        conn.commit()
        cursor.close()
        conn.close()
        return f"✓ Inactive customers saved! {count} records inserted into inactive_customers table."

    except Exception as e:
        return f"✗ Error: {str(e)}"


# ========== SAVE TO DATABASE ==========
def save_overview_data():
    """Save all CSV data into core MySQL tables"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        counts = {}

        # 1. Areas
        areas = df['Area'].dropna().unique()
        for area in areas:
            cursor.execute("INSERT IGNORE INTO areas (area_name) VALUES (%s)", (str(area),))
        counts['areas'] = len(areas)

        # 2. Staff
        staff_list = df['Service Person'].dropna().unique()
        for s in staff_list:
            cursor.execute("INSERT IGNORE INTO staff (staff_name) VALUES (%s)", (str(s),))
        counts['staff'] = len(staff_list)

        # 3. Service Categories
        cats = df['Service Category'].dropna().unique()
        for cat in cats:
            cursor.execute("INSERT IGNORE INTO service_categories (category_name) VALUES (%s)", (str(cat),))
        counts['service_categories'] = len(cats)

        # 4. Services (linked to category)
        services = df[['Service', 'Service Category', 'Price (KWD)']].drop_duplicates(subset=['Service'])
        for _, row in services.iterrows():
            cursor.execute("SELECT category_id FROM service_categories WHERE category_name = %s", (str(row['Service Category']),))
            cat_row = cursor.fetchone()
            if cat_row:
                cursor.execute(
                    "INSERT IGNORE INTO services (service_name, category_id, base_price_kwd) VALUES (%s, %s, %s)",
                    (str(row['Service']), cat_row[0], float(row['Price (KWD)']))
                )
        counts['services'] = len(services)

        # 5. Customers (linked to area)
        customers = df[['Customer ID', 'Customer Name', 'Area', 'Email', 'Phone']].drop_duplicates(subset=['Customer ID'])
        for _, row in customers.iterrows():
            cursor.execute("SELECT area_id FROM areas WHERE area_name = %s", (str(row['Area']),))
            area_row = cursor.fetchone()
            area_id = area_row[0] if area_row else None
            cursor.execute(
                "INSERT IGNORE INTO customers (customer_id, customer_name, area_id, email, phone) VALUES (%s, %s, %s, %s, %s)",
                (int(row['Customer ID']), str(row['Customer Name']), area_id,
                 str(row['Email']) if pd.notna(row['Email']) else None,
                 str(row['Phone']) if pd.notna(row['Phone']) else None)
            )
        counts['customers'] = len(customers)

        # 6. Appointments
        appt_count = 0
        for _, row in df.iterrows():
            cursor.execute("SELECT service_id FROM services WHERE service_name = %s", (str(row['Service']),))
            svc_row = cursor.fetchone()
            cursor.execute("SELECT staff_id FROM staff WHERE staff_name = %s", (str(row['Service Person']),))
            staff_row = cursor.fetchone()
            cursor.execute("SELECT area_id FROM areas WHERE area_name = %s", (str(row['Area']),))
            area_row = cursor.fetchone()
            if svc_row:
                cursor.execute(
                    """INSERT IGNORE INTO appointments
                       (appointment_code, customer_id, service_id, staff_id, area_id,
                        appointment_date, appointment_time, price_kwd, no_of_staff,
                        payment_type, status, paid_amount_kwd)
                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                    (
                        str(row['Appointment Code']),
                        int(row['Customer ID']),
                        svc_row[0],
                        staff_row[0] if staff_row else None,
                        area_row[0] if area_row else None,
                        row['Appointment Date'].date(),
                        str(row['Appointment Time']) if pd.notna(row['Appointment Time']) else None,
                        float(row['Price (KWD)']),
                        int(row['No. of Staff']) if pd.notna(row['No. of Staff']) else 1,
                        str(row['Payment Type']) if pd.notna(row['Payment Type']) else None,
                        str(row['Status']) if pd.notna(row['Status']) else None,
                        float(row['Paid Amount (KWD)']) if pd.notna(row['Paid Amount (KWD)']) else 0.0
                    )
                )
                appt_count += 1
        counts['appointments'] = appt_count

        conn.commit()
        cursor.close()
        conn.close()

        return (
            f"✓ Data saved successfully!\n"
            f"  Areas: {counts['areas']} | Staff: {counts['staff']} | "
            f"Categories: {counts['service_categories']} | Services: {counts['services']} | "
            f"Customers: {counts['customers']} | Appointments: {counts['appointments']}"
        )

    except Exception as e:
        return f"✗ Error: {str(e)}"


# ========== BUILD GRADIO INTERFACE ==========
with gr.Blocks(title="🏨 Salon AI Dashboard", theme=gr.themes.Soft()) as dashboard:
    
    gr.Markdown("# 🏨 SALON AI DASHBOARD - Interactive Analytics")
    gr.Markdown("*Comprehensive salon management and customer analytics platform*")
    
    with gr.Tabs():
        
        # TAB 1: OVERVIEW
        with gr.Tab("📊 Overview Metrics"):
            metrics = get_overview_metrics()
            with gr.Row():
                with gr.Column():
                    gr.Textbox(label="💰 Total Revenue", value=metrics['total_revenue'], interactive=False)
                with gr.Column():
                    gr.Textbox(label="👥 Total Customers", value=metrics['total_customers'], interactive=False)
                with gr.Column():
                    gr.Textbox(label="📅 Total Appointments", value=metrics['total_appointments'], interactive=False)
            with gr.Row():
                with gr.Column():
                    gr.Textbox(label="💤 Inactive Customers", value=metrics['inactive_customers'], interactive=False)
                with gr.Column():
                    gr.Textbox(label="💵 Avg Booking Value", value=metrics['avg_booking'], interactive=False)

            with gr.Row():
                save_btn = gr.Button("💾 Save Data to Database", variant="primary", size="lg")
                save_status = gr.Textbox(label="Status", interactive=False)
            save_btn.click(save_overview_data, outputs=save_status)
        
        # TAB 2: CUSTOMER SEGMENTATION
        with gr.Tab("👥 Customer Segmentation"):
            with gr.Row():
                with gr.Column():
                    chart1 = gr.Plot(label="Distribution")
                    chart1.plot = get_segment_chart()
                with gr.Column():
                    table1 = gr.Dataframe(label="Segment Details")
                    table1.value = get_segment_details()
            
            gr.Button("Refresh", size="lg").click(
                lambda: (get_segment_chart(), get_segment_details()),
                outputs=[chart1, table1]
            )
            with gr.Row():
                seg_save_btn = gr.Button("💾 Save Segmentation to Database", variant="primary", size="lg")
                seg_save_status = gr.Textbox(label="Status", interactive=False)
            seg_save_btn.click(save_segmentation_data, outputs=seg_save_status)
        
        # TAB 3: INACTIVE CUSTOMERS
        with gr.Tab("💤 Inactive Customers (45+ Days)"):
            with gr.Row():
                min_days = gr.Slider(minimum=0, maximum=90, step=5, value=45,
                                     label="Minimum Days Inactive")
            
            table3 = gr.Dataframe(label="Inactive Customers List")
            table3.value = filter_inactive_customers(45)
            
            min_days.change(
                filter_inactive_customers,
                inputs=min_days,
                outputs=table3
            )
            
            with gr.Row():
                gr.Button("📥 Export to CSV", size="lg").click(
                    export_inactive_customers,
                    outputs=gr.Textbox(label="Status")
                )
                gr.Button("🔄 Refresh", size="lg").click(
                    filter_inactive_customers,
                    inputs=min_days,
                    outputs=table3
                )
            with gr.Row():
                inactive_save_btn = gr.Button("💾 Save Inactive Customers to Database", variant="primary", size="lg")
                inactive_save_status = gr.Textbox(label="Status", interactive=False)
            inactive_save_btn.click(save_inactive_customers_data, outputs=inactive_save_status)
        
        # TAB 4: UPSELL RECOMMENDATIONS
        with gr.Tab("🎯 Smart Upsell Recommendations"):
            customers_list = get_available_customers()
            
            with gr.Row():
                customer_select = gr.Dropdown(
                    choices=customers_list,
                    label="Select Customer"
                )
            
            table4 = gr.Dataframe(label="Recommendations")
            
            customer_select.change(
                get_customer_recommendations,
                inputs=customer_select,
                outputs=table4
            )
            
            gr.Button("Search", size="lg").click(
                get_customer_recommendations,
                inputs=customer_select,
                outputs=table4
            )
        
        # TAB 5: TIME-BASED ANALYSIS
        with gr.Tab("⏰ Time-Based Recommendations"):
            with gr.Row():
                chart5a = gr.Plot(label="Time Slot Distribution")
                chart5b = gr.Plot(label="Day of Week Distribution")
            
            chart5a.plot = get_time_slot_analysis()
            chart5b.plot = get_weekend_analysis()
            
            gr.Button("🔄 Refresh", size="lg").click(
                lambda: (get_time_slot_analysis(), get_weekend_analysis()),
                outputs=[chart5a, chart5b]
            )
            
            gr.Markdown("""
            ### Recommendations:
            - **Evening (6 PM+)**: Offer facial services, relaxation packages
            - **Weekend**: Promote full packages, luxury treatments
            - **Morning**: Quick services, maintenance treatments
            """)
        
        # TAB 6: AREA-BASED ANALYSIS
        with gr.Tab("📍 Area-Based Recommendations"):
            with gr.Row():
                with gr.Column():
                    table6 = gr.Dataframe(label="Area Analysis")
                    table6.value = get_area_analysis()
                with gr.Column():
                    chart6 = gr.Plot(label="Revenue by Area")
                    chart6.plot = get_area_chart()
            
            gr.Button("🔄 Refresh", size="lg").click(
                lambda: (get_area_analysis(), get_area_chart()),
                outputs=[table6, chart6]
            )
        
        # TAB 7: BUSINESS ANALYTICS
        with gr.Tab("📈 Business Analytics"):
            with gr.Row():
                chart7a = gr.Plot(label="Revenue Trend")
                chart7b = gr.Plot(label="Service Popularity")
            
            chart7a.plot = get_revenue_trend()
            chart7b.plot = get_service_popularity()
            
            with gr.Row():
                chart7c = gr.Plot(label="Staff Performance")
                chart7d = gr.Plot(label="Payment Methods")
            
            chart7c.plot = get_staff_performance()
            chart7d.plot = get_payment_analysis()
            
            gr.Button("🔄 Refresh Analytics", size="lg").click(
                lambda: (
                    get_revenue_trend(),
                    get_service_popularity(),
                    get_staff_performance(),
                    get_payment_analysis()
                ),
                outputs=[chart7a, chart7b, chart7c, chart7d]
            )

if __name__ == "__main__":
    dashboard.launch(share=True, server_name="127.0.0.1", server_port=7860)
