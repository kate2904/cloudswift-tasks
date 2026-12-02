from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

prompt = f"""
Hello, how are you?
"""

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt,
)

print(response.text)