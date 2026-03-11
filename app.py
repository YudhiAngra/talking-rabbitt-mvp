import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Talking Rabbitt 🐰")
st.write("Upload a CSV file and ask questions about your data.")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.write("Data Preview")
    st.dataframe(df)

    question = st.text_input("Ask a question")

    if question:

        if "highest revenue" in question.lower():
            result = df.groupby("Region")["Revenue"].sum()
            max_region = result.idxmax()
            max_value = result.max()

            st.write(f"Region with highest revenue: {max_region} ({max_value})")

            fig, ax = plt.subplots()
            result.plot(kind="bar", ax=ax)
            st.pyplot(fig)

        elif "total revenue" in question.lower():
            total = df["Revenue"].sum()
            st.write(f"Total Revenue: {total}")

        else:
            st.write("Try asking: 'Which region has highest revenue?'")