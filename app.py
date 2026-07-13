import streamlit as st
import pandas as pd

st.set_page_config(page_title="HHS Children Care ML Project", layout="wide")

st.title("HHS Unaccompanied Alien Children Program")
st.write("Machine Learning Internship Project")

uploaded_file = st.file_uploader("Upload the Excel file", type=["xlsx"])

if uploaded_file is not None:
    df = pd.read_excel(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Information")
    st.write(f"Rows: {df.shape[0]}")
    st.write(f"Columns: {df.shape[1]}")

    if st.checkbox("Show Statistical Summary"):
        st.write(df.describe())

    if st.checkbox("Show Column Names"):
        st.write(df.columns.tolist())