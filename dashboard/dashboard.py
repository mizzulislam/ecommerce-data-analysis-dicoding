import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import datetime

# Page configuration
st.set_page_config(
    page_title="E-Commerce Public Data Analysis Dashboard",
    page_icon="🛍️",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("dashboard/main_data.csv")
    df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'])
    return df

df = load_data()

# Sidebar
st.sidebar.image("https://raw.githubusercontent.com/dicodingacademy/assets/main/logo.png", width=220)
st.sidebar.title("Filter Analisis")

# Date Filter
min_date = df['order_purchase_timestamp'].min().date()
max_date = df['order_purchase_timestamp'].max().date()

start_date, end_date = st.sidebar.date_input(
    label="Rentang Waktu Transaksi",
    min_value=min_date,
    max_value=max_date,
    value=[min_date, max_date]
)

# City Filter
all_cities = ["Semua Kota"] + sorted(df['customer_city'].unique().tolist())
selected_city = st.sidebar.selectbox("Pilih Kota Pelanggan:", all_cities)

# Apply Filter
filtered_df = df[(df['order_purchase_timestamp'].dt.date >= start_date) & 
                 (df['order_purchase_timestamp'].dt.date <= end_date)]

if selected_city != "Semua Kota":
    filtered_df = filtered_df[filtered_df['customer_city'] == selected_city]

# Title & Overview
st.title("📊 E-Commerce Performance & Customer Insights Dashboard")
st.markdown("Dashboard interaktif untuk memonitor performa penjualan produk, sebaran geografis pelanggan, dan segmentasi perilaku pelanggan (RFM Analysis).")

# Key Metrics
col1, col2, col3, col4 = st.columns(4)
with col1:
    total_orders = filtered_df['order_id'].nunique()
    st.metric("Total Pesanan", f"{total_orders:,}")

with col2:
    total_revenue = filtered_df['total_price'].sum()
    st.metric("Total Pendapatan", f"${total_revenue:,.2f}")

with col3:
    avg_review = filtered_df['review_score'].mean()
    st.metric("Rata-rata Review Score", f"{avg_review:.2f} ⭐" if not pd.isna(avg_review) else "N/A")

with col4:
    total_customers = filtered_df['customer_unique_id'].nunique()
    st.metric("Total Pelanggan Unik", f"{total_customers:,}")

st.markdown("---")

# Tab Layout
tab1, tab2, tab3 = st.tabs(["📈 Kategori Produk & Trend", "🗺️ Sebaran Geografis", "👥 RFM Customer Analysis"])

with tab1:
    st.subheader("1. Kategori Produk dengan Penjualan dan Pendapatan Tertinggi")
    col_a, col_b = st.columns(2)
    
    with col_a:
        top_cats_vol = filtered_df['product_category_name_english'].value_counts().head(5).reset_index()
        top_cats_vol.columns = ['Category', 'Total Orders']
        
        fig, ax = plt.subplots(figsize=(8, 4.5))
        sns.barplot(data=top_cats_vol, x='Total Orders', y='Category', palette='Blues_r', ax=ax)
        ax.set_title("Top 5 Kategori Berdasarkan Volume Pesanan", fontsize=12, fontweight='bold', pad=12)
        ax.set_xlabel("Jumlah Pesanan", fontsize=10)
        ax.set_ylabel("")
        st.pyplot(fig)
        
    with col_b:
        top_cats_rev = filtered_df.groupby('product_category_name_english')['total_price'].sum().sort_values(ascending=False).head(5).reset_index()
        top_cats_rev.columns = ['Category', 'Revenue']
        
        fig, ax = plt.subplots(figsize=(8, 4.5))
        sns.barplot(data=top_cats_rev, x='Revenue', y='Category', palette='Greens_r', ax=ax)
        ax.set_title("Top 5 Kategori Berdasarkan Total Pendapatan ($)", fontsize=12, fontweight='bold', pad=12)
        ax.set_xlabel("Total Pendapatan ($)", fontsize=10)
        ax.set_ylabel("")
        st.pyplot(fig)
        
    st.subheader("Tren Penjualan Bulanan")
    monthly_sales = filtered_df.set_index('order_purchase_timestamp').resample('ME')['order_id'].nunique().reset_index()
    monthly_sales.columns = ['Month', 'Order Count']
    monthly_sales['Month'] = monthly_sales['Month'].dt.strftime('%B %Y')
    
    fig, ax = plt.subplots(figsize=(12, 4))
    sns.lineplot(data=monthly_sales, x='Month', y='Order Count', marker='o', color='#1f77b4', linewidth=2.5, ax=ax)
    plt.xticks(rotation=45)
    ax.set_title("Tren Pertumbuhan Pesanan Bulanan", fontsize=12, fontweight='bold', pad=10)
    ax.set_xlabel("Bulan")
    ax.set_ylabel("Jumlah Pesanan")
    ax.grid(True, linestyle='--', alpha=0.5)
    st.pyplot(fig)

with tab2:
    st.subheader("2. Distribusi & Sebaran Pelanggan Berdasarkan Wilayah")
    col_geo1, col_geo2 = st.columns([1, 1])
    
    with col_geo1:
        city_counts = filtered_df['customer_city'].value_counts().reset_index()
        city_counts.columns = ['Kota', 'Jumlah Pelanggan']
        
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.barplot(data=city_counts, x='Jumlah Pelanggan', y='Kota', palette='rocket_r', ax=ax)
        ax.set_title("Distribusi Jumlah Pesanan per Kota", fontsize=12, fontweight='bold', pad=12)
        ax.set_xlabel("Jumlah Pelanggan")
        ax.set_ylabel("")
        st.pyplot(fig)
        
    with col_geo2:
        st.markdown("**Peta Sebaran Pelanggan**")
        map_data = filtered_df[['lat', 'lng']].dropna()
        if not map_data.empty:
            map_data = map_data.rename(columns={'lng': 'lon'})
            st.map(map_data, zoom=4)
        else:
            st.info("Data koordinat tidak tersedia untuk filter saat ini.")

with tab3:
    st.subheader("3. RFM Analysis (Recency, Frequency, Monetary)")
    st.markdown("Segmentasi pelanggan tanpa Machine Learning untuk mengidentifikasi loyalitas dan nilai pelanggan.")
    
    recent_date = df['order_purchase_timestamp'].max()
    rfm_df = filtered_df.groupby('customer_unique_id').agg({
        'order_purchase_timestamp': lambda x: (recent_date - x.max()).days,
        'order_id': 'nunique',
        'total_price': 'sum'
    }).reset_index()
    rfm_df.columns = ['customer_unique_id', 'Recency (days)', 'Frequency', 'Monetary ($)']
    
    col_r, col_f, col_m = st.columns(3)
    
    with col_r:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.histplot(rfm_df['Recency (days)'], bins=15, color='#457b9d', kde=True, ax=ax)
        ax.set_title("Distribusi Recency (Hari)", fontweight='bold')
        ax.set_xlabel("Hari sejak order terakhir")
        st.pyplot(fig)
        
    with col_f:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.histplot(rfm_df['Frequency'], bins=10, color='#2a9d8f', discrete=True, ax=ax)
        ax.set_title("Distribusi Frequency", fontweight='bold')
        ax.set_xlabel("Total Transaksi per Pelanggan")
        st.pyplot(fig)
        
    with col_m:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.histplot(rfm_df['Monetary ($)'], bins=15, color='#e76f51', kde=True, ax=ax)
        ax.set_title("Distribusi Monetary ($)", fontweight='bold')
        ax.set_xlabel("Total Pengeluaran ($)")
        st.pyplot(fig)

    st.markdown("### Top 5 Best Customers Berdasarkan Nilai Monetary")
    st.dataframe(rfm_df.sort_values(by='Monetary ($)', ascending=False).head(5), use_container_width=True)

st.caption("Copyright © 2026 - Proyek Analisis Data Submission Dicoding")
