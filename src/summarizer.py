# summarizer.py
from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

def summarize_text(text):
    """Use OpenAI to summarize content into structured report."""
    prompt = f"""
You are a professional news summarizer.

Summarize the following content:

{text}

Requirements:
- A single 100–150 word paragraph summary
- 3–5 bullet key takeaways
- List of important organizations, terms, or topics

Return ONLY a JSON object with keys:
"summary", "takeaways", "keywords"
"""

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )

    return response.choices[0].message.content
