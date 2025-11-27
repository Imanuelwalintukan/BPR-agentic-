import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Gemini API Configuration
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

if not GEMINI_API_KEY:
    raise ValueError("⚠️ Eror: GEMINI_API_KEY tidak ditemukan. Harap buat file .env dan tambahkan 'GEMINI_API_KEY=your_key'.")