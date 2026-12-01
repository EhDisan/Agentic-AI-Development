import json
from pathlib import Path


def get_product_price(product_name: str) -> dict:
    """Look up a product's price and stock status from local products.json."""
    products_path = Path(__file__).with_name("products.json")
    with products_path.open("r", encoding="utf-8") as file:
        products = json.load(file)

    for item in products:
        if item["name"].lower() == product_name.strip().lower():
            return {
                "found": True,
                "name": item["name"],
                "price": item["price"],
                "currency": item["currency"],
                "in_stock": item["in_stock"],
            }

    return {"found": False, "name": product_name, "error": "Product not found"}


def decide_tool_call(user_prompt: str) -> dict | None:
    """Simulate the model deciding whether to call get_product_price."""
    catalog = ["Wireless Mouse", "Mechanical Keyboard", "USB-C Hub", "Noise Cancelling Headphones"]
    prompt_lower = user_prompt.lower()

    for product in catalog:
        if product.lower() in prompt_lower:
            return {
                "tool_name": "get_product_price",
                "arguments": {"product_name": product},
            }
    return None


def format_final_response(user_prompt: str, tool_result: dict) -> str:
    """Generate the final user-facing answer after receiving tool output."""
    if not tool_result.get("found"):
        return f"Sorry, I couldn't find '{tool_result['name']}' in the local product catalog."

    availability = "in stock" if tool_result["in_stock"] else "currently out of stock"
    return (
        f"The price of {tool_result['name']} is "
        f"{tool_result['currency']} {tool_result['price']:.2f}, and it is {availability}."
    )


def run_tool_use_agent(user_prompt: str) -> str:
    """Execute the full tool-use loop step by step."""
    print(f"[Step 1 - User Prompt] {user_prompt}")

    tool_call = decide_tool_call(user_prompt)
    if not tool_call:
        return "No tool needed. How can I help you with our products?"

    print(f"[Step 2 - Model Tool Call] Calling '{tool_call['tool_name']}' with {tool_call['arguments']}")
    tool_output = get_product_price(**tool_call["arguments"])

    print(f"[Step 3 - Tool Execution Result] {tool_output}")
    final_answer = format_final_response(user_prompt, tool_output)

    print(f"[Step 4 - Final Model Response] {final_answer}\n")
    return final_answer


if __name__ == "__main__":
    run_tool_use_agent("How much does a Mechanical Keyboard cost?")
    run_tool_use_agent("Is the USB-C Hub available and what is its price?")
