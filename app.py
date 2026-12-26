import os
import streamlit as st
from dotenv import load_dotenv
from agent import BusinessAgent
from database import initialize_database

load_dotenv()
st.set_page_config(page_title="Business Intelligence AI Agent", page_icon="🤖", layout="wide")
st.title("🤖 Business Intelligence & RAG AI Agent")
st.caption("A tool-using assistant for company knowledge, sales analytics and inventory questions.")


if not os.environ.get("GEMINI_API_KEY"):
    st.warning("Add GEMINI_API_KEY to your `.env` file, then restart the app.")
    st.stop()

initialize_database()
if "agent" not in st.session_state:
    st.session_state.agent = BusinessAgent()
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask about company policies, sales, inventory or operations...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Analyzing and selecting the right tools..."):
            try:
                answer, trace = st.session_state.agent.run(prompt)
                st.markdown(answer)
                with st.expander("Agent execution trace"):
                    for item in trace:
                        st.write(item)
            except Exception as exc:
                answer = f"An error occurred: {exc}"
                st.error(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
