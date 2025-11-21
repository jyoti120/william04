import streamlit as st
import pandas as pd
import yfinance as yf
from io import BytesIO

st.title("William Gann Date Market Movement Excel Generator")

# ----------------------------------------
# 1. User Inputs
# ----------------------------------------
tickers = {
    "Nifty 50": "^NSEI",
    "Dow Jones": "DJI",
    "Nasdaq": "^IXIC"
}

gann_date_ranges = [
    ("Feb 08", "Feb 10"),
    ("Mar 21", "Mar 23"),
    ("May 03", "May 07"),
    ("Jun 20", "Jun 25"),
    ("Aug 03", "Aug 08"),
    ("Sep 21", "Sep 24"),
    ("Nov 08", "Nov 11"),
    ("Dec 20", "Dec 24"),
]

years = [2023, 2024, 2025]

# ----------------------------------------
# 2. Function – Fetch Gann Date Data
# ----------------------------------------
def fetch_gann_data(ticker):
    full_df = pd.DataFrame()

    for year in years:
        for start, end in gann_date_ranges:
            start_date = f"{year}-{start.replace(' ', '-')}"
            end_date = f"{year}-{end.replace(' ', '-')}"
            
            df = yf.download(ticker, start=start_date, end=end_date)
            if not df.empty:
                df["Year"] = year
                df["Gann Start"] = start_date
                df["Gann End"] = end_date
                full_df = pd.concat([full_df, df])

    return full_df

# ----------------------------------------
# 3. Generate Excel File
# ----------------------------------------
def create_excel(dfs):
    output = BytesIO()
    writer = pd.ExcelWriter(output, engine='openpyxl')

    for name, df in dfs.items():
        df.to_excel(writer, sheet_name=name, index=True)

    writer.close()
    return output.getvalue()


# ----------------------------------------
# 4. Button – Process Data
# ----------------------------------------
if st.button("Generate Excel File"):
    st.write("Fetching data from Yahoo Finance... Please wait.")

    data_frames = {}

    for name, ticker in tickers.items():
        df = fetch_gann_data(ticker)
        data_frames[name] = df
        st.success(f"Fetched data for {name}")   # <-- FIXED LINE

    excel_file = create_excel(data_frames)

    st.download_button(
        label="Download Excel File",
        data=excel_file,
        file_name="William_Gann_Market_Data.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    st.success("Excel file is ready!")
