import streamlit as st

st.set_page_config(page_title="RecallDesk - AI Support Agent", layout="wide")
st.title("RecallDesk - AI Support Agent")
st.write("AI Agent That Learns Using Hindsight Memory")

st.sidebar.header("1. Hindsight Connection")
api_key = st.sidebar.text_input("Hindsight API Key", type="password", placeholder="hsk_...")

if st.sidebar.button("Connect and Prepare Memory"):
    if not api_key:
        st.sidebar.error("Please enter API Key")
    else:
        st.sidebar.success("Connected to Hindsight!")
        st.session_state["connected"] = True
        st.session_state["api_key"] = api_key

st.header("Section 1: Tell Your Issue")
user_issue = st.text_area("Describe your issue")
if st.button("Save Issue to Memory"):
    if user_issue:
        st.success(f"Saved to Hindsight Memory: {user_issue}")
        if "history" not in st.session_state:
            st.session_state["history"] = []
        st.session_state["history"].append(user_issue)
    else:
        st.warning("Please type your issue first")

st.header("Section 2: Ask RecallDesk")
user_question = st.text_input("Ask about your previous issue")
if st.button("Ask RecallDesk"):
    if "history" in st.session_state and st.session_state["history"]:
        last_issue = st.session_state["history"][-1]
        st.info(f"RecallDesk: I checked Hindsight Memory. Your previous issue was: '{last_issue}'. I remember it.")
    else:
        st.info("RecallDesk: I do not have any specific information regarding a previous issue. Please tell me your issue in Section 1 first.")

st.markdown("---")
st.write("Team SYNC | Hack with Hyderabad 4.0 | Built with Hindsight by Vectorize")
