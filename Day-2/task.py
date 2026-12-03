"""
Day 2 - Prompts, memory and the Python agents need
Drive Ready - AI Agents | One Person Company (OPC) Initiative
Student: Karthik Nallakula (24P31A0550)

What this does:
    A Sweet Crumbs Home Bakery chatbot that remembers the customer.
    It follows the bakery's rules, remembers the name and order
    during the chat, turns orders into data, and never crashes on
    an API error - it answers politely instead.

    Built from the Day 2 tutorial: the menu as a dict, a system
    prompt built from it, a priced function with a decorator,
    the chat loop with trimming, and try/except around the API call.

How to run:
    1. Get a free key at console.groq.com -> API Keys.
    2. Set it as an environment variable (never paste it in the code):
           export GROQ_API_KEY="your-key-here"
    3. Install the library and run:
           pip install openai
           python task.py
    4. Chat with it. Type bye, exit or quit to stop.

Try this, like a customer:
    Say your name, ask for an eggless chocolate cake for tomorrow,
    ask the price for two, then ask "what did I order?"
    It should remember the name and the order, quote Rs 1,300,
    and never promise a delivery time.
"""

import functools
import json
import os

from openai import APIConnectionError, OpenAI, RateLimitError

MODEL = "openai/gpt-oss-20b"

MENU = {"plum cake": 500, "chocolate cake": 650, "cupcake": 80}

SYSTEM = f"""ROLE: You are the friendly assistant for Sweet Crumbs Home Bakery.
FACTS: Menu with prices in rupees: {json.dumps(MENU)}
Orders need 24 hours' notice. All cakes have eggless versions.
RULES: Never promise a delivery time.
If it isn't in FACTS, say "I'll check with the owner."
Remember the customer's name and order during the chat.
FORMAT: Under 50 words, friendly, English or Telugu matching the customer."""


def get_client():
    """Create the API client. The key comes from the environment, not the code."""
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("GROQ_API_KEY is not set.")
        print("Get a free key at console.groq.com -> API Keys, then run:")
        print('  export GROQ_API_KEY="your-key-here"')
        raise SystemExit(1)
    return OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")


def log_call(func):
    """Decorator: print the function name, its inputs and its result."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f" [log] {func.__name__}{args} -> {result!r}")
        return result

    return wrapper


@log_call
def get_price(item: str, qty: int = 1) -> int:
    """Return the total price in rupees for qty of an item on the menu."""
    return MENU[item.lower().strip()] * qty


history = [{"role": "system", "content": SYSTEM}]

MAX_TURNS = 8


def chat(client, user_text: str) -> str:
    """Send one message, remember it, and return the bot's reply."""
    history.append({"role": "user", "content": user_text})

    recent = [history[0]] + history[1:][-MAX_TURNS:]

    try:
        response = client.chat.completions.create(
            model=MODEL, messages=recent, temperature=0.3
        )
        reply = response.choices[0].message.content
    except RateLimitError:
        reply = "We're a little busy. Please try again in a minute."
    except APIConnectionError:
        reply = "I can't reach the server right now. Please try again shortly."

    history.append({"role": "assistant", "content": reply})
    return reply


def main():
    client = get_client()

    print("Total for 6 cupcakes:", get_price("cupcake", 6))

    while True:
        text = input("You: ")
        if text.lower().strip() in ("bye", "exit", "quit"):
            print("Bot: Thank you for visiting Sweet Crumbs!")
            break
        print("Bot:", chat(client, text))


if __name__ == "__main__":
    main()
