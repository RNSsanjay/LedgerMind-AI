# LedgerMind-AI

LedgerMind is an AI-powered ERP and finance automation platform for accounting, banking, GST, inventory, scrap trading, and business documents — using intelligent AI agents and automated workflows.

**Stack:** Django (backend), HTML / CSS / JavaScript (frontend), **MongoDB Atlas** (database)  
**AI:** Google **Gemini** and **Groq** only — no local models (no Ollama, LM Studio, etc.)

## Features

| Module | Capabilities |
|--------|----------------|
| **Accounting** | Chart of accounts, journal entries |
| **Banking** | Bank accounts, transactions, reconciliation flags |
| **GST** | Sales/purchase invoices, CGST/SGST/IGST |
| **Inventory** | Products, stock in/out, reorder alerts |
| **Scrap Trading** | Grades, buy/sell rates, deals |
| **Documents** | Upload & Gemini-powered analysis |
| **AI Hub** | Chat, specialized agents, automated workflows |

### AI routing

- **Gemini** — documents, GST, scrap, accounting, complex analysis
- **Groq** — fast chat, banking, inventory workflows

## Quick start

### 1. Prerequisites

- Python 3.12+
- MongoDB Atlas cluster ([MongoDB Cloud](https://www.mongodb.com/cloud/atlas))
- API keys: [Google AI Studio](https://aistudio.google.com/apikey) (Gemini), [Groq Console](https://console.groq.com/)

### 2. Setup

```powershell
cd "d:\Anvil Projects\LedgerMind-AI"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` and set:

```env
GEMINI_API_KEY=your-gemini-key
GROQ_API_KEY=your-groq-key
SECRET_KEY=your-django-secret
MONGODB_URI=mongodb+srv://USER:PASSWORD@cluster.mongodb.net/?retryWrites=true&w=majority
MONGODB_DB_NAME=ledgermind
```

### 3. MongoDB & admin

```powershell
python manage.py check_mongodb   # verify Atlas connection
python manage.py migrate         # create collections on MongoDB
python manage.py createsuperuser
python manage.py runserver
```

Data is stored in **MongoDB Atlas** (database name from `MONGODB_DB_NAME`, default `ledgermind`). SQLite is no longer used.

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) — register a user or use the admin at `/admin/`.

## Project structure

```
ledgermind/          # Django project settings + MongoDB config
mongo_migrations/    # Django contrib migrations for MongoDB
core/                # Dashboard, auth
ai_services/         # Gemini + Groq providers, agents, workflows
accounting/          # Accounts & journals
banking/             # Bank accounts & transactions
gst/                 # GST invoices
inventory/           # Products & stock movements
scrap/               # Scrap grades & deals
documents/           # File uploads & AI summary
static/              # CSS & JavaScript
templates/           # HTML templates
```

## API endpoints (authenticated)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/ai/api/chat/` | POST | General chat (`prompt`, `module`, `provider`) |
| `/ai/api/agent/` | POST | Run agent (`agent_id`, `message`) |
| `/ai/api/workflow/` | POST | Run workflow (`workflow_id`, `business_data`) |

## Agents

- `accountant`, `banker`, `gst_officer`, `inventory_manager`, `scrap_trader`, `document_clerk`

## Workflows

- `month_end_close`, `invoice_processing`, `bank_reconciliation`, `inventory_reorder`, `scrap_price_update`

## License

MIT — use and modify freely for your business.
