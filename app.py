import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🧠 Smart Analytics Tool")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.header("📄 Dataset Preview")
    st.dataframe(df.head())

    st.header("📏 Dataset Shape")
    st.write(df.shape)

    st.header("❌ Missing Values Analysis")
    st.write(df.isnull().sum())

    st.header("📊 Statistical Summary")
    st.write(df.describe())

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) > 0:

        st.header("📈 Visualization 1 - Histogram")
        col1 = st.selectbox("Select column for Histogram", numeric_cols)
        fig1 = px.histogram(df, x=col1)
        st.plotly_chart(fig1)

        st.header("📉 Visualization 2 - Box Plot")
        col2 = st.selectbox("Select column for Box Plot", numeric_cols, key="box")
        fig2 = px.box(df, y=col2)
        st.plotly_chart(fig2)

        st.header("📊 Visualization 3 - Scatter Plot")
        x_col = st.selectbox("Select X-axis", numeric_cols, key="x")
        y_col = st.selectbox("Select Y-axis", numeric_cols, key="y")
        fig3 = px.scatter(df, x=x_col, y=y_col)
        st.plotly_chart(fig3)