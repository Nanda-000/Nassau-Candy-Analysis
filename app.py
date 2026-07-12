import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Nassau Candy Dashboard", layout="wide")

st.title("🍬 Nassau Candy Distributor Analysis")

uploaded_file = st.file_uploader("Upload Dataset", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset")
    st.dataframe(df)

    st.subheader("Dataset Information")
    st.write(df.describe(include="all"))

    st.subheader("Missing Values")
    st.write(df.isnull().sum())

    if "State/Province" in df.columns:
        state_sales = df["State/Province"].value_counts().reset_index()
        state_sales.columns = ["State", "Orders"]

        fig = px.bar(
            state_sales,
            x="State",
            y="Orders",
            title="Orders by State"
        )

        st.plotly_chart(fig, use_container_width=True)

    if "Ship Mode" in df.columns:
        ship = df["Ship Mode"].value_counts().reset_index()
        ship.columns = ["Ship Mode","Count"]

        fig2 = px.pie(
            ship,
            values="Count",
            names="Ship Mode",
            title="Ship Mode Distribution"
        )

        st.plotly_chart(fig2, use_container_width=True)

    st.success("Dashboard Loaded Successfully")