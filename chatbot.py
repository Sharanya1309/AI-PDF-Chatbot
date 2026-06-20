import os
from google import genai
client=genai.Client(api_key="GEMINI_API_KEY")
chat=client.chats.create(model="gemini-2.5-flash")
print("=======================================")
print(" Gemini Chatbot with Memory")
print("Type 'exit' to stop chatting.")0
print("=======================================")
while True:
    user_input=input("\nYou:")
    if user_input.lower()=="exit":
        print("Chat ended")
        break
    if not user_input.strip():
        continue
    try:
        response=chat.send_message(user_input)
        print("\nAI:", response.text)
    except Exception as e:
        print(f"\nAn error occurred: {e}")