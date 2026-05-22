"""Specialized AI agents with live ERP context and structured extractions."""

from .context import build_agent_context
from .extraction import parse_extraction
from .providers import AIConfigurationError, AIProviderError, ask_gemini, ask_groq

EXTRACTION_SCHEMAS = {
    "accountant": {
        "trial_balance_ok": "boolean",
        "total_debits": "number",
        "total_credits": "number",
        "imbalances": ["list of issues"],
        "suggested_journal_entries": ["account, type, amount, description"],
        "insights": ["key findings"],
    },
    "banker": {
        "total_balance": "number",
        "unreconciled_count": "number",
        "duplicate_risks": ["list"],
        "unmatched_transactions": ["list"],
        "cash_flow_summary": "string",
        "recommendations": ["list"],
    },
    "gst_officer": {
        "total_taxable": "number",
        "total_cgst": "number",
        "total_sgst": "number",
        "total_igst": "number",
        "unfiled_invoices": "number",
        "itc_notes": ["list"],
        "compliance_flags": ["list"],
        "filing_readiness": "ready|needs_review|not_ready",
    },
    "inventory_manager": {
        "low_stock_items": [{"sku": "", "name": "", "qty": 0, "reorder_level": 0}],
        "reorder_suggestions": [{"sku": "", "suggested_qty": 0}],
        "valuation_notes": "string",
        "insights": ["list"],
    },
    "scrap_trader": {
        "grades": [{"code": "", "buy_price": 0, "sell_price": 0, "margin_pct": 0}],
        "recent_deal_summary": "string",
        "price_recommendations": ["list"],
        "risk_factors": ["list"],
    },
    "document_clerk": {
        "document_type": "invoice|purchase_order|contract|receipt|other",
        "vendor_or_party": "string",
        "invoice_number": "string",
        "invoice_date": "YYYY-MM-DD or empty",
        "gstin": "string",
        "line_items": [{"description": "", "qty": 0, "rate": 0, "amount": 0}],
        "taxable_amount": "number",
        "cgst": "number",
        "sgst": "number",
        "igst": "number",
        "total_amount": "number",
        "currency": "INR",
        "payment_terms": "string",
        "key_clauses": ["for contracts"],
        "anomalies": ["list"],
    },
}

AGENT_PROMPTS = {
    "accountant": "LedgerMind Accountant Agent. Analyze ledger data, detect imbalances, suggest journal entries.",
    "banker": "LedgerMind Banking Agent. Reconcile transactions, detect duplicates, summarize cash flow.",
    "gst_officer": "LedgerMind GST Agent. Summarize GST position, ITC, filing readiness. No legal advice.",
    "inventory_manager": "LedgerMind Inventory Agent. Stock levels, reorder points, valuation notes.",
    "scrap_trader": "LedgerMind Scrap Trading Agent. Grade pricing, margins, deal insights.",
    "document_clerk": "LedgerMind Document Agent. Extract ALL key fields from the document content accurately.",
}

AGENT_PROVIDER = {
    "accountant": "gemini",
    "banker": "groq",
    "gst_officer": "gemini",
    "inventory_manager": "groq",
    "scrap_trader": "gemini",
    "document_clerk": "gemini",
}

OUTPUT_RULES = """
RESPONSE FORMAT (required):
1) First output a fenced JSON block ```json ... ``` matching the extraction schema exactly.
   Use numbers without currency symbols. Use empty strings or [] when unknown.
2) Then a short markdown summary (3-6 bullets) for the business user.
Base answers ONLY on the provided ERP/document data. Do not invent records.
"""


def _build_prompt(agent_id: str, user_message: str, context: str) -> tuple[str, str]:
    schema = EXTRACTION_SCHEMAS.get(agent_id, {})
    system = f"{AGENT_PROMPTS[agent_id]}\n{OUTPUT_RULES}\nExtraction schema: {schema}"
    erp_context = build_agent_context(agent_id, extra=context)
    prompt = (
        f"{erp_context}\n\n"
        f"USER REQUEST:\n{user_message}\n\n"
        "Produce the JSON extraction block first, then the summary."
    )
    return system, prompt


def run_agent(
    agent_id: str,
    user_message: str,
    context: str = "",
    file_path: str | None = None,
) -> dict:
    if agent_id not in AGENT_PROMPTS:
        raise ValueError(f"Unknown agent: {agent_id}")

    system, prompt = _build_prompt(agent_id, user_message, context)
    provider = AGENT_PROVIDER[agent_id]

    used_provider = provider
    try:
        if provider == "gemini":
            text = ask_gemini(prompt, system=system, file_path=file_path)
        else:
            if file_path:
                from documents.file_reader import get_file_kind, read_text_file

                kind = get_file_kind(file_path)
                if kind == "text":
                    prompt = (
                        f"DOCUMENT TEXT:\n{read_text_file(file_path)}\n\n{prompt}"
                    )
                else:
                    prompt = (
                        f"[Binary file at {file_path}; use metadata in context.]\n\n"
                        f"{prompt}"
                    )
            text = ask_groq(prompt, system=system)
    except AIProviderError:
        if provider == "gemini":
            used_provider = "groq"
            text = ask_groq(
                prompt + "\n\n[Note: Gemini unavailable; answering via Groq backup.]",
                system=system,
            )
        else:
            raise
    except AIConfigurationError:
        raise

    extractions = parse_extraction(text)
    return {
        "agent": agent_id,
        "provider": used_provider,
        "response": text,
        "extractions": extractions,
    }
