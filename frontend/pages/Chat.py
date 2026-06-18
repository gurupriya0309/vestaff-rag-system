import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Chat",
    page_icon="💬",
    layout="wide"
)

st.title("💬 Chat with AWS Customer Agreement")

question = st.text_input(
    "Enter your question"
)

if st.button("Ask Question"):

    if question.strip() == "":
        st.warning("Please enter a question.")

    else:

        with st.spinner(
            "Generating answer..."
        ):

            try:

                response = requests.post(
                    f"{API_URL}/ask",
                    json={
                        "query": question
                    }
                )

                if response.status_code == 200:

                    data = response.json()

                    st.subheader(
                        "Answer"
                    )

                    st.success(
                        data["answer"]
                    )

                    st.subheader(
                        "Sources"
                    )

                    for idx, source in enumerate(
                        data["sources"],
                        start=1
                    ):

                        with st.expander(
                            f"Source {idx}"
                        ):
                            st.write(source)

                    st.metric(
                        "Latency (ms)",
                        round(
                            data["latency_ms"],
                            2
                        )
                    )

                else:

                    st.error(
                        response.json()[
                            "detail"
                        ]
                    )

            except Exception as e:

                st.error(
                    f"Connection Error: {str(e)}"
                )