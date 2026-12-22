# ContentForge AI – Generative AI Content Generator

## Project Overview
ContentForge AI is a Python-based Generative AI application that uses Google's Gemini API to generate creative social media content and structured weekly content calendars.

## Features
- Generate AI-powered social media captions.
- Generate engaging tweets.
- Create structured blog outlines.
- Regenerate content with fresh prompts.
- View previously generated content.
- Save and load content history using JSON.
- Supports different caption tones: Funny, Professional, and Casual.
- Generate a 7-day weekly content calendar using AI.
- Generate structured JSON output for each calendar day.
- Parse and validate AI-generated JSON responses.
- Retry when the AI returns invalid JSON.
- Save and load weekly calendars using `calendar.json`.
- View the weekly calendar in a readable format.

## Technologies Used
- Python
- Google Gemini API
- Generative AI
- Prompt Engineering
- JSON
- python-dotenv

## Project Structure
```text
AI_Caption_Generator/
│
├── main.py
├── prompts.py
├── history_manager.py
├── calendar_manager.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## Installation and Setup

### 1. Clone the repository
```bash
git clone https://github.com/dasarigayathri27-ops/AI_Caption_Generator.git
cd AI_Caption_Generator
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the project folder and add:

```text
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual Gemini API key.

### 4. Run the project
```bash
python main.py
```

## Application Menu
1. Generate Caption
2. Generate Tweet
3. Generate Blog Outline
4. View History
5. Regenerate Content
6. Generate Weekly Calendar
7. View Calendar
8. Quit

## Week 3 – Structured JSON Content Calendar

The application generates a weekly content calendar with seven daily posts.

Each calendar item contains:
- `day`
- `type`
- `topic`
- `text`
- `hashtags`

The application uses JSON parsing and validation to check the AI response. If the response is invalid, it retries generation up to two additional times.

Successfully generated calendars are saved in `calendar.json` and can be loaded and displayed using the View Calendar option.

## Output
The application generates captions, tweets, blog outlines, and weekly content calendars based on user-provided topics.

Generated content history and weekly calendars are stored locally using JSON files.

## Project Objective
To understand Generative AI, prompt engineering, API integration, structured JSON output, data validation, and Python-based content automation.

## Author
Engineering Student

## Security
API keys are stored in the `.env` file and excluded from GitHub using `.gitignore`.
Generated history and calendar files are also excluded from GitHub.