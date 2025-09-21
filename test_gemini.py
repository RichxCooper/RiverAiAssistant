import google.generativeai as genai
import os

api_key = os.getenv("GOOGLE_API_KEY", "your_actual_google_api_key_here")
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-pro")
response = model.generate_content("Say hello")
print(response.text)
