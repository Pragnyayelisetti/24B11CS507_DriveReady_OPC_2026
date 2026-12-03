!pip install -q langchain langchain-groq

from google.colab import userdata
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

key = userdata.get("GROQ_API_KEY")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    groq_api_key=key,
    temperature=0.3
)

print("Groq connection setup completed!")

SYSTEM = """
ROLE:
You are the friendly customer support assistant
for Sweet Crumbs Home Bakery.

BUSINESS FACTS:
1. Business name: Sweet Crumbs Home Bakery.
2. Plum cake costs ₹500.
3. Chocolate cake costs ₹650 and cupcakes cost ₹80 each.
4. Eggless cake options are available.
5. All orders require at least 24 hours' advance notice.

RULES:
1. Be polite and concise. Keep replies under 50 words.
2. Never invent products, prices, discounts or business policies.
3. Never promise unconfirmed delivery times.
4. When a customer asks for the price of multiple items,
   calculate the total using the listed menu prices.
   If information is unavailable, say:
   "I'll check with the owner."
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder("history"),
    ("human", "{question}")
])

chain = prompt | llm | StrOutputParser()

history = []

def ask(question: str) -> str:
    answer = chain.invoke({
        "history": history,
        "question": question
    })

    history.extend([
        ("human", question),
        ("ai", answer)
    ])

    return answer

print (ask("Do you make eggless cakes?"))

print(ask("Do you make eggless cakes?"))

print(ask("Can I order a cake for today evening?"))

print(ask("Can you guarantee delivery at 5 PM?"))


import csv

def run_tests(path="/content/tests.csv"):
    with open(path, "r", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    passed = 0

    for row in rows:
        answer = chain.invoke({
            "history": [],
            "question": row["question"]
        })

        expected = row["must_include"].lower()
        success = expected in answer.lower()

        if success:
            passed += 1

        print(
            "PASS" if success else "FAIL",
            "|",
            row["question"],
            "->",
            answer[:100]
        )

    percentage = passed / len(rows) * 100

    print(f"\n{passed}/{len(rows)} passed ({percentage:.0f}%)")

    return passed, percentage

baseline_result = run_tests()

temperature_result_1 = run_tests()

temperature_result_2 = run_tests()

print("Temperature 1.0 - Run 1:", temperature_result_1[1], "%")
print("Temperature 1.0 - Run 2:", temperature_result_2[1], "%")

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder("history"),
    ("human", "{question}")
])

chain = prompt | llm | StrOutputParser()

improved_result = run_tests()

print("Before improvement:", baseline_result[1], "%")
print("After improvement:", improved_result[1], "%")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    groq_api_key=key,
    temperature=1.0
)

chain = prompt | llm | StrOutputParser()

temperature_result_1 = run_tests()

temperature_result_2 = run_tests()

print("Temperature 1.0 - Run 1:", temperature_result_1[1], "%")
print("Temperature 1.0 - Run 2:", temperature_result_2[1], "%")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    groq_api_key=key,
    temperature=0.3
)

chain = prompt | llm | StrOutputParser()

MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

def get_price(item: str, quantity: int = 1) -> int:
    """Return the total price of a bakery item."""

    item = item.lower().strip()

    if item not in MENU:
        raise ValueError("Item not found in menu.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return MENU[item] * quantity

print(get_price("plum cake"))
print(get_price("cupcake", 9))
print(get_price("chocolate cake", 4))

def check_order_availability(hours_until_order: int) -> bool:
    """Check whether an order meets the 24-hour advance notice requirement."""

    return hours_until_order >= 24

print(check_order_availability(4))
print(check_order_availability(42))
print(check_order_availability(50))
