
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL")


def review_content(content, topic, platform):

    if platform.strip().lower() == "seo blog":

        prompt = f"""
        You are a professional SEO Content Quality Reviewer Agent.

        Blog Topic: {topic}

        Blog Article created by Writer Agent:
        {content}

        Review this blog based on:

        1. Relevance to the topic.
        2. Search intent satisfaction.
        3. Primary keyword usage.
        4. Natural use of secondary keywords.
        5. SEO title quality.
        6. Meta description quality.
        7. H1, H2 and H3 heading structure.
        8. Readability and paragraph structure.
        9. Content usefulness and depth.
        10. FAQ section quality.
        11. Grammar and originality.
        12. Keyword stuffing or unnecessary repetition.

        Give:

        - Overall SEO quality score out of 10.
        - Content strengths.
        - SEO issues found.
        - Missing elements.
        - Specific improvement suggestions.
        - Final verdict: APPROVED or NEEDS IMPROVEMENT.

        Important:
        - Be honest and constructive.
        - Do not claim that the article will rank on Google.
        - Evaluate content quality, not actual Google ranking.

        """

    else:

        prompt = f"""
        You are a professional Social Media Quality Reviewer Agent.

        Topic: {topic}
        Platform: {platform}

        Content created by the Content Writer Agent:
        {content}

        Review the content based on:
        1. Relevance to the topic
        2. Platform suitability
        3. Engagement potential
        4. Clarity and readability
        5. Grammar and originality
        6. Strength of the hook and CTA

        Give:
        - Overall quality score out of 10
        - What is good
        - What needs improvement
        - Specific improvement suggestions
        - Final verdict: APPROVED or NEEDS IMPROVEMENT

        Be honest and constructive.
        """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text
