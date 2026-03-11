import streamlit as st
from dotenv import load_dotenv

# MUST be the first Streamlit command
st.set_page_config(
    page_title="AI Medical Assistant",
    page_icon="⚕️",
    layout="wide"
)

# Load env variables
load_dotenv()

from chat_system import render_chat_system
from report_qa_chat import render_report_qa

def main():
    st.sidebar.title("⚕️ Medical AI Chatbot")
    mode = st.sidebar.radio("Select Mode", ["General Consultation", "Report Analysis"])
    
    st.sidebar.markdown("---")
    st.sidebar.info("Disclaimer: This is an AI assistant. It provides general information and should not substitute for professional medical advice, diagnosis, or treatment always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.")
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("Conversation History")
    
    # Gather all messages from both modes
    all_history = ""
    if "messages" in st.session_state and st.session_state.messages:
        all_history += "--- General Consultation ---\n"
        for msg in st.session_state.messages:
            all_history += f"[{msg['role'].upper()}]: {msg['content']}\n\n"
            
    if "report_messages" in st.session_state and st.session_state.report_messages:
        all_history += "--- Report Analysis ---\n"
        for msg in st.session_state.report_messages:
            all_history += f"[{msg['role'].upper()}]: {msg['content']}\n\n"
    
    if all_history:
        # Show a preview on the left side
        with st.sidebar.expander("View Saved History"):
            st.text_area("Recent transcript", all_history, height=200, disabled=True)
            
        st.sidebar.download_button(
            label="🩺 Download Medical History",
            data=all_history,
            file_name="medical_chat_history.txt",
            mime="text/plain"
        )
    else:
        st.sidebar.caption("No history available yet.")
    
    # Prompt the user to check API keys
    import os
    if not os.getenv("GROQ_API_KEY") or not os.getenv("GOOGLE_API_KEY"):
        st.warning("Please configure your API keys in the `.env` file! The app needs GROQ_API_KEY and GOOGLE_API_KEY to function correctly.")
    
    if mode == "General Consultation":
        render_chat_system()
    elif mode == "Report Analysis":
        render_report_qa()

if __name__ == "__main__":
    main()
