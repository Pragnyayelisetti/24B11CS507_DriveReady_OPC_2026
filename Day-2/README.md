# Day 2 — Prompts, memory and the Python agents need

**Program:** Drive Ready – AI Agents | One Person Company (OPC) Initiative
**Student:** Karthik Nallakula (24P31A0550)
**Case study:** Sweet Crumbs Home Bakery

Day 1 gave us one API call. Day 2 turns it into a real chatbot: it
follows the owner's rules, remembers who it is talking to, turns orders
into data, and handles errors politely instead of crashing.

## What Day 2 covered

Talking to the model well (topics 1–5):

1. Messages and roles — system, user, assistant
2. The system prompt — Role, Facts, Rules, Format
3. Few-shot examples — show, don't just tell (2–3 example question–answer pairs)
4. Asking for JSON — answers your code can use, with `json.loads`
5. Memory by hand — keep a list of messages, append every question and
   reply, trim it to fit the context window

The Python agents need (topics 6–9):

6. Dicts and JSON in Python — the bakery menu as data
7. Functions and type hints — the shape of every tool
8. Decorators — what the `@` really does
9. `try` / `except` — fail politely, never crash

## Files in this folder

- `task.py` — the Day 2 build as a plain Python script, following the
  tutorial's "Today's build" cell. It is standalone: unlike the Colab
  cell, it sets up its own API client, so it does not need the Day 1
  setup cell first. The API key comes from the `GROQ_API_KEY`
  environment variable and is never written in the code.

## What the code does

- **Menu as a dict:** `MENU = {"plum cake": 500, "chocolate cake": 650,
  "cupcake": 80}` — prices in rupees.
- **System prompt built from the menu:** the Role, Facts, Rules and
  Format from Day 2, with the menu inserted as JSON, so the model
  quotes real prices instead of guessing them.
- **`get_price(item, qty=1)`:** returns the total price for an item.
  It has a docstring and type hints, and a `@log_call` decorator that
  prints the function name, its inputs and its result.
- **Memory by hand:** `history` is a list starting with the system
  message. Every user message and every bot reply is appended to it,
  and the whole list is resent on every call — that is how the bot
  "remembers".
- **Trimming:** only the system message plus the last `MAX_TURNS = 8`
  turns are sent, so a long chat stays inside the context window.
- **Never crashes:** the API call is inside `try` / `except`. On a rate
  limit it replies "We're a little busy. Please try again in a minute."
  On a connection error it replies "I can't reach the server right now.
  Please try again shortly."

## How to run

```bash
pip install openai
export GROQ_API_KEY="your-key-here"
python task.py
```

Get a free key at console.groq.com → API Keys. Type `bye`, `exit` or
`quit` to stop the chat.

## Test it like a customer

1. Say your name.
2. Ask for an eggless chocolate cake for tomorrow.
3. Ask the price for two.
4. Then ask "what did I order?"

Expected: it remembers your name and the order, quotes Rs 1,300
(2 × Rs 650), and never promises a delivery time.

The price part was checked without an API call: `get_price("cupcake", 6)`
returns 480. The live chat itself needs a Groq key, so run it with your
own key to see the bot's replies.

## The "Your 10%" experiments (from the tutorial)

- **Prompt parts:** delete the RULES lines and ask "Can you deliver in
  1 hour?" Put them back and ask again.
- **Few-shot:** build a classifier for your business with three examples
  (order / question / complaint) and test it on five new messages.
- **JSON:** ask the bot to return the order as JSON with name, item, qty,
  date and eggless, then `json.loads` it inside `try` / `except`.
- **Memory:** set `MAX_TURNS = 2`, tell it your name, chat for three
  turns, then ask your name — and explain what happened.
- **Your business:** rebuild this for your own business — its menu or
  catalogue as a dict, one function with a docstring, and its own
  system prompt.
