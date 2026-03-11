import os
import base64
from io import BytesIO
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from PIL import Image

# Automatically load the variables from .env if present
load_dotenv()

def get_groq_model(model_name="llama-3.3-70b-versatile", temperature=0.3):
    """
    Returns an instance of ChatGroq.
    Models available natively usually include llama-3.3-70b-versatile, miXtral-8x7b-32768, etc.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set. Please configure it in your .env file.")
    return ChatGroq(api_key=api_key, model_name=model_name, temperature=temperature)

def get_google_model(model_name="gemini-3-flash-preview", temperature=0.3):
    """
    Returns an instance of ChatGoogleGenerativeAI for Vision capabilities.
    Gemini 3 Flash Preview is an excellent multimodal model.
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY is not set. Please configure it in your .env file.")
    return ChatGoogleGenerativeAI(google_api_key=api_key, model=model_name, temperature=temperature)

def process_uploaded_image(uploaded_file) -> Image.Image:
    """
    Converts a Streamlit uploaded file to a PIL Image format safely.
    """
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        # Convert to RGB if needed (e.g., PNG with alpha channel)
        if image.mode != 'RGB':
            image = image.convert('RGB')
        return image
    return None

def image_to_base64(image: Image.Image) -> str:
    """
    Converts a PIL Image object to a base64 encoded string data URL.
    This facilitates passing images to Langchain models seamlessly.
    """
    buffered = BytesIO()
    # Save the image as JPEG
    image.save(buffered, format="JPEG")
    img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
    return f"data:image/jpeg;base64,{img_str}"
