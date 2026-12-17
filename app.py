import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# by asim alsolme
st.set_page_config(page_title="TechMart Sales Dashboard", layout="wide")
st.title("TechMart Sales Dashboard - ASIM ALSOLME")

df = pd.read_csv("orders.csv")
df["revenue"] = df["quantity"] * df["unit_price"]

# City filter
city = st.sidebar.selectbox("City", ["All", "Riyadh", "Jeddah", "Dammam"], index=0)
view = df if city == "All" else df[df["city"] == city]

# Sales metrics
c1, c2 = st.columns(2)
c1.metric("Orders", len(view))
c2.metric("Revenue (SAR)", f"{view['revenue'].sum():,.0f}")

# Revenue chart
st.subheader("Revenue by product")
top = view.groupby("product")["revenue"].sum().sort_values()
fig, ax = plt.subplots()
ax.barh(top.index, top.values)
ax.set_xlabel("Revenue (SAR)")
ax.set_ylabel("Product")
ax.set_title("Total Revenue by Product")
st.pyplot(fig)
plt.close(fig)
