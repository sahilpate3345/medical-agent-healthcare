# Medical Chatbot

A multi-functional Medical AI Assistant built using **Streamlit**, **LangChain**, **Groq** (for fast language model inference), and **Google Gemini** (for medical vision tasks).

## Features
- **General Medical Consultation**: Ask questions regarding symptoms, general health, or medical conditions and get advice powered by Groq (LLaMA3 models).
- **Medical Report Analysis**: Upload a medical image (like X-ray, MRI, blood test report, skin lesion) and ask the AI (Gemini 1.5 Pro) to analyze and explain it to you.

## Setup Instructions

1. **Install Dependencies:**
   Ensure you have Python installed, then install the provided requirements:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set Up the `.env` File:**
   Open the `.env` file in the root directory and provide your preferred API Keys.
   ```
   GROQ_API_KEY="your_groq_api_key_here"
   GOOGLE_API_KEY="your_google_api_key_here"
   ```
   - Get your Groq key via [Groq Console](https://console.groq.com/keys)
   - Get your Google API key via [Google AI Studio](https://aistudio.google.com/app/apikey)

3. **Run the Application Locally:**
   Start the Streamlit application by running the following command in your terminal:
   ```bash
   streamlit run app.py
   ```

## Disclaimer
This is a demonstration AI tool meant strictly for educational/informational purposes. The analyses provided by the chatbots do not substitute for professional medical diagnoses, advice, or treatments. Please consult a qualified doctor or healthcare provider if you have immediate medical concerns.
