from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

def list_models():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: API Key not found.")
        return

    print(f"API Key found: {str(api_key)[:10]}...")
    
    try:
        client = genai.Client(api_key=api_key)
        print("Listing available models:")
        # List models that support generateContent
        for m in client.models.list():
             if 'generateContent' in m.supported_generation_methods:
                print(f"- {m.name}")
    except Exception as e:
        print(f"Error listing models: {e}")

if __name__ == "__main__":
    list_models()
