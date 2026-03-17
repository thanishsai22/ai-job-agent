import streamlit as st
import pandas as pd

st.title("AI Job Agent")

df = pd.read_excel("outputs/ranked_jobs.xlsx")

st.write("Top Matching Jobs")

st.dataframe(df)

st.bar_chart(df["match_score"])

keyword = st.text_input("Search Job")

if keyword:
    filtered = df[df["title"].str.contains(keyword,case=False)]
    st.write(filtered)