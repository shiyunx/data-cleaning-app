import streamlit as st
import pandas as pd
from main import clean_data

st.title("Data Cleaning App")

# Upload file
file = st.file_uploader("upload csv or excel", type=["csv", "xlsx"])

if file is not None:

    # Read file
    if file.name.endswith(".csv"):
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    st.write("original data")
    st.dataframe(df)

    # Clean data
    if st.button("clean data"):

        cleaned_df = clean_data(df)
        st.success("data cleaning completed.")

        # Data cleaning summary
        summary = pd.DataFrame({
            "data_check": ["rows", "columns", "missing values", "duplicates"],
            "before_data_cleaning": [
                len(df),
                len(df.columns),
                df.isna().sum().sum(),
                df.duplicated().sum()
            ],
            "after_data_cleaning": [
                len(cleaned_df),
                len(cleaned_df.columns),
                cleaned_df.isna().sum().sum(),
                cleaned_df.duplicated().sum()
            ]
        })

        # Show results in two tabs
        tab1, tab2 = st.tabs(["cleaned_data", "data_cleaning_summary"])

        with tab1:
            st.dataframe(cleaned_df)

        with tab2:
            st.dataframe(summary)

        # Download Excel with two worksheets
        with pd.ExcelWriter("cleaned_data.xlsx", engine="openpyxl") as writer:
            cleaned_df.to_excel(writer, sheet_name="cleaned_data", index=False)
            summary.to_excel(writer, sheet_name="data_cleaning_summary", index=False)

        with open("cleaned_data.xlsx", "rb") as excel_file:
            st.download_button("download excel", data=excel_file, file_name="cleaned_data.xlsx")
