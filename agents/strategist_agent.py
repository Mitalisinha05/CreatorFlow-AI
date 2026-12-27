
from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL")


def create_content_strategy(research, topic, platform):

    if platform.strip().lower() == "seo blog":

        prompt = f"""
        You are a professional SEO Content Strategist Agent.

        Blog Topic: {topic}

        Research provided by Research Agent:
        {research}

        Create a detailed SEO blog content strategy.

        Include:

        1. Recommended SEO-friendly blog title.
        2. Primary keyword.
        3. Secondary keyword placement plan.
        4. Search intent and audience.
        5. Suggested URL slug.
        6. Meta title and meta description.
        7. H1 heading.
        8. Complete H2 and H3 heading structure.
        9. Recommended article introduction.
        10. Main points to cover under each heading.
        11. Frequently Asked Questions (FAQs).
        12. Internal linking opportunities.
        13. Suggested Call to Action (CTA).
        14. Recommended tone and writing style.

        SEO guidelines:
        - Keep headings clear and meaningful.
        - Use keywords naturally.
        - Avoid keyword stuffing.
        - Focus on user search intent.
        - Prioritize helpful and readable content.
        - Do not promise search rankings.

        Do not write the final blog article yet.
        """

    else:

        prompt = f"""
        You are a professional Content Strategist Agent.

        Topic: {topic}
        Platform: {platform}

        Research provided by Research Agent:
        {research}

        Based on this research, create a content strategy.

        Include:
        1. Best content angle
        2. Target audience
        3. Three attention-grabbing hooks
        4. Recommended content format
        5. Content structure (beginning, middle, ending)
        6. Call to Action (CTA)
        7. Tone and style

        Make the strategy engaging and suitable for the selected platform.
        Do not write the final content yet.
        """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text
