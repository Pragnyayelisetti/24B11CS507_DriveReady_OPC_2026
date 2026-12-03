"""
Day 1 - How LLMs work, and your first API call
Drive Ready - AI Agents | One Person Company (OPC) Initiative
Student: Karthik Nallakula (24P31A0550)

What this does:
    Calls an LLM through the Groq API and asks one bakery question
    for Sweet Crumbs Home Bakery, using the system prompt built in
    the Day 1 tutorial (Role, Facts, Rules, Format).

    The same build also exists as a notebook in this folder:
    agenticAI_Day1.ipynb (run in Google Colab with langchain-groq).

How to run:
    1. Get a free key at console.groq.com -> API Keys.
    2. Set it as an environment variable (never paste it in the code):
           export GROQ_API_KEY="your-key-here"
    3. Install the library and run:
           pip install openai
           python task.py
"""

import os

from openai import OpenAI

SYSTEM = """ROLE: You are the assistant for Sweet Crumbs Home Bakery.
FACTS: We bake to order. Orders need 24 hours' notice.
All cakes have eggless versions.
Plum cake Rs 500. Chocolate cake Rs 650. Cupcake Rs 80.
RULES: Never promise a delivery time.
If the answer isn't in FACTS, say "I'll check with the owner."
FORMAT: Under 50 words, friendly, English or Telugu matching the customer."""

MODEL = "openai/gpt-oss-20b"


def get_client():
    """Create the API client. The key comes from the environment, not the code."""
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("GROQ_API_KEY is not set.")
        print("Get a free key at console.groq.com -> API Keys, then run:")
        print('  export GROQ_API_KEY="your-key-here"')
        raise SystemExit(1)
    return OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")


def ask(client, question):
    """Send one question to the model and return its reply text."""
    response = client.chat.completions.create(
        model=MODEL,
        temperature=0.2,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": question},
        ],
    )
    print(response.choices[0].message.content)
    print(response.usage)
    return response


def main():
    client = get_client()
    ask(client, "Can I get an eggless cake today evening?")


if __name__ == "__main__":
    main()
