"""Automated workflows with live ERP data and structured output."""

from .context import workflow_context
from .providers import ask_gemini, ask_groq

WORKFLOWS = {
    "month_end_close": {
        "name": "Month-End Close",
        "description": "Review ledgers, bank balances, and GST summary for period close.",
        "provider": "gemini",
        "steps": [
            "Summarize trial balance status",
            "List unreconciled bank items",
            "Highlight GST return readiness",
            "Suggest closing journal entries",
        ],
    },
    "invoice_processing": {
        "name": "Invoice Processing",
        "description": "Classify and extract data from uploaded invoices.",
        "provider": "gemini",
        "steps": [
            "Detect document type",
            "Extract vendor, date, line items, GST",
            "Suggest ledger accounts",
            "Flag anomalies",
        ],
    },
    "bank_reconciliation": {
        "name": "Bank Reconciliation",
        "description": "Match bank statement lines with book entries.",
        "provider": "groq",
        "steps": [
            "Pair transactions by amount and date",
            "List unmatched items",
            "Suggest adjustment entries",
        ],
    },
    "inventory_reorder": {
        "name": "Inventory Reorder",
        "description": "Identify SKUs below reorder level.",
        "provider": "groq",
        "steps": [
            "List low-stock items",
            "Estimate reorder quantities",
            "Draft purchase suggestions",
        ],
    },
    "scrap_price_update": {
        "name": "Scrap Price Update",
        "description": "Refresh scrap grades and margin guidance.",
        "provider": "gemini",
        "steps": [
            "Review recent deals by grade",
            "Suggest buy/sell price bands",
            "Note market risk factors",
        ],
    },
}

WORKFLOW_JSON_SCHEMA = {
    "workflow": "string",
    "steps_completed": [{"step": "", "findings": [], "status": "ok|warning|error"}],
    "key_extractions": {},
    "action_items": ["list"],
}


def run_workflow(
    workflow_id: str,
    business_data: str,
    use_live_data: bool = True,
) -> dict:
    if workflow_id not in WORKFLOWS:
        raise ValueError(f"Unknown workflow: {workflow_id}")

    wf = WORKFLOWS[workflow_id]
    steps_text = "\n".join(f"- {s}" for s in wf["steps"])
    erp_data = workflow_context(workflow_id) if use_live_data else ""

    prompt = (
        f"Run workflow: {wf['name']}\n\n"
        f"LIVE ERP DATA:\n{erp_data}\n\n"
        f"ADDITIONAL INPUT:\n{business_data}\n\n"
        f"Steps:\n{steps_text}\n\n"
        f"Output ```json``` first with schema: {WORKFLOW_JSON_SCHEMA}\n"
        "Then markdown sections per step."
    )
    system = "You are LedgerMind workflow automation. Use only provided data."

    if wf["provider"] == "gemini":
        result = ask_gemini(prompt, system=system)
    else:
        result = ask_groq(prompt, system=system)

    return {
        "workflow_id": workflow_id,
        "name": wf["name"],
        "provider": wf["provider"],
        "result": result,
    }
