import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Analytics Dashboard")

try:

    response = requests.get(
        f"{API_URL}/analytics"
    )

    if response.status_code == 200:

        data = response.json()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Queries",
            data["total_queries"]
        )

        col2.metric(
            "Success Rate",
            f"{data['success_rate']}%"
        )

        col3.metric(
            "Average Latency",
            f"{data['average_latency_ms']} ms"
        )

        st.divider()

        col4, col5 = st.columns(2)

        col4.metric(
            "Queries Today",
            data["queries_today"]
        )

        col5.metric(
            "Unanswered Queries",
            data["unanswered_queries"]
        )

        st.divider()

        st.subheader(
            "Most Frequent Questions"
        )

        questions = pd.DataFrame(
            data[
                "most_frequent_questions"
            ]
        )

        if not questions.empty:

            fig = px.bar(
                questions,
                x="question",
                y="count",
                title="Most Asked Questions"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.dataframe(
                questions,
                use_container_width=True
            )

        else:

            st.info(
                "No query logs found."
            )

    else:

        st.error(
            response.text
        )

except Exception as e:

    st.error(
        f"Failed to load analytics: {str(e)}"
    )