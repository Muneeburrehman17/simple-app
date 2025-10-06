import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import requests
import json

# Page configuration
st.set_page_config(
    page_title="Advanced Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.title("🚀 Navigation")
page = st.sidebar.selectbox("Choose Page:", [
    "Dashboard", 
    "Data Analysis", 
    "Machine Learning", 
    "Financial Analytics",
    "Real-time Data",
    "Settings"
])

# Main Dashboard
if page == "Dashboard":
    st.markdown('<h1 class="main-header">📊 Advanced Analytics Dashboard</h1>', unsafe_allow_html=True)
    
    # Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Users", "1,234", "12%")
    with col2:
        st.metric("Revenue", "$45,678", "8%")
    with col3:
        st.metric("Conversion Rate", "3.2%", "-2%")
    with col4:
        st.metric("Active Sessions", "567", "15%")
    
    # Charts Row
    col1, col2 = st.columns(2)
    
    with col1:
        # Sample time series data
        dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
        values = np.cumsum(np.random.randn(len(dates))) + 100
        df_time = pd.DataFrame({'Date': dates, 'Value': values})
        
        fig = px.line(df_time, x='Date', y='Value', title='📈 Revenue Trend')
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Pie chart
        categories = ['Product A', 'Product B', 'Product C', 'Product D']
        values = [30, 25, 25, 20]
        
        fig = px.pie(values=values, names=categories, title='🥧 Sales Distribution')
        st.plotly_chart(fig, use_container_width=True)

elif page == "Data Analysis":
    st.title("🔍 Advanced Data Analysis")
    
    # File uploader
    uploaded_file = st.file_uploader("Upload CSV file", type=['csv'])
    
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("📋 Data Preview")
            st.dataframe(df.head(10))
        
        with col2:
            st.subheader("📊 Data Info")
            st.write(f"Rows: {df.shape[0]}")
            st.write(f"Columns: {df.shape[1]}")
            st.write("Data Types:")
            st.write(df.dtypes)
        
        # Statistical Analysis
        if st.checkbox("Show Statistical Summary"):
            st.subheader("📈 Statistical Summary")
            st.write(df.describe())
        
        # Correlation Matrix
        if st.checkbox("Show Correlation Matrix"):
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            if len(numeric_cols) > 1:
                corr_matrix = df[numeric_cols].corr()
                fig = px.imshow(corr_matrix, text_auto=True, title="🔗 Correlation Matrix")
                st.plotly_chart(fig, use_container_width=True)
    else:
        # Generate sample data
        st.info("Upload a CSV file or use sample data below")
        if st.button("Generate Sample Data"):
            sample_data = pd.DataFrame({
                'Date': pd.date_range('2024-01-01', periods=100),
                'Sales': np.random.randint(100, 1000, 100),
                'Profit': np.random.randint(10, 100, 100),
                'Category': np.random.choice(['A', 'B', 'C'], 100)
            })
            st.dataframe(sample_data)

elif page == "Machine Learning":
    st.title("🤖 Machine Learning Models")
    
    tab1, tab2, tab3 = st.tabs(["Linear Regression", "Classification", "Clustering"])
    
    with tab1:
        st.subheader("📈 Linear Regression Demo")
        
        # Generate sample data
        n_points = st.slider("Number of data points:", 50, 500, 100)
        noise = st.slider("Noise level:", 0.1, 2.0, 0.5)
        
        x = np.linspace(0, 10, n_points)
        y = 2 * x + 1 + np.random.normal(0, noise, n_points)
        
        # Simple linear regression
        coeffs = np.polyfit(x, y, 1)
        y_pred = np.polyval(coeffs, x)
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=y, mode='markers', name='Data Points'))
        fig.add_trace(go.Scatter(x=x, y=y_pred, mode='lines', name='Regression Line'))
        fig.update_layout(title="Linear Regression Visualization")
        st.plotly_chart(fig, use_container_width=True)
        
        st.write(f"Equation: y = {coeffs[0]:.2f}x + {coeffs[1]:.2f}")
    
    with tab2:
        st.subheader("🎯 Classification Demo")
        st.write("Feature coming soon...")
    
    with tab3:
        st.subheader("🔍 Clustering Demo")
        st.write("Feature coming soon...")

elif page == "Financial Analytics":
    st.title("💰 Financial Analytics")
    
    # Investment Calculator
    st.subheader("📊 Investment Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        initial_amount = st.number_input("Initial Investment ($):", value=10000)
        monthly_contribution = st.number_input("Monthly Contribution ($):", value=500)
        annual_return = st.slider("Expected Annual Return (%):", 1, 20, 7)
        years = st.slider("Investment Period (years):", 1, 50, 10)
    
    with col2:
        # Calculate compound interest
        months = years * 12
        monthly_rate = annual_return / 100 / 12
        
        future_value = initial_amount * (1 + monthly_rate) ** months
        if monthly_contribution > 0:
            future_value += monthly_contribution * (((1 + monthly_rate) ** months - 1) / monthly_rate)
        
        total_invested = initial_amount + (monthly_contribution * months)
        profit = future_value - total_invested
        
        st.metric("Future Value", f"${future_value:,.2f}")
        st.metric("Total Invested", f"${total_invested:,.2f}")
        st.metric("Profit", f"${profit:,.2f}")
        st.metric("ROI", f"{(profit/total_invested)*100:.1f}%")

elif page == "Real-time Data":
    st.title("⚡ Real-time Data Monitoring")
    
    # Placeholder for real-time data
    placeholder = st.empty()
    
    if st.button("Start Real-time Simulation"):
        for i in range(10):
            with placeholder.container():
                # Generate random data
                current_time = datetime.now().strftime("%H:%M:%S")
                value = np.random.randint(50, 150)
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Current Time", current_time)
                with col2:
                    st.metric("Live Value", value)
                with col3:
                    st.metric("Status", "🟢 Active")
                
                # Live chart
                x_data = list(range(i+1))
                y_data = np.random.randint(50, 150, i+1)
                
                fig = px.line(x=x_data, y=y_data, title="Live Data Stream")
                st.plotly_chart(fig, use_container_width=True)
                
                import time
                time.sleep(1)

elif page == "Settings":
    st.title("⚙️ Settings")
    
    st.subheader("🎨 Theme Settings")
    theme = st.selectbox("Choose Theme:", ["Light", "Dark", "Auto"])
    
    st.subheader("📊 Dashboard Settings")
    auto_refresh = st.checkbox("Auto Refresh Dashboard")
    refresh_interval = st.slider("Refresh Interval (seconds):", 5, 60, 30)
    
    st.subheader("🔔 Notifications")
    email_notifications = st.checkbox("Email Notifications")
    push_notifications = st.checkbox("Push Notifications")
    
    if st.button("Save Settings"):
        st.success("Settings saved successfully!")

# Footer
st.markdown("---")
st.markdown("Made with ❤️ using Streamlit | © 2024 Advanced Analytics Dashboard")