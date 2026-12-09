


import os
import time
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Check API key
if not API_KEY:
    print("ERROR: Gemini API key not found!")
    print("Please add GEMINI_API_KEY to your .env file.")
    raise SystemExit

# Create Gemini client
client = genai.Client(api_key=API_KEY)


def generate_caption(topic, tone="casual"):
    """Generate 3 social media captions using Gemini AI."""

    if not topic or not topic.strip():
        print("Please enter a valid topic!")
        return

    prompt = f"""
    You are a creative social media content writer.

    Generate exactly 3 unique Instagram captions
    about the following topic: {topic}

    Tone: {tone}

    Instructions:
    1. Make each caption short and attractive.
    2. Make all 3 captions different.
    3. Use suitable emojis.
    4. Include relevant hashtags.
    5. Avoid repeating sentences.
    6. Number the captions from 1 to 3.
    """

    # Try API request up to 3 times
    for attempt in range(3):

        try:
            print("\nGenerating captions... Please wait.")

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            if response.text:
                print("\n========== AI GENERATED CAPTIONS ==========")
                print(response.text)
                print("============================================")
            else:
                print("AI did not return any captions.")

            return

        except Exception as error:

            error_message = str(error)

            if "503" in error_message or "UNAVAILABLE" in error_message:

                print(
                    f"\nGemini server is busy. "
                    f"Attempt {attempt + 1} of 3."
                )

                if attempt < 2:
                    print("Retrying in 5 seconds...")
                    time.sleep(5)
                else:
                    print("Gemini is still busy.")
                    print("Please try again after some time.")

            else:
                print("\nSomething went wrong!")
                print("Please check your API key and internet.")
                print("Error:", error_message)
                return


def main():

    print("\n============================================")
    print("      AI SOCIAL MEDIA CAPTION GENERATOR")
    print("============================================")

    print("\nWelcome to the AI Caption Generator!")

    print("\nAvailable tones:")
    print("1. Funny")
    print("2. Professional")
    print("3. Casual")

    while True:

        topic = input(
            "\nEnter a topic (or type quit): "
        ).strip()

        # Exit condition
        if topic.lower() == "quit":
            print("\nThank you for using AI Caption Generator!")
            print("Goodbye!")
            break

        # Empty topic validation
        if not topic:
            print("ERROR: Topic cannot be empty!")
            continue

        # Select tone
        tone = input(
            "Choose tone (funny/professional/casual): "
        ).strip().lower()

        if tone not in ["funny", "professional", "casual"]:
            print("Invalid tone! Defaulting to casual.")
            tone = "casual"

        # Generate captions
        generate_caption(topic, tone)

        print("\n--------------------------------------------")
        time.sleep(1)


# Run the application
if __name__ == "__main__":
    main()
