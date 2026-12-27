import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get API key securely from .env
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ API key not found.")
    print("Please add GEMINI_API_KEY to your .env file.")
    exit()

# Create Gemini client
client = genai.Client(api_key=api_key)

print("✨ ContentForge - AI Caption Generator")
print("Generate short social media captions using Gemini.")
print("Type 'quit' to exit.\n")

while True:

    # Get topic from user
    topic = input("Enter a topic: ").strip()

    # Exit command
    if topic.lower() == "quit":
        print("\n👋 Goodbye! Thanks for using ContentForge.")
        break

    # Empty topic validation
    if not topic:
        print("❌ Please enter a topic.\n")
        continue

    try:
        # Prompt Gemini to generate 3 different captions
        prompt = f"""
Write 3 short, upbeat social media captions about {topic}.

Make each caption different in tone:
1. Fun and energetic
2. Professional and inspiring
3. Casual and friendly

Keep each caption short and readable.
Number them as Caption 1, Caption 2, and Caption 3.
"""

        response = client.interactions.create(
            model="gemini-helium",
            input=prompt
        )

        print("\n✨ Generated Captions:\n")
        print(response.output_text)
        print("\n" + "-" * 50 + "\n")

    except Exception:
        print("\n❌ Unable to generate captions.")
        print("Please check your API key or internet connection.\n")