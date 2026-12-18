# ContentForge AI – Generative AI Content Generator

## Project Overview
ContentForge AI is a Python-based Generative AI application that uses Google's Gemini API to generate creative social media content.

## Features
- Generate AI-powered social media captions.
- Generate engaging tweets.
- Create structured blog outlines.
- Regenerate content with fresh prompts.
- View previously generated content.
- Save and load content history using JSON.
- Supports different caption tones: Funny, Professional, and Casual.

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
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## Installation and Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Key

Create a `.env` file in the project folder and add:

```text
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual Gemini API key.

### 3. Run the project
```bash
python main.py
```

## Application Menu
1. Generate Caption
2. Generate Tweet
3. Generate Blog Outline
4. View History
5. Regenerate Content
6. Quit

## Output
The application generates captions, tweets, and blog outlines based on user-provided topics. Generated content can be viewed through the history feature.

## Project Objective
To understand Generative AI, prompt engineering, API integration, and Python-based content automation.

## Author
Engineering Student

## Security
API keys are stored in the `.env` file and excluded from GitHub using `.gitignore`.
