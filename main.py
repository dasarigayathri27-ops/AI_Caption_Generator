
import os
import time
from dotenv import load_dotenv
from google import genai

from prompts import caption, tweet, blog_outline
from history_manager import ContentHistory

# Load API key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("ERROR: Gemini API key not found!")
    print("Please check your .env file.")
    raise SystemExit

# Gemini client
client = genai.Client(api_key=API_KEY)

# History manager
history = ContentHistory()


def generate_response(prompt):
    """Generate content using Gemini AI."""

    for attempt in range(3):
        try:
            print("\nGenerating content... Please wait.")

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            if response.text:
                return response.text

            print("AI did not return any content.")
            return None

        except Exception as error:
            print("\nSomething went wrong:", error)

            if attempt < 2:
                print("Retrying in 5 seconds...")
                time.sleep(5)

    print("Unable to generate content. Please try again.")
    return None


def generate_content():
    print("\n1. Generate Caption")
    print("2. Generate Tweet")
    print("3. Generate Blog Outline")

    choice = input("\nChoose content type: ").strip()

    if choice not in ["1", "2", "3"]:
        print("Invalid choice!")
        return

    topic = input("Enter your topic: ").strip()

    if not topic:
        print("Topic cannot be empty!")
        return

    if choice == "1":
        tone = input(
            "Choose tone (funny/professional/casual): "
        ).strip().lower()

        if tone not in ["funny", "professional", "casual"]:
            print("Invalid tone! Using casual.")
            tone = "casual"

        prompt = caption(topic, tone)
        content_type = "caption"

    elif choice == "2":
        prompt = tweet(topic)
        content_type = "tweet"

    else:
        prompt = blog_outline(topic)
        content_type = "blog outline"

    output = generate_response(prompt)

    if output:
        print("\n========== GENERATED CONTENT ==========")
        print(output)
        print("=======================================")

        history.add(content_type, topic, output)


def regenerate_content():
    topic = input("Enter topic to regenerate: ").strip()

    if not topic:
        print("Topic cannot be empty!")
        return

    prompt = f"""
    Create a fresh and improved social media caption about {topic}.
    Make it shorter, engaging, creative and different from previous versions.
    Include relevant hashtags.
    """

    output = generate_response(prompt)

    if output:
        print("\n========== REGENERATED CONTENT ==========")
        print(output)
        print("=========================================")

        history.add("regenerated caption", topic, output)


def main():
    print("\n======================================")
    print("       CONTENTFORGE AI GENERATOR")
    print("======================================")

    while True:
        print("\n1. Generate Caption")
        print("2. Generate Tweet")
        print("3. Generate Blog Outline")
        print("4. View History")
        print("5. Regenerate Content")
        print("6. Quit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            print("\n========== GENERATE CAPTION ==========")
            topic = input("Enter your topic: ").strip()

            if not topic:
                print("Topic cannot be empty!")
                continue

            tone = input(
                "Choose tone (funny/professional/casual): "
            ).strip().lower()

            if tone not in ["funny", "professional", "casual"]:
                print("Invalid tone! Using casual.")
                tone = "casual"

            output = generate_response(caption(topic, tone))

            if output:
                print("\n", output)
                history.add("caption", topic, output)

        elif choice == "2":
            print("\n========== GENERATE TWEET ==========")
            topic = input("Enter your topic: ").strip()

            if not topic:
                print("Topic cannot be empty!")
                continue

            output = generate_response(tweet(topic))

            if output:
                print("\n", output)
                history.add("tweet", topic, output)

        elif choice == "3":
            print("\n========== GENERATE BLOG OUTLINE ==========")
            topic = input("Enter your topic: ").strip()

            if not topic:
                print("Topic cannot be empty!")
                continue

            output = generate_response(blog_outline(topic))

            if output:
                print("\n", output)
                history.add("blog outline", topic, output)

        elif choice == "4":
            history.view()

        elif choice == "5":
            regenerate_content()

        elif choice == "6":
            history.save()
            print("\nThank you for using ContentForge AI!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


if __name__ == "__main__":
    main()
