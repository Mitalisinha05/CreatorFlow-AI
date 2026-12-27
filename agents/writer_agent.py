
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL")


def write_content(strategy, topic, platform):

    if platform.strip().lower() == "seo blog":

        prompt = f"""
        You are a professional SEO Blog Content Writer.

        Blog Topic: {topic}

        SEO Content Strategy:
        {strategy}

        Write a complete, high-quality SEO-friendly blog article.

        Instructions:

        1. Start with an engaging introduction.
        2. Use one clear H1 heading.
        3. Organize the article using meaningful H2 and H3 headings.
        4. Naturally include the primary and secondary keywords.
        5. Explain each topic in useful detail.
        6. Use simple, readable and natural language.
        7. Include relevant examples wherever useful.
        8. Add a Frequently Asked Questions section.
        9. Write a helpful conclusion.
        10. Include a meaningful Call to Action.
        11. Avoid keyword stuffing and unnecessary repetition.
        12. Do not invent statistics, facts or research sources.

        Also include:
        - SEO Title
        - Meta Description
        - Suggested URL Slug
        - Primary Keyword
        - Secondary Keywords

        Return the complete blog article in Markdown format.
        Return only the final content.
        """

    else:

        prompt = f"""
        You are a professional Social Media Content Writer.

        Topic: {topic}
        Platform: {platform}

        Content Strategy:
        {strategy}

        Create complete, engaging and platform-specific content.

        Instructions:

        1. For Instagram:
           - Write an engaging caption.
           - Include relevant hashtags.
           - Add a strong CTA.

        2. For LinkedIn:
           - Write a professional and engaging post.
           - Use readable paragraphs.
           - Include a meaningful CTA.

        3. For YouTube Shorts:
           - Create an attention-grabbing title.
           - Write a short video script.
           - Include a strong opening hook.
           - Add a CTA.

        Make the content original, useful and audience-friendly.

        Return only the final content.
        """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )
            break

        except Exception as e:
            if attempt == 2:
                raise

            print(
                f"Gemini busy. Retrying... Attempt {attempt + 1}/3"
            )
            time.sleep(5)

    return response.text
