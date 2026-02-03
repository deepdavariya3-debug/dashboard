import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Config
st.set_page_config(page_title="My Smart Dashboard", layout="wide")

# 2. Sidebar with File Uploader
with st.sidebar:
    st.title("📂 Data Menu")
    
    # ફાઈલ અપલોડ કરવાનું બટન
    uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])
    
    st.divider()
    
    # --- તમારું નામ અહીં ઉમેર્યું છે ---
    st.info("Made by Deep Davariya") 
    # --------------------------------

# 3. Main Logic
st.title("📊 Interactive Business Dashboard")

if uploaded_file is not None:
    # જો યુઝરે ફાઈલ અપલોડ કરી હોય
    df = pd.read_csv(uploaded_file)
    st.success("File Uploaded Successfully!")
else:
    # જો ફાઈલ ન હોય તો ડમી ડેટા (Demo Data)
    st.info("Awaiting CSV upload. Showing Demo Data currently.")
    data = {
        'Product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headset'],
        'Sales': [5000, 1200, 3000, 4500, 800],
        'Profit': [1500, 400, 800, 1200, 300],
        'Month': ['Jan', 'Jan', 'Feb', 'Feb', 'Mar']
    }
    df = pd.DataFrame(data)

# 4. Show Data Preview
with st.expander("View Raw Data"):
    st.dataframe(df)

# 5. Dashboard Layout (KPI Metrics)
col1, col2, col3 = st.columns(3)
col1.metric("Total Rows", df.shape[0])
col2.metric("Total Columns", df.shape[1])
try:
    total_val = df.iloc[:, 1].sum() # બીજી કોલમનો સરવાળો
    col3.metric("Total Value", f"₹ {total_val}")
except:
    col3.metric("Total Value", "N/A")

st.divider()

# 6. Interactive Charts (Plotly)
col_graph1, col_graph2 = st.columns(2)

with col_graph1:
    st.subheader("Sales Bar Chart")
    # જો ડેટામાં સંખ્યા હોય તો જ ગ્રાફ બને
    num_cols = df.select_dtypes(include=['float', 'int']).columns
    if len(num_cols) > 0:
        x_val = st.selectbox("Select X axis", df.columns, index=0)
        y_val = st.selectbox("Select Y axis", num_cols, index=0)
        
        fig = px.bar(df, x=x_val, y=y_val, color=x_val, title=f"{x_val} vs {y_val}")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.write("No numeric data for chart.")

with col_graph2:
    st.subheader("Distribution Pie Chart")
    if len(num_cols) > 0:
        fig2 = px.pie(df, values=y_val, names=x_val, title="Percentage Share")
        st.plotly_chart(fig2, use_container_width=True)

# 7. Download Button
st.subheader("📥 Download Report")
csv = df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download Data as CSV",
    data=csv,
    file_name='my_dashboard_report.csv',
    mime='text/csv',
)