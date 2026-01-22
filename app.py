import streamlit as st
import pandas as pd
from src.data_processor import get_basic_stats, clean_data
from src.visualizer import plot_correlation, plot_distribution

st.set_page_config(page_title="DataLens", layout="wide")

st.title("📊 DataLens: Automated EDA")
st.markdown("Upload your dataset to get instant insights and visualizations.")

# Sidebar for Uploading
st.sidebar.header("Configuration")
uploaded_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    # Load Data
    df = pd.read_csv(uploaded_file)
    
    # 1. Dashboard Stats
    stats = get_basic_stats(df)
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Rows", stats["rows"])
    col2.metric("Columns", stats["cols"])
    col3.metric("Missing Values", stats["missing_values"])
    col4.metric("Duplicates", stats["duplicates"])

    # Tabs for Organization
    tab1, tab2, tab3 = st.tabs(["📋 Data Preview", "📈 Visualizations", "🛠️ Cleaning"])

    with tab1:
        st.subheader("Raw Data Preview")
        st.dataframe(df.head(10))
        st.subheader("Statistical Summary")
        st.write(df.describe())

    with tab2:
        st.subheader("Correlation Analysis")
        st.plotly_chart(plot_correlation(df), use_container_width=True)
        
        st.subheader("Column Distribution")
        target_col = st.selectbox("Select a column to visualize:", df.columns)
        st.plotly_chart(plot_distribution(df, target_col), use_container_width=True)

    with tab3:
        if st.button("Run Auto-Cleaning"):
            df_cleaned = clean_data(df)
            st.success("Data Cleaned! Missing values handled.")
            st.dataframe(df_cleaned.head())
            
            # Download button for cleaned data
            csv = df_cleaned.to_csv(index=False).encode('utf-8')
            st.download_button("Download Cleaned CSV", data=csv, file_name="cleaned_data.csv")

else:
    st.info("Please upload a CSV file from the sidebar to begin.")