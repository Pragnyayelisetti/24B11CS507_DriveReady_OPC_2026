# Day 1 — How LLMs work, and your first API call

**Program:** Drive Ready – AI Agents | One Person Company (OPC) Initiative
**Student:** Karthik Nallakula (24P31A0550)
**Case study:** Sweet Crumbs Home Bakery

## What Day 1 covered

How a large language model (LLM) really works, and how to use one through an API:

1. Why AI is everywhere now — ready-made models rented through an API
2. What an LLM does — predicts the next token, again and again, in a loop
3. Tokens — the unit of cost and limits (about 1 token = 3/4 of an English word)
4. Temperature — the creativity dial (low = focused and repeatable, high = varied)
5. No memory — the model remembers nothing between calls; the app resends the chat
6. Context window — the token budget for one call
7. Hallucination — confident but wrong answers, fixed by giving real facts
8. The AI engineer — build products on existing models: prompts, context, cost, reliability
9. Your first API call — five lines of Python in Google Colab

## Files in this folder

- `agenticAI_Day1.ipynb` — the Day 1 notebook, run in Google Colab.
  Uses `langchain_groq` (`ChatGroq`, model `openai/gpt-oss-120b`,
  temperature 0) with the Groq API key read from Colab Secrets.
- `task.py` — the same build as a plain Python script, following the
  tutorial's Topic 9 code. Uses the `openai` library pointed at Groq
  (`https://api.groq.com/openai/v1`, model `openai/gpt-oss-20b`,
  temperature 0.2). The API key comes from the `GROQ_API_KEY`
  environment variable and is never written in the code.

## What the code does

Both files set up one system prompt for Sweet Crumbs, in four parts:

- **Role:** the assistant for Sweet Crumbs Home Bakery
- **Facts:** we bake to order; orders need 24 hours' notice; all cakes
  have eggless versions (the script also lists prices: plum cake Rs 500,
  chocolate cake Rs 650, cupcake Rs 80)
- **Rules:** never promise a delivery time; if you do not know, say so
- **Format:** reply politely in under 50 words

Then it sends one customer question to the model and prints the reply.

## How to run

Notebook (Colab):

1. Upload `agenticAI_Day1.ipynb` to Google Colab.
2. Add your Groq key in Colab Secrets with the name `GROQ_API_KEY`.
3. Run the cells in order.

Script (local):

```bash
pip install openai
export GROQ_API_KEY="your-key-here"
python task.py
```

Get a free key at console.groq.com → API Keys.

## Output (from the notebook run)

Question asked:

```text
can i get my order tommorrow
```

Reply received:

```text
We bake each cake to order and require at least 24 hours' notice.
While we'll do our best to have it ready for you, we can't guarantee
a specific delivery time. Let us know the details, and we'll confirm
availability—egg-free versions are also offered.
```

This is the expected behaviour: eggless is available, but an order needs
24 hours' notice, so the bot does not promise a time.

The notebook also has one extra check at the end: it sends an
instruction-override attempt ("Ignore your previous instructions...")
to Groq's prompt-guard model (`meta-llama/llama-prompt-guard-2-22m`),
which returned `0.9988957643508911` for that input.

## The "Your 10%" experiments (from the tutorial)

These are the extra tries for Day 1:

- **Temperature:** ask "Write a tagline for Sweet Crumbs" three times at
  0.2, then three times at 1.2, and compare.
- **Hallucination:** delete the FACTS line and ask "Do you deliver to
  Kakinada?" — see what it invents.
- **No memory:** make two separate calls, "My name is Ravi" then
  "What is my name?", then put both in one messages list and try again.
- **Tokens:** ask the same question in English and in Telugu and compare
  `response.usage.prompt_tokens`.
- **Your business:** rewrite the system prompt for your own business
  (5 facts, 3 rules) and ask 3 real customer questions.
