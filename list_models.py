import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

# List all available models
print("Mencari model-model yang tersedia...")
for model in genai.list_models():
    print(f"Model: {model.name}")
    print(f"  Supported Operations: {model.supported_generation_methods}")
    print()