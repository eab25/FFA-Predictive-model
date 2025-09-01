import streamlit as st
import pandas as pd
from src.pipeline import run_pipeline

st.set_page_config(page_title="FFA Monte Carlo", layout="wide")
st.title("FFA Monte Carlo Simulator")

file = st.file_uploader("Upload FFA historical CSV", type="csv")

if file:
    df = pd.read_csv(file, parse_dates=[0])
    df = df.set_index(df.columns[0])
    tenors = st.multiselect("Select tenors", df.columns.tolist(), default=df.columns[:3].tolist())
    month = st.selectbox("Delivery month (1=Jan,...,12=Dec)", list(range(1, 13)), index=0)
    n_paths = st.slider("Simulation paths", 1000, 50000, 5000, step=1000)

    results = run_pipeline(df, tenors, month, n_paths=n_paths, seed=7)
    st.metric("VaR 95%", f"{results['VaR95']:.2f}")
    st.metric("CVaR 95%", f"{results['CVaR95']:.2f}")
    st.write("Forward today", pd.Series(results["fwd0"], index=tenors))
    st.line_chart(pd.DataFrame(results["avg_settle"], columns=tenors))
