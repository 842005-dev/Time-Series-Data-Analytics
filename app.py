# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Time-Series Data Analytics", layout="wide")

st.title("Time-Series Data Analytics")

@st.cache_data
def load_data(path="IBM_data.csv"):
    df = pd.read_csv(path, parse_dates=True, infer_datetime_format=True)
    # try common datetime column names
    for c in ["Date", "date", "timestamp", "Timestamp"]:
        if c in df.columns:
            df[c] = pd.to_datetime(df[c], errors="coerce")
            df.set_index(c, inplace=True)
            break
    return df

df = load_data("IBM_data.csv")
st.write("Data preview:", df.head())

# Let user pick a numeric column to plot
num_cols = df.select_dtypes("number").columns.tolist()
if not num_cols:
    st.warning("No numeric columns found to plot.")
else:
    col = st.selectbox("Choose numeric column to plot", num_cols)
    if st.button("Show plot"):
        fig, ax = plt.subplots(figsize=(10, 4))
        df[col].plot(ax=ax)
        ax.set_title(col)
        ax.set_xlabel("Date")
        ax.set_ylabel(col)
        st.pyplot(fig)

# Add simple summary
if st.checkbox("Show summary stats"):
    st.dataframe(df.describe())
