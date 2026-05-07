import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px

# -------------------- PAGE CONFIG --------------------
st.set_page_config(layout="wide")
st.title("🏠 Real Estate Dashboard")

# -------------------- LOAD DATA --------------------
url = "https://drive.google.com/uc?id=1V4WvlKKwf4coKJeYJLlyLYVpaZbvudtX"

df = pd.read_csv(url)  # replace with your dataset

# -------------------- SIDEBAR FILTERS --------------------
st.sidebar.header("🔍 Filters")

city = st.sidebar.multiselect(
    "Select City",
    options=df['City'].unique(),
    default=df['City'].unique()
)

bhk = st.sidebar.multiselect(
    "Select BHK",
    options=sorted(df['BHK'].unique()),
    default=sorted(df['BHK'].unique())
)

ptype = st.sidebar.multiselect(
    "Property Type",
    options=df['Property_Type'].unique(),
    default=df['Property_Type'].unique()
)

price_range = st.sidebar.slider(
    "Price Range (Lakhs)",
    int(df['Price_in_Lakhs'].min()),
    int(df['Price_in_Lakhs'].max()),
    (int(df['Price_in_Lakhs'].min()), int(df['Price_in_Lakhs'].max()))
)

# -------------------- APPLY FILTER --------------------
filtered_df = df[
    (df['City'].isin(city)) &
    (df['BHK'].isin(bhk)) &
    (df['Property_Type'].isin(ptype)) &
    (df['Price_in_Lakhs'].between(price_range[0], price_range[1]))
]

# -------------------- KPI SECTION --------------------
col1, col2, col3 = st.columns(3)

col1.metric("💰 Avg Price", f"{filtered_df['Price_in_Lakhs'].mean():.2f} Lakhs")
col2.metric("📏 Avg Price/SqFt", f"{filtered_df['Price_per_SqFt'].mean():.2f}")
col3.metric("🏘 Total Properties", filtered_df.shape[0])

# -------------------- GRAPH LAYOUT --------------------
row1_col1, row1_col2 = st.columns(2)
row2_col1, row2_col2 = st.columns(2)

# -------- 1. Price Distribution --------
with row1_col1:
    fig1 = px.histogram(
    filtered_df,
    x=np.log1p(filtered_df["Price_in_Lakhs"]),
    nbins=40,
    title="Log Price Distribution",
    color_discrete_sequence=["#636EFA"]
)

fig1.update_layout(
    xaxis_title="Log(Price)",
    yaxis_title="Count",
    height=300,
    margin=dict(l=10, r=10, t=40, b=10)
)

st.plotly_chart(fig1, use_container_width=True)

# -------- 2. Size vs Price --------
with row1_col2:
    fig2 = px.scatter(
    filtered_df,
    x="Size_in_SqFt",
    y="Price_in_Lakhs",
    color="Property_Type",
    opacity=0.5,   # 🔥 KEY FIX
    title="Size vs Price",
    hover_data=["City", "BHK"]
)

fig2.update_traces(marker=dict(size=6))

fig2.update_layout(
    height=300,
    margin=dict(l=10, r=10, t=40, b=10)
)

st.plotly_chart(fig2, use_container_width=True)

# -------- 3. Property Type vs Price --------
with row2_col1:
    fig3 = px.box(
        filtered_df,
        x="Property_Type",
        y="Price_in_Lakhs",
        color="Property_Type",
        title="Property Type vs Price"
    )
    fig3.update_layout(height=300, margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig3, use_container_width=True)

# -------- 4. City vs Price per SqFt --------
with row2_col2:
    city_avg = filtered_df.groupby("City", as_index=False)["Price_per_SqFt"].mean()

    fig4 = px.bar(
        city_avg,
        x="City",
        y="Price_per_SqFt",
        color="City",
        title="City vs Price per SqFt"
    )
    fig4.update_layout(height=300, margin=dict(l=10, r=10, t=40, b=10))
    st.plotly_chart(fig4, use_container_width=True)

# -------- 5. Furnishing Impact (Compact) --------
fig5 = px.box(
    filtered_df,
    x="Furnished_Status",
    y="Price_in_Lakhs",
    color="Furnished_Status",
    title="Furnishing Impact on Price"
)
fig5.update_layout(height=250, margin=dict(l=10, r=10, t=40, b=10))
st.plotly_chart(fig5, use_container_width=True)