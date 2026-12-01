import json
from pathlib import Path
from google import genai
from google.genai import types

DATA_FILE = Path(__file__).with_name("products.json")


def get_product_price(product_name: str) -> dict:
    """Look up a product's price, currency, and stock status from products.json."""
    with DATA_FILE.open("r", encoding="utf-8") as f:
        products = json.load(f)

    query = product_name.strip().lower()
    for item in products:
        name = str(item.get("name", "")).lower()
        if query == name or query in name:
            return {
                "found": True,
                "name": item.get("name"),
                "price": item.get("price"),
                "currency": item.get("currency", "USD"),
                "in_stock": item.get("in_stock"),
            }

    return {
        "found": False,
        "product_name": product_name,
        "message": "Product not found in local catalog.",
    }


def run_agent(prompt: str) -> str:
    client = genai.Client()

    print(f"[Step 1 - User Prompt]: {prompt}")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            tools=[get_product_price],
            system_instruction=(
                "You are a helpful product assistant. Always use the get_product_price "
                "tool to check prices and stock availability from the local catalog "
                "before answering. Never guess prices."
            ),
        ),
    )

    print("[Step 2 & 3 - Tool Selection & Local Execution]: Handled via get_product_price")
    print(f"[Step 4 - Final Response]: {response.text}")
    return response.text


if __name__ == "__main__":
    run_agent("How much does a Mechanical Keyboard cost and is it in stock?")
    run_agent("Is the USB-C Hub available and what is its price?")