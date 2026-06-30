import google.generativeai as genai
from django.conf import settings

# Configure Gemini API
genai.configure(api_key=settings.GEMINI_API_KEY)

# Initialize Gemini 1.5 Flash Model
model = genai.GenerativeModel("gemini-3-flash-preview")

def generate_response(prompt: str) -> str:
    """
    Generates response from Gemini API.
    :param prompt: The user prompt to send to Gemini.
    :return: Gemini's response or error message.
    """
    try:
        # Send prompt to Gemini API
        response = model.generate_content(prompt)

        # Return clean text
        return response.text.strip() if response and response.text else "No response from Gemini."
    except Exception as e:
        return f"Error calling Gemini API: {e}"
