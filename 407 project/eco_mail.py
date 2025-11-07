import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

# ----------------------------
# App Configuration
# ----------------------------
st.set_page_config(page_title="Eco Mail Tracker", page_icon="🌿", layout="centered")

# ----------------------------
# Title & Intro
# ----------------------------
st.title("🌿 Eco Mail Tracker")
st.write("""
Welcome to **Eco Mail Tracker** — an interactive tool to estimate and visualize 
the carbon footprint of your email habits and learn ways to reduce your environmental impact.
""")

# ----------------------------
# Sidebar Inputs
# ----------------------------
st.sidebar.header("📬 Your Email Habits")
sent = st.sidebar.number_input("Emails sent per day", min_value=0, value=20)
received = st.sidebar.number_input("Emails received per day", min_value=0, value=80)
avg_attachment_mb = st.sidebar.number_input("Average attachment size (MB)", min_value=0.0, value=0.0, step=0.1)
attachments_per_email = st.sidebar.number_input("Average attachments per email", min_value=0.0, value=0.0, step=0.1)
storage_years = st.sidebar.slider("Years emails are stored", 1, 10, 3)

# ----------------------------
# Constants (approx. values)
# ----------------------------
CO2_PER_EMAIL = 4.0           # grams CO₂ per email
CO2_STORAGE_PER_YEAR = 10.0   # grams CO₂ per stored email per year
CO2_PER_MB_TRANSFER = 0.2     # grams CO₂ per MB
CAR_CO2_PER_KM = 120.0        # grams CO₂/km driven

# ----------------------------
# Calculations
# ----------------------------
daily_base = (sent + received) * CO2_PER_EMAIL
daily_attachment_mb = (sent + received) * attachments_per_email * avg_attachment_mb
daily_attachment_co2 = daily_attachment_mb * CO2_PER_MB_TRANSFER
daily_total = daily_base + daily_attachment_co2
yearly_total = daily_total * 365
storage_total = (sent + received) * CO2_STORAGE_PER_YEAR * storage_years
total_grams = yearly_total + storage_total
total_kg = total_grams / 1000.0
drive_equiv_km = total_grams / CAR_CO2_PER_KM

# ----------------------------
# Dashboard Results
# ----------------------------
st.header("📊 Carbon Footprint Results")
col1, col2, col3 = st.columns(3)
col1.metric("Daily CO₂", f"{daily_total:.1f} g")
col2.metric("Yearly CO₂", f"{yearly_total/1000:.2f} kg")
col3.metric("Total (with storage)", f"{total_kg:.2f} kg")

st.write(f"🚗 Equivalent to driving **{drive_equiv_km:.1f} km** in a car per year.")

# ----------------------------
# Pie Chart Breakdown
# ----------------------------
st.subheader("🧩 Footprint Breakdown")
data = pd.DataFrame({
    "Source": ["Email Activity", "Attachment Transfer", "Storage (multi-year)"],
    "CO₂ (grams)": [yearly_total - (daily_attachment_co2*365), daily_attachment_co2*365, storage_total]
})

fig, ax = plt.subplots()
ax.pie(data["CO₂ (grams)"], labels=data["Source"], autopct="%1.1f%%", startangle=90)
ax.axis("equal")
st.pyplot(fig)

# ----------------------------
# Monthly Trend Chart
# ----------------------------
st.subheader("📈 Monthly CO₂ Emission Trend")
months = list(range(1, 13))
monthly_emission = [daily_total * 30 for _ in months]
trend_df = pd.DataFrame({"Month": months, "CO₂ (grams)": monthly_emission}).set_index("Month")
st.line_chart(trend_df)

# ----------------------------
# Summary Table
# ----------------------------
st.subheader("📋 Emission Summary")
table_df = pd.DataFrame({
    "Metric": ["Daily CO₂ (g)", "Monthly CO₂ (g)", "Yearly CO₂ (kg)", "Storage CO₂ (g, total)"],
    "Value": [f"{daily_total:.1f}", f"{daily_total*30:.1f}", f"{yearly_total/1000:.2f}", f"{storage_total:.1f}"]
})
st.table(table_df)

# ----------------------------
# Optimization Tips
# ----------------------------
st.subheader("💡 Eco-Friendly Tips")
tips = [
    "🗑️ Delete old emails and attachments regularly.",
    "📭 Unsubscribe from unused newsletters.",
    "📎 Use cloud links instead of attachments.",
    "🎯 Send fewer, more focused emails.",
]