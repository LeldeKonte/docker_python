import os
from gemini import ask_gemini_with_fallback

print("STARTS OK")

print("DEBUG ENV:", os.getenv("API_KEY"))

api_key = os.getenv("API_KEY")

if not api_key:
    print("❌ NAV API KEY .env failā")
    exit()

while True:
    prompt = input("Uzraksti jautājumu: ")
    print("DEBUG INPUT OK")

    response = ask_gemini_with_fallback(prompt, api_key)

    print("\nATBILDE:\n", response)