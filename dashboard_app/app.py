import sqlite3, pandas as pd, streamlit as st
st.title("Logistics Delivery Performance")
con = sqlite3.connect("logistics.db")
kpi = pd.read_sql("SELECT * FROM hub_kpis", con)
st.dataframe(kpi); st.bar_chart(kpi.set_index("hub")["on_time_pct"])
