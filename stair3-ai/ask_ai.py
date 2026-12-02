import os
from dotenv import load_dotenv
from google import genai

# 1. Load the secret key from the .env file into the environment
load_dotenv()
 
# 2. Read the key (never hard-code it here!)
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("No GEMINI_API_KEY found. Put it in a .env file next to this script.")
    raise SystemExit

# 3. Create the client (the 'waiter' that talks to Gemini)
client = genai.Client(api_key=api_key)

# 4. Send ONE question and print the answer
question = "In one sentence, what is an API?"
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=question,
)

print("Q:", question)
print("A:", response.text)
