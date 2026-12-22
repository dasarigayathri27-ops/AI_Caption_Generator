import json
import os


CALENDAR_FILE = "calendar.json"


def parse_and_validate(response_text):
    """
    Parse AI response as JSON and validate required fields.
    """

    # Remove markdown code fences if present
    response_text = response_text.replace("```json", "")
    response_text = response_text.replace("```", "")
    response_text = response_text.strip()

    try:
        calendar = json.loads(response_text)
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON format: {error}")

    if not isinstance(calendar, list):
        raise ValueError("Calendar must be a JSON list.")

    required_keys = ["day", "type", "topic", "text", "hashtags"]

    for item in calendar:
        if not isinstance(item, dict):
            raise ValueError("Each calendar item must be a dictionary.")

        for key in required_keys:
            if key not in item:
                raise ValueError(f"Missing required key: {key}")

        if not isinstance(item["hashtags"], list):
            raise ValueError("Hashtags must be a list.")

    return calendar


def save_calendar(calendar):
    with open(CALENDAR_FILE, "w", encoding="utf-8") as file:
        json.dump(calendar, file, indent=4, ensure_ascii=False)

    print("\nCalendar saved successfully!")


def load_calendar():
    if not os.path.exists(CALENDAR_FILE):
        return []

    with open(CALENDAR_FILE, "r", encoding="utf-8") as file:
        return json.load(file)