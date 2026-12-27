
import os
from dotenv import load_dotenv
from google import genai

# Load API key and model from .env file
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL")


def research_topic(topic, platform):

    if platform.strip().lower() == "seo blog":

        prompt = f"""
        You are a professional SEO content research agent.

        Research the following blog topic:
        Topic: {topic}

        Your tasks:

        1. Identify the main subject.
        2. Suggest one primary SEO keyword.
        3. Suggest 8-10 relevant secondary keywords.
        4. Identify the likely search intent:
           Informational, Navigational, Commercial or Transactional.
        5. Identify the target audience.
        6. Suggest 5 important subtopics for the blog.
        7. Identify common questions users may search for.
        8. Suggest useful content gaps or angles.
        9. Mention important facts and misconceptions.
        10. Suggest relevant entities and related concepts.

        Important:
        - Do not invent keyword search volume or ranking data.
        - Clearly distinguish suggestions from verified facts.
        - Keep the research structured and useful.
        - Do not write the final blog article yet.
        """

    else:

        prompt = f"""
        You are a professional content research agent.

        Research the following topic:
        Topic: {topic}
        Target Platform: {platform}

        Your tasks:
        1. Identify the main subject.
        2. Find 5 important points about the topic.
        3. Identify the target audience.
        4. Suggest 3 interesting content angles.
        5. Mention any important facts or misconceptions.

        Keep the research clear, useful and structured.
        Do not write the final content yet.
        """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text
