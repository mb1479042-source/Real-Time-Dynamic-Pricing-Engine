import streamlit as st
import pandas as pd
import sqlite3
import pickle
import time

# 1. Configure the page layout to wide mode for better visuals
st.set_page_config(page_title="Dynamic Pricing Engine", layout="wide", initial_sidebar_state="expanded")

st.markdown("<h1 style='text-align: center; color: #1E88E5;'>🚀 Real-Time E-Commerce Dynamic Pricing Engine</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #666;'>Built with XGBoost ML & SQLite Real-Time Pipeline</p>", unsafe_allow_html=True)
st.write("---")

# 2. Load the trained Machine Learning Model
with open('pricing_model.pkl', 'rb') as f:
    model = pickle.load(f)

# Create an empty placeholder to update data live without refreshing the whole page
placeholder = st.empty()

# Initialize a session state list to store price history for the live chart
if 'price_history' not in st.session_state:
    st.session_state['price_history'] = pd.DataFrame(columns=['Time', 'iPhone 15', 'Laptop Dell', 'Airpods Pro'])

while True:
    current_time = time.strftime("%H:%M:%S")
    
    # Fetch latest live data from SQLite
    conn = sqlite3.connect('market.db')
    df = pd.read_sql_query("SELECT * FROM products", conn)
    conn.close()
    
    # Predict optimal dynamic prices using the ML model
    X = df[['base_price', 'competitor_price', 'stock_level', 'demand_score']]
    df['Recommended_Price'] = model.predict(X).astype(int)
    
    # Extract current prices for chart plotting
    ip_price = df.loc[df['product_name']=='iPhone 15', 'Recommended_Price'].values[0]
    lp_price = df.loc[df['product_name']=='Laptop Dell', 'Recommended_Price'].values[0]
    ap_price = df.loc[df['product_name']=='Airpods Pro', 'Recommended_Price'].values[0]
    
    # Append new prices to history (Keep only the last 15 updates to prevent clutter)
    new_row = pd.DataFrame([{'Time': current_time, 'iPhone 15': ip_price, 'Laptop Dell': lp_price, 'Airpods Pro': ap_price}])
    st.session_state['price_history'] = pd.concat([st.session_state['price_history'], new_row], ignore_index=True).tail(15)
    
    # Rendering the visual UI inside the placeholder
    with placeholder.container():
        
        # 📊 Section 1: Colorful Metric Cards
        st.subheader("🎯 Live Recommended Prices (Our ML Decision)")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.info("📱 **iPhone 15**")
            st.metric(label="Recommended Price", value=f"₹{ip_price:,}", delta=f"Demand Score: {df.loc[df['product_name']=='iPhone 15', 'demand_score'].values[0]}/10")
            
        with col2:
            st.warning("💻 **Laptop Dell**")
            st.metric(label="Recommended Price", value=f"₹{lp_price:,}", delta=f"Demand Score: {df.loc[df['product_name']=='Laptop Dell', 'demand_score'].values[0]}/10")
            
        with col3:
            st.success("🎧 **Airpods Pro**")
            st.metric(label="Recommended Price", value=f"₹{ap_price:,}", delta=f"Demand Score: {df.loc[df['product_name']=='Airpods Pro', 'demand_score'].values[0]}/10")
            
        st.write("---")
        
        # 📈 Section 2: Real-Time Live Line Chart
        st.subheader("📈 Real-Time Price Fluctuation Chart (Live Changes)")
        chart_data = st.session_state['price_history'].set_index('Time')
        st.line_chart(chart_data)
        
        st.write("---")
        
        # 📋 Section 3: Raw Data Feed Table
        st.subheader("📋 Live Market Feed Database Table")
        st.dataframe(df, width="stretch")
        
    time.sleep(3) # Re-runs every 3 seconds
