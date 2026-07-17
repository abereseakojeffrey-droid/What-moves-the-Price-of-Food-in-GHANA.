
import streamlit as st
import duckdb
import pandas as pd
import matplotlib.pyplot as plt

# Page config
st.set_page_config(
    page_title="Food Security Dashboard",
    page_icon="🌾",
    layout="wide"
)

# Load data — read only so it doesn't conflict with Colab
con = duckdb.connect('/content/project.duckdb', read_only=True)
mart = con.sql("SELECT * FROM mart").df()
mart['month'] = pd.to_datetime(mart['month'])
mart['month_of_year'] = mart['month'].dt.month
mart['year'] = mart['month'].dt.year

# ---- SIDEBAR ----
st.sidebar.title("🌾 Filters")

regions = sorted(mart['region'].unique().tolist())
selected_region = st.sidebar.selectbox("Select Region", regions)

commodities = sorted(mart['commodity'].unique().tolist())
selected_commodity = st.sidebar.selectbox("Select Commodity", commodities)

years = sorted(mart['year'].unique().tolist())
year_range = st.sidebar.slider(
    "Select Year Range",
    min_value=int(min(years)),
    max_value=int(max(years)),
    value=(int(min(years)), int(max(years)))
)

# Filter data
filtered = mart[
    (mart['region'] == selected_region) &
    (mart['commodity'] == selected_commodity) &
    (mart['year'] >= year_range[0]) &
    (mart['year'] <= year_range[1])
].copy().sort_values('month')

# ---- MAIN PAGE ----
st.title("🌾 Food Security Dashboard — Ghana")
st.markdown(f"Showing **{selected_commodity}** prices in **{selected_region}** from **{year_range[0]}** to **{year_range[1]}**")

# ---- KPI METRICS ----
col1, col2, col3 = st.columns(3)
col1.metric("Average Real Price (GHS)", f"{filtered['real_price'].mean():.2f}")
col2.metric("Highest Real Price (GHS)", f"{filtered['real_price'].max():.2f}")
col3.metric("Lowest Real Price (GHS)", f"{filtered['real_price'].min():.2f}")

st.markdown("---")

# ---- CHART 1 — Nominal vs Real ----
st.subheader("📈 Nominal vs Real Price Over Time")
fig1, ax1 = plt.subplots(figsize=(12, 4))
ax1.plot(filtered['month'], filtered['avg_price'], label='Nominal Price', color='red')
ax1.plot(filtered['month'], filtered['real_price'], label='Real Price', color='blue')
ax1.set_ylabel('Price (GHS)')
ax1.legend()
ax1.grid(True, alpha=0.3)
st.pyplot(fig1)

st.markdown("---")

# ---- CHART 2 — Seasonality ----
st.subheader("📅 Seasonality — Average Price by Month of Year")
seasonality = filtered.groupby('month_of_year')['real_price'].mean().reset_index()
fig2, ax2 = plt.subplots(figsize=(12, 4))
ax2.plot(seasonality['month_of_year'], seasonality['real_price'], marker='o', color='green')
ax2.set_xticks(range(1, 13))
ax2.set_xticklabels(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
ax2.set_ylabel('Average Real Price (GHS)')
ax2.grid(True, alpha=0.3)
st.pyplot(fig2)

st.markdown("---")

# ---- CHART 3 — Rainfall vs Price ----
st.subheader("🌧️ Rainfall vs Real Price")
fig3, ax3 = plt.subplots(figsize=(12, 4))
ax3_twin = ax3.twinx()
ax3.plot(filtered['month'], filtered['real_price'], color='blue', label='Real Price')
ax3_twin.bar(filtered['month'], filtered['total_rainfall'], color='lightblue', alpha=0.5, label='Rainfall')
ax3.set_ylabel('Real Price (GHS)', color='blue')
ax3_twin.set_ylabel('Rainfall (mm)', color='lightblue')
ax3.grid(True, alpha=0.3)
st.pyplot(fig3)

st.markdown("---")

# ---- RECOMMENDATION ----
st.subheader("💡 Key Recommendation")
st.info("""
Our analysis shows that the majority of food price rises in Ghana are driven by
**currency weakness and inflation**, not crop failure or weather. Prices peak every
**June** (lean season) and drop in **August** (harvest). Rainfall does not strongly
predict price movements, suggesting farmers need **irrigation support** to produce
independently of rainfall patterns. We recommend NGOs purchase and stockpile food
in August when prices are lowest, distribute in May-June when prices peak, and
advocate for small-scale irrigation investment and currency stabilisation policies.
""")
