
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Zippto Night Owl",
    layout="wide"
)

st.title("🌙 ZIPTTO | NIGHT OWL")
st.caption("Late-night business performance dashboard")

df = pd.read_csv("data/dashboard/dashboard_orders.csv")

df["order_date"] = pd.to_datetime(df["order_date"])

city = st.sidebar.multiselect(
    "Select City",
    df["city_clean"].dropna().unique(),
    default=list(df["city_clean"].dropna().unique())
)

period = st.sidebar.multiselect(
    "Select Period",
    ["Night", "Day"],
    default=["Night", "Day"]
)

df = df[
    df["city_clean"].isin(city)
    & df["night_day"].isin(period)
]

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Orders", f"{df.order_id.nunique():,}")
c2.metric("Total GMV", f"₹{df.gmv.sum():,.0f}")
c3.metric("Night Orders", f"{df[df.night_day == 'Night'].order_id.nunique():,}")
c4.metric("Average Order Value", f"₹{df.gmv.sum()/max(df.order_id.nunique(),1):,.2f}")

st.subheader("GMV by City")
city_data = df.groupby("city_clean")["gmv"].sum()
st.bar_chart(city_data)

st.subheader("Night vs Day Orders")
period_data = df.groupby("night_day")["order_id"].nunique()
st.bar_chart(period_data)

st.subheader("Daily GMV Trend")
daily = df.groupby("order_date")["gmv"].sum()
st.line_chart(daily)

st.subheader("Order Data")
st.dataframe(df.head(100), use_container_width=True)
