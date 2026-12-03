
# Agentic AI – Day 2: Sweet Crumbs Home Bakery Chatbot

## Project Overview

This project demonstrates an AI-powered customer support and order management chatbot built for **Sweet Crumbs Home Bakery** using Python, LangChain, and Groq LLM.

The chatbot helps customers check cake prices, bakery opening hours, place orders, and get answers to frequently asked questions.

## Technologies Used

- Python
- LangChain
- LangChain Groq
- Groq LLM (GPT-OSS-20B)
- Google Colab
- Google Sheets
- GSpread
- ChromaDB
- Pydantic

## Features

- **AI Chatbot:** Answers customer questions in a friendly way.
- **Price Checking:** Calculates cake prices based on quantity.
- **Opening Hours:** Provides bakery working hours.
- **Order Management:** Collects customer details and saves orders to Google Sheets.
- **Structured Output:** Extracts order details using Pydantic.
- **FAQ Search:** Uses ChromaDB to retrieve bakery policies and information.
- **Conversation Memory:** Remembers previous conversations using LangGraph memory.
- **Order Validation:** Checks required order details and quantities.

## Available Menu

| Item | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

## How It Works

1. Customer sends a message to the chatbot.
2. The AI understands the customer's request.
3. It uses appropriate tools to check prices, opening hours, or FAQs.
4. For orders, it collects customer details.
5. Confirmed orders are stored in Google Sheets.
6. ChromaDB retrieves relevant information for policy-related questions.

## Installation

Install the required libraries:

```python
!pip install -q langchain langchain-groq gspread chromadb
```

## API Configuration

Add your Groq API key to Google Colab Secrets with the name:

`GROQ_API_KEY`

The chatbot uses Google Colab authentication to access Google Sheets.

## Google Sheets Integration

Customer orders are automatically stored in a Google Spreadsheet named **Sweet Crumbs Orders**.

The sheet stores:

- Customer Name
- Cake Item
- Quantity
- Pickup Date
- Eggless Preference
- Total Price

## Example Questions

- Are you open on Sunday?
- What is the price of 2 chocolate cakes?
- Do you deliver?
- Does plum cake contain nuts?
- Can I pay using UPI?
- I want to order 2 eggless chocolate cakes.

## Learning Outcomes

- Understanding LangChain agents and tools.
- Working with Groq LLMs.
- Implementing structured output using Pydantic.
- Integrating Google Sheets with Python.
- Implementing semantic search using ChromaDB.
- Managing conversation history with LangGraph.
- Building a practical AI-powered chatbot.

## Conclusion

This project demonstrates how Agentic AI can be used to automate customer support, retrieve information, and manage bakery orders using LLMs, external tools, memory, and vector databases.
