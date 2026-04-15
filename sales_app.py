# Import required libraries
import streamlit as st
import pandas as pd

# Title and Description

st.title("📊 Sales Summary Dashboard")
st.subheader("An interactive app to view and filter sales data by category")

# Create Hardcoded Dataset

data = {
    "Product": ["Laptop", "Shirt", "Phone", "Shoes", "Watch", "Tablet"],
    "Category": ["Electronics", "Clothing", "Electronics", "Footwear", "Accessories", "Electronics"],
    "Sales": [50000, 2000, 30000, 4000, 7000, 15000]
}

# Convert dictionary into DataFrame
df = pd.DataFrame(data)

# Sidebar Filter (Task 2)
st.sidebar.header("Filter Options")

# Get unique categories
categories = df["Category"].unique()

# Create selectbox in sidebar
selected_category = st.sidebar.selectbox("Select Category", categories)

# Filter Data
filtered_df = df[df["Category"] == selected_category]

# Display Filtered Data

st.write(f"### Showing data for category: {selected_category}")
st.dataframe(filtered_df)

# Line Chart (Task 2)

st.write("### Sales Trend")
st.line_chart(filtered_df["Sales"])