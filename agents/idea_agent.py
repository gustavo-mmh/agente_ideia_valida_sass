# Agente para gerar Ideias
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_idea(prompt: str) -> str:
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(f"Crie uma ideia de micro SaaS: {prompt}")
    return response.text

