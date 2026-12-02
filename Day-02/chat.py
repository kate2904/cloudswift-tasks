from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client()

config = types.GenerateContentConfig(
    system_instruction="You are a concise CloudSwift assistant. Keep answers short, clear, and helpful.",
    temperature=0.2,
    thinking_config=types.ThinkingConfig(
        thinking_level=types.ThinkingLevel.MEDIUM
    ),
)

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=config,
)

print("CloudSwift CLI Chatbot started! Type 'exit' or 'quit' to stop.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ("exit", "quit"):
        print("CloudSwift: Goodbye! Have a great day.")
        break

    if not user_input:
        continue

    response = chat.send_message(user_input)
    print(f"CloudSwift: {response.text}\n")