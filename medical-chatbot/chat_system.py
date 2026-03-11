import streamlit as st
from qa_interface import run_medical_qa

def render_chat_system():
    st.header("General Medical Consultation")
    st.write("Ask any general health-related questions below.")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
        
    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("Describe your symptoms or ask a health question..."):
        # Display user message in chat message container
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Add to session history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Generate response
        with st.spinner("Analyzing your query..."):
            try:
                # We pass the history excluding the current message as it will be appended directly in the prompt
                response = run_medical_qa(prompt, st.session_state.messages[:-1])
            except Exception as e:
                response = f"An error occurred: {e}"
            
        with st.chat_message("assistant"):
            st.markdown(response)
        
        # Save assistant response to history
        st.session_state.messages.append({"role": "assistant", "content": response})
        
    if st.session_state.messages:
        if st.button("Clear Conversation"):
            st.session_state.messages = []
            st.rerun()
