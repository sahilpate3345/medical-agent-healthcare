import streamlit as st
from utils_simple import get_google_model, process_uploaded_image, image_to_base64
from langchain_core.messages import HumanMessage
from prompts import REPORT_ANALYSIS_PROMPT
from crew_agents import run_medical_crew

def render_report_qa():
    st.header("Medical Report Analysis")
    st.write("Upload your X-ray, MRI, Skin Image, or lab test report to ask questions about it.")
    
    uploaded_file = st.file_uploader("Choose an image file...", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        image = process_uploaded_image(uploaded_file)
        
        # Determine column layout to show image and chat
        col1, col2 = st.columns([1, 1])
        with col1:
            st.image(image, caption="Uploaded Medical Report", use_container_width=True)
            
        with col2:
            st.subheader("Chat about this report")
            
            # Sub-state for report chat
            if "report_messages" not in st.session_state:
                st.session_state.report_messages = []
                
            # Render chat messages for report
            for msg in st.session_state.report_messages:
                with st.chat_message(msg["role"]):
                    st.markdown(msg["content"])
                    
            if user_q := st.chat_input("Ask a question about your report...", key="report_q"):
                # Display and save user query
                st.session_state.report_messages.append({"role": "user", "content": user_q})
                with st.chat_message("user"):
                    st.markdown(user_q)
                    
                with st.spinner("Analyzing visual report with Gemini..."):
                    try:
                        # Convert image to base64
                        img_b64 = image_to_base64(image)
                        
                        # Initialize Vision Model (using Gemini 3 Flash Preview)
                        llm = get_google_model(model_name="gemini-3-flash-preview")
                        
                        # Have Gemini extract pure details from the image to feed the Doctor Crew
                        extraction_prompt = "Carefully analyze this medical report image. Extract any text, anomalies, and structural details completely and precisely. Do not make a final diagnosis yet, just list what you see."
                        
                        # Structure the input for Langchain Google GenAI vision capabilities
                        message = HumanMessage(
                            content=[
                                {"type": "text", "text": extraction_prompt},
                                {"type": "image_url", "image_url": {"url": img_b64}}
                            ]
                        )
                        
                        gemini_response = llm.invoke([message])
                        image_analysis_text = gemini_response.content
                        
                        crew_status = st.info("Initial analysis complete! Multi-Doctor Crew is now collaborating on a diagnosis and response. This may take a moment...")
                        
                        # Launch CrewAI Multi-Doctor collaboration
                        ai_resp = run_medical_crew(image_analysis_text, user_q)
                        
                        crew_status.empty() # Clear the info bar

                        
                    except Exception as e:
                        import traceback
                        traceback.print_exc()
                        ai_resp = f"Error processing the image: {e}. Please ensure your GOOGLE_API_KEY is correct and the image is valid."
                        
                # Display and save AI response
                with st.chat_message("assistant"):
                    st.markdown(ai_resp)
                st.session_state.report_messages.append({"role": "assistant", "content": ai_resp})
            
            # Clear chat button
            if st.session_state.report_messages:
                if st.button("Clear Report History"):
                    st.session_state.report_messages = []
                    st.rerun()
