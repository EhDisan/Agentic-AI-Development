# Quest 1: First Tool-Using AI

A Python tool-use workflow where an AI assistant looks up product pricing and stock availability from a local JSON file (`products.json`) instead of guessing.

## Project Structure
- `products.json` — Local product catalog containing item names, prices, currency, and stock status.
- `agent.py` — Python script demonstrating the step-by-step tool-use loop.
- `README.md` — Step-by-step explanation of how the tool-use loop works.

## How the Tool-Use Loop Works
1. **User Prompt:** The user asks a question about a product (for example, its price or stock status).
2. **Tool Selection:** The model/decision step identifies that a local lookup is needed and selects `get_product_price` with the extracted `product_name` argument.
3. **Tool Execution:** `agent.py` runs `get_product_price(product_name)`, reads `products.json`, and returns structured data (`price`, `currency`, `in_stock`).
4. **Final Response:** The tool result is passed back to form a clear, plain-language answer for the user.

## How to Run
```bash
python tool-using-ai/agent.py
