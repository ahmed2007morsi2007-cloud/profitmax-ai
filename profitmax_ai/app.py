import streamlit as st
from logic import calculate_financials
from ai import generate_advice
from datetime import date

st.set_page_config(page_title="ProfitMax AI", page_icon="📈", layout="centered")

# =========================
# 🧠 Top Banner
# =========================
st.markdown("""
## 📈 ProfitMax AI  
**ProfitMax AI helps business owners make smarter pricing and selling decisions using AI-powered analysis.**
""")

# =========================
# 🧩 Business Type
# =========================
business_type = st.selectbox(
    "Select Business Type",
    ["Food Trading", "Retail", "Wholesale", "Services"]
)
st.info(f"📌 Business Type Selected: {business_type}")

# =========================
# 📥 Inputs
# =========================
st.header("📦 Product Information")

data = {
    "product": st.text_input("Product Name", "Eggs"),
    "quantity": st.number_input("Quantity Purchased", min_value=1, value=500),
    "buy_price": st.number_input("Buy Price per Unit", min_value=0.0, value=120.0),
    "extra_costs": st.number_input("Extra Costs", min_value=0.0, value=1500.0),
    "waste_percent": st.number_input("Expected Waste (%)", min_value=0.0, value=2.0),
    "market_price": st.number_input("Current Market Price", min_value=0.0, value=130.0),
    "date": st.date_input("Date", value=date.today())
}

# =========================
# ⚙️ Calculate
# =========================
results = calculate_financials(data)

st.divider()
st.header("📊 Financial Summary")

st.write(f"💰 Total Costs: **{results['total_costs']}**")
st.write(f"📦 Sellable Units: **{results['sellable_units']}**")
st.write(f"📉 Real Cost per Unit: **{results['cost_per_unit']}**")

# =========================
# 🔥 Scenarios Tabs
# =========================
st.divider()
st.header("🔥 Pricing Scenarios")

tab1, tab2, tab3 = st.tabs(["🟢 Conservative", "🟡 Balanced", "🔴 Aggressive"])

with tab1:
    st.write(f"💰 Price: {results['prices']['safe']}")
    st.write(f"📈 Expected Profit: {results['profits']['safe']}")
    st.write("⚠️ Risk Level: Low")

with tab2:
    st.write(f"💰 Price: {results['prices']['bold']}")
    st.write(f"📈 Expected Profit: {results['profits']['bold']}")
    st.write("⚠️ Risk Level: Medium")

with tab3:
    st.write(f"💰 Price: {results['prices']['fast']}")
    st.write(f"📈 Expected Profit: {results['profits']['fast']}")
    st.write("⚠️ Risk Level: High (depends on demand)")

# =========================
# 🧠 AI Decision Layer
# =========================
st.divider()
st.markdown("## 🧠 AI Business Decision")

advice = generate_advice(data, results)
for tip in advice:
    st.write(tip)

# =========================
# ⚠️ Disclaimer
# =========================
st.divider()
st.caption("⚠️ This is an MVP version built to test real market behavior.")
