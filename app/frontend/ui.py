import streamlit as st 
import requests

from app.common.logger import get_logger
logger = get_logger(__name__)

from app.common.custom_exception import CustomException
from app.config.settings import settings



st.set_page_config(page_title="Multi-Agent System UI", page_icon="🤖", layout="centered")
st.title("Multi-Agent System UI")

system_prompt = st.text_area("System Prompt (optional)", value="You are a helpful assistant.", height=80)
selected_model = st.selectbox("Select your AI Model", settings.ALLOWED_MODELS)

allow_search = st.checkbox("Allow Web Search", value=False)

user_query = st.text_area("Enter your query for the agents: ", height=120)

API_URL = "http://127.0.0.1:8587/chat"

if st.button("Ask Agents") and user_query.strip():

    payload= {
        "query": user_query,
        "llm_id": selected_model,
        "messages": [],
        "allow_search": allow_search,
        "system_prompt": system_prompt
    }
        
    try:
        logger.info(f"Sending query to API: {payload}")

        response = requests.post(API_URL, json=payload,timeout=30)

        if response.status_code== 200:

            data= response.json()
            agent_response = data.get("response", "No response from API")


            logger.info(f"Received response from API: {agent_response}")

            st.subheader("Agent Response:")
            st.markdown(agent_response.replace("\n", "<br>"), unsafe_allow_html=True)
        else:
            logger.error(f"API returned error: {response.status_code} - {response.text}")
            st.error(f"API Error: {response.status_code} - {response.text}")

    except Exception as e:
        logger.error(f"An error occurred while processing the query: {str(e)}")
        st.error(f"An error occurred: {str(CustomException('Failed to generate response', str(e)))}")
