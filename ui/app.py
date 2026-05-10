import streamlit as st
import requests
import json

API_URL = "http://localhost:8000/stream"

st.set_page_config(
    page_title="Enterprise AI Ops",
    layout="wide"
)

st.title("Enterprise AI Ops Assistant")

logs = st.text_area(
    "Paste Incident Logs",
    height=300
)

if st.button("Analyze Incident"):

    progress_box = st.empty()

    result_box = st.empty()

    progress_text = ""

    response = requests.post(
        API_URL,
        json={"logs": logs},
        stream=True
    )

    for line in response.iter_lines():

        if line:

            decoded = line.decode("utf-8")

            event = json.loads(decoded)

            event_type = event.get("event")

            if event_type == "FINAL_RESULT":

                result_box.json(
                    event["data"]
                )

            else:

                message = event.get(
                    "message",
                    ""
                )

                progress_text += (
                    f"✅ {message}\n"
                )

                progress_box.code(
                    progress_text
                )