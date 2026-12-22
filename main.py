import os
import time
from dotenv import load_dotenv
from google import genai

from prompts import caption, tweet, blog_outline, calendar_prompt
from history_manager import ContentHistory
from calendar_manager import parse_and_validate, save_calendar, load_calendar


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


# WEEK 3: GENERATE WEEKLY CONTENT CALENDAR

def generate_calendar():
    print("\n========== GENERATE WEEKLY CALENDAR ==========")

    topics_input = input(
        "Enter topics separated by commas: "
    ).strip()

    topics = [
        topic.strip()
        for topic in topics_input.split(",")
        if topic.strip()
    ]

    if not topics:
        print("Topics cannot be empty!")
        return

    days = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    prompt = calendar_prompt(topics, days)

    # Initial attempt + 2 JSON correction retries
    for attempt in range(3):

        print(
            f"\nGenerating calendar... "
            f"Attempt {attempt + 1} of 3"
        )

        response = generate_response(prompt)

        if not response:
            print("No response received from AI.")
            continue

        try:
            calendar = parse_and_validate(response)

            # Ensure the calendar contains all 7 days
            if len(calendar) != 7:
                raise ValueError(
                    "Calendar must contain exactly 7 items."
                )

            # Ensure every requested day is present
            generated_days = [
                item["day"] for item in calendar
            ]

            for day in days:
                if day not in generated_days:
                    raise ValueError(
                        f"Missing calendar day: {day}"
                    )

            save_calendar(calendar)

            print("\nWeekly calendar generated successfully!")

            print("\n========== WEEKLY CONTENT CALENDAR ==========")

            for item in calendar:
                print(f"\nDay: {item['day']}")
                print(f"Type: {item['type']}")
                print(f"Topic: {item['topic']}")
                print(f"Content: {item['text']}")
                print(f"Hashtags: {', '.join(item['hashtags'])}")

            print("\n============================================")

            return

        except ValueError as error:
            print("\nInvalid calendar JSON:", error)

            if attempt < 2:
                prompt = f"""
                Your previous response was invalid.

                Error: {error}

                Previous response:
                {response}

                Please correct the response.
                Return ONLY valid JSON matching the required schema.
                Do not include markdown or explanations.
                """

                print("Retrying with corrected JSON...")

    print("\nFailed to generate valid calendar after 3 attempts.")


# WEEK 3: VIEW SAVED CALENDAR

def view_calendar():
    print("\n========== VIEW CONTENT CALENDAR ==========")

    try:
        calendar = load_calendar()

        if not calendar:
            print("No saved calendar found!")
            print("Please generate a calendar first.")
            return

        print(
            f"\n{'DAY':<12} {'TYPE':<12} {'TOPIC':<25} CONTENT"
        )
        print("-" * 90)

        for item in calendar:
            day = item.get("day", "")
            content_type = item.get("type", "")
            topic = item.get("topic", "")
            content = item.get("text", "")

            print(
                f"{day:<12} "
                f"{content_type:<12} "
                f"{topic[:24]:<25} "
                f"{content}"
            )

            print(
                "Hashtags: "
                + ", ".join(item.get("hashtags", []))
            )

            print("-" * 90)

    except (ValueError, OSError) as error:
        print("Unable to load calendar:", error)

    except Exception as error:
        print("Unexpected error:", error)


# MAIN MENU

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
        print("6. Generate Weekly Calendar")
        print("7. View Calendar")
        print("8. Quit")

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
            generate_calendar()

        elif choice == "7":
            view_calendar()

        elif choice == "8":
            history.save()
            print("\nThank you for using ContentForge AI!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1 to 8.")


if __name__ == "__main__":
    main()