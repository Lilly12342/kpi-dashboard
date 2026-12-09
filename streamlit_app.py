import pandas as pd
import streamlit as st

st.set_page_config(page_title="Store KPI Dashboard", layout="wide")
st.title("Store KPI Dashboard")


# Load the dummy sales data once and keep it in cache
@st.cache_data
def load_data():
    df = pd.read_csv("sales_data.csv", parse_dates=["date"])
    return df


df = load_data()

# Filter: one selectbox for the region that updates the whole page
regions = ["All"] + sorted(df["region"].unique())
selected_region = st.selectbox("Region", regions)

if selected_region != "All":
    df = df[df["region"] == selected_region]

# "Yesterday" = the most recent day in the data
yesterday = df["date"].max()
df_yesterday = df[df["date"] == yesterday]

total_revenue = df_yesterday["revenue"].sum()
number_of_orders = df_yesterday["order_id"].nunique()
if number_of_orders > 0:
    average_order_value = total_revenue / number_of_orders
else:
    average_order_value = 0

# KPI cards
st.subheader(f"Yesterday's business ({yesterday:%d.%m.%Y})")
col1, col2, col3 = st.columns(3)
col1.metric("Total revenue", f"€ {total_revenue:,.2f}")
col2.metric("Number of orders", number_of_orders)
col3.metric("Average order value", f"€ {average_order_value:,.2f}")

# Line chart: daily revenue over the last 30 days
st.subheader("Daily revenue (last 30 days)")
start_date = yesterday - pd.Timedelta(days=29)
df_last_30 = df[df["date"] >= start_date]
daily_revenue = df_last_30.groupby("date")["revenue"].sum()
st.line_chart(daily_revenue)

# Bar chart: revenue by product category
st.subheader("Revenue by product category (last 30 days)")
category_revenue = df_last_30.groupby("category")["revenue"].sum().sort_values(ascending=False)
st.bar_chart(category_revenue)
