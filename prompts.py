
SYSTEM_PROMPT = """
You are ContentForge, an AI content writing assistant.

Rules:
- Write clear and engaging content.
- Stay relevant to the topic.
- Follow the requested tone and format.
- Avoid unnecessary explanations.
- Generate original content.
"""


def caption(topic, tone="friendly"):
    return f"""
{SYSTEM_PROMPT}

Create an engaging social media caption.

Topic: {topic}
Tone: {tone}

Requirements:
- Write 2 to 4 sentences.
- Make it interesting and readable.
- Add 3 relevant hashtags.
"""


def tweet(topic):
    return f"""
{SYSTEM_PROMPT}

Write a short tweet about: {topic}

Examples:

Topic: Artificial Intelligence
Tweet: AI is changing the world, one smart idea at a time.
Learn it, explore it, and build the future!

Topic: Education
Tweet: Every new skill is another step toward your dreams.
Keep learning. Keep growing.

Now write a tweet about: {topic}

Requirements:
- Keep it short.
- Use a similar style to the examples.
- Make it engaging and informative.
"""


def tweet_without_examples(topic):
    return f"""
{SYSTEM_PROMPT}

Write a short, engaging tweet about {topic}.
Keep it concise and informative.
"""


def blog_outline(topic):
    return f"""
{SYSTEM_PROMPT}

Create a blog outline about: {topic}

Return the following format:

Title: [Blog title]

1. Introduction
   [Description]

2. [Heading]
   [One-line description]

3. [Heading]
   [One-line description]

4. [Heading]
   [One-line description]

5. [Heading]
   [One-line description]

6. Conclusion
   [Description]

Include 4 to 6 main section headings.
"""
def calendar_prompt(topics, days):
    return f"""
{SYSTEM_PROMPT}

Create a weekly social media content calendar.

Topics: {topics}
Days: {days}

Respond with ONLY valid JSON matching this schema.
Do not include markdown code fences or explanations.

Return a JSON array with one object for each day.

Each object must contain:
- day: string
- type: string
- topic: string
- text: string
- hashtags: list of strings

Example:
[
    {{
        "day": "Monday",
        "type": "caption",
        "topic": "Artificial Intelligence",
        "text": "AI is shaping the future!",
        "hashtags": ["#AI", "#Technology"]
    }}
]

Generate one item for each day provided.
Make the content engaging and original.
"""