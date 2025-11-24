import os

import google.generativeai as genai

from dotenv import load_dotenv


load_dotenv()
GOOGLE_API_SECRET_KEY = os.getenv("GOOGLE_API_SECRET_KEY")
GOOGLE_API_MODEL = os.getenv("GOOGLE_API_MODEL")

if GOOGLE_API_SECRET_KEY:
    genai.configure(api_key=GOOGLE_API_SECRET_KEY)
def analyze_data(data_context: str, user_prompt: str) -> str:
    if not GOOGLE_API_SECRET_KEY or not GOOGLE_API_MODEL:
        return "Please configure all required variables."
    try:
        model = genai.GenerativeModel(GOOGLE_API_MODEL)
        full_prompt = f"""
        You are a data analyst. Analyze the following Excel data provided in CSV format.
        User Request: {user_prompt}
        Data:
        {data_context}    
        Please provide a concise and insightful analysis.
        """        
        response = model.generate_content(full_prompt)
        print('respinsess..', response)
        return response.text
    except Exception as e:
        print('error..', e) 
        return f"Unable to analyze the data."

