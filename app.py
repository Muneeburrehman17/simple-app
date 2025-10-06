import streamlit as st
import pandas as pd
import numpy as np

# Page config
st.set_page_config(page_title="My Streamlit App", page_icon="🚀")

# Title
st.title("🚀 Mera Streamlit App")

# Sidebar
st.sidebar.header("Options")
option = st.sidebar.selectbox("Choose an option:", ["Home", "Data Analysis", "Calculator"])

if option == "Home":
    st.header("Welcome!")
    st.write("Yeh mera pehla Streamlit app hai!")
    
    name = st.text_input("Apna naam enter karein:")
    if name:
        st.success(f"Hello {name}! 👋")

elif option == "Data Analysis":
    st.header("📊 Data Analysis")
    
    # Sample data
    data = pd.DataFrame({
        'x': np.random.randn(100),
        'y': np.random.randn(100)
    })
    
    st.subheader("Sample Data")
    st.dataframe(data.head())
    
    st.subheader("Chart")
    st.line_chart(data)

elif option == "Calculator":
    st.header("🧮 Simple Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        num1 = st.number_input("First number:", value=0.0)
    
    with col2:
        num2 = st.number_input("Second number:", value=0.0)
    
    operation = st.selectbox("Operation:", ["+", "-", "*", "/"])
    
    if st.button("Calculate"):
        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/" and num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero!"
        
        st.success(f"Result: {result}")