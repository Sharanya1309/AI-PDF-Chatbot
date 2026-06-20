
import os
import sys
import time
from google import genai
from google.genai import types
API_KEY=os.environ.get("gemini_API_KEY","GEMINI_API_KEY")
if API_KEY=="YOUR_FREE_GEMINI_API_KEY_HERE":
    print("Please update the script with your real Gemini API key or set the GEMINI_API_KEY environment variable.")
    sys.exit(1)
client=genai.Client(api_key=API_KEY)
pdf_path=input("Enter the path to your PDF file (e.g., document.pdf):").strip()

if not os.path.exists(pdf_path):
    print(f"Error:File not found at '{pdf_path}'.Please check the path and try again.")
    sys.exit(1)

print(f"Uploading '{os.path.basename(pdf_path)}' to Gemini File API...")
uploaded_file=client.files.upload(file=pdf_path)
print(f"Upload complete. File URI: {uploaded_file.uri}")
print("Processing file...")
while uploaded_file.state.name == "PROCESSING":
    time.sleep(2)
    uploaded_file=client.files.get(name=uploaded_file.name)
if uploaded_file.state.name == "FAILED":
    print("Google File API failed to process the PDF.")
    sys.exit(1)
print("PDF loaded successfully.")
system_instruction=(
    "You are an expert document assistant. Your primary task is to answer user questions" 
    "accurately based *only* on the attached PDF document. If the information cannot be found or deduced"
    "from the document context, state politely that the document does not contain the information."
    "Donot hallucinate or rely on outside knowledge if it contradicts the document data."
)
chat=client.chats.create(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        system_instruction=system_instruction,
        temperature=0.2,
    )
)
print("Loading PDF into chat session...")
chat.send_message(
    message=[
        uploaded_file,
        "Please analyze this document., I will begin asking questions about it next."
    ]
)
print("\n"+"="*45)
print("PDF Chatbot Ready (type 'exit' to quit)")
print("="*45)
print("\nAI: I have your document loaded. Go ahead and ask me anything about it.")
while True:
    try:
        user_query=input("\nYou: ").strip()
        if user_query.lower()=='exit':
            print("Closing chat and cleaning up.")
            break
        if not user_query:
            print("please type a valid question.")
            continue
        response=chat.send_message(user_query)
        print(f"\nAI: {response.text}")
    except KeyboardInterrupt:
        print("\nExiting..")
        break
    except Exception as e:
        print(f"\nError occurred: {e}")
try:
    client.files.delete(name=uploaded_file.name)
    print("Rename file deleted.")
except Exception as e:
    print(f"Could not delete remote file: {e}")