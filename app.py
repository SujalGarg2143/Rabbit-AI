import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Talking Rabbitt MVP")

uploaded_file = st.file_uploader("Upload Sales CSV")

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.write("Data Preview")
    st.dataframe(df)

    question = st.text_input("Ask a question about your data")

    if question:

        if "highest revenue" in question.lower():

            result = df.groupby("Region")["Revenue"].sum()

            top_region = result.idxmax()
            top_value = result.max()

            st.success(f"{top_region} has the highest revenue: {top_value}")

            fig, ax = plt.subplots()
            result.plot(kind="bar", ax=ax)
            ax.set_title("Revenue by Region")

            st.pyplot(fig)

        elif "sales trend" in question.lower():

            trend = df.groupby("Month")["Revenue"].sum()

            fig, ax = plt.subplots()
            trend.plot(kind="line", ax=ax)

            st.pyplot(fig)

        else:
            st.write("Question not recognized in MVP demo.")