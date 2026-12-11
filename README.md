# VaaniSetu voice support

VaaniSetu is a FastAPI and Gemini Live voice assistant for product questions, order tracking, cancellation and return requests. See [understand.md](understand.md) for setup, architecture, execution flow and file responsibilities.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.sample .env  # Only if .env does not already exist; add GEMINI_API_KEY
python -m vaanisetu.seed_data  # Once, only for a new empty database
python -m uvicorn vaanisetu.main:app --reload --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000, allow microphone access and click the microphone. The bundled datasets are examples. The seeder refuses to overwrite a nonempty database. This is a local demonstration and does not authenticate customers or send emails.

## Customer Support Tools

| Tool | Description |
|------|-------------|
| `search_products_by_name` | Fuzzy search products by name |
| `search_products_by_category` | Search by category with price filters |
| `get_product_details` | Get detailed product information |
| `check_product_availability` | Check stock availability |
| `get_product_faqs` | Get product-specific FAQs |
| `track_order` | Track order by Order ID |
| `get_customer_orders` | Get customer's recent orders |
| `get_order_details` | Get detailed order information |
| `cancel_order` | Cancel order (policy-aware) |
| `initiate_return` | Initiate product return (policy-aware) |
| `search_faqs` | Search across all FAQs |
| `get_all_categories` | List product categories |

## Example Queries

### Product Search
- "Show me laptops under $500"
- "I'm looking for running shoes"
- "Do you have any smartphones?"

### Product Information
- "Tell me about product P1001"
- "What's the price of the Dell laptop?"
- "Is this product in stock?"

### Order Tracking
- "Where is my order O0001?"
- "Track order O0050"
- "Show me my recent orders for customer C0001"

### Order Management
- "I want to cancel order O0001"
- "Can I return product P1001 from my order?"
- "What's your return policy?"

## Configuration Options

| Variable | Default | Description |
|----------|---------|-------------|
| `GEMINI_API_KEY` | (required) | Your Google Gemini API key |
| `GEMINI_LIVE_MODEL` | `gemini-2.5-flash-native-audio-preview-09-2025` | Gemini model |
| `GEMINI_LIVE_VOICE` | `Kore` | Voice preset |
| `GEMINI_LIVE_USE_CLIENT_VAD` | `false` | Use client-side voice detection |
