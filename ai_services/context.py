"""Build live ERP context from the database for each AI agent."""

from decimal import Decimal

from django.db.models import Sum


def _money(val):
    if val is None:
        return "0.00"
    return f"{Decimal(val):,.2f}"


def accounting_context() -> str:
    from accounting.models import Account, JournalEntry

    accounts = list(
        Account.objects.values("code", "name", "account_type", "balance")[:40]
    )
    entries = list(
        JournalEntry.objects.select_related("account")
        .order_by("-entry_date")[:15]
        .values(
            "entry_date",
            "account__code",
            "entry_type",
            "amount",
            "description",
        )
    )
    return (
        "=== ACCOUNTING DATA ===\n"
        f"Accounts ({len(accounts)}):\n{accounts}\n\n"
        f"Recent journal entries:\n{entries}"
    )


def banking_context() -> str:
    from banking.models import BankAccount, BankTransaction

    accounts = list(
        BankAccount.objects.values("bank_name", "account_number", "balance", "is_active")
    )
    unreconciled = BankTransaction.objects.filter(reconciled=False).count()
    transactions = list(
        BankTransaction.objects.select_related("account")
        .order_by("-tx_date")[:20]
        .values("tx_date", "account__bank_name", "tx_type", "amount", "description", "reconciled")
    )
    return (
        "=== BANKING DATA ===\n"
        f"Bank accounts:\n{accounts}\n\n"
        f"Unreconciled transactions: {unreconciled}\n\n"
        f"Recent transactions:\n{transactions}"
    )


def gst_context() -> str:
    from gst.models import GSTInvoice

    totals = GSTInvoice.objects.aggregate(
        taxable=Sum("taxable_value"),
        cgst=Sum("cgst"),
        sgst=Sum("sgst"),
        igst=Sum("igst"),
        total=Sum("total_amount"),
    )
    invoices = list(
        GSTInvoice.objects.order_by("-invoice_date")[:20].values(
            "invoice_number",
            "invoice_type",
            "party_name",
            "party_gstin",
            "invoice_date",
            "taxable_value",
            "cgst",
            "sgst",
            "igst",
            "total_amount",
            "hsn_sac",
            "filed_in_return",
        )
    )
    unfiled = GSTInvoice.objects.filter(filed_in_return=False).count()
    return (
        "=== GST DATA ===\n"
        f"Totals: taxable={_money(totals['taxable'])}, cgst={_money(totals['cgst'])}, "
        f"sgst={_money(totals['sgst'])}, igst={_money(totals['igst'])}, "
        f"total={_money(totals['total'])}\n"
        f"Invoices not filed in return: {unfiled}\n\n"
        f"Recent invoices:\n{invoices}"
    )


def inventory_context() -> str:
    from inventory.models import Product, StockMovement

    products = list(
        Product.objects.values(
            "sku", "name", "quantity_on_hand", "reorder_level", "unit_cost", "unit"
        )
    )
    low_stock = [
        p for p in products
        if Decimal(str(p["quantity_on_hand"])) <= Decimal(str(p["reorder_level"]))
    ]
    movements = list(
        StockMovement.objects.select_related("product")
        .order_by("-movement_date")[:15]
        .values("movement_date", "product__sku", "movement_type", "quantity", "notes")
    )
    return (
        "=== INVENTORY DATA ===\n"
        f"Products:\n{products}\n\n"
        f"Low stock (at/below reorder):\n{low_stock}\n\n"
        f"Recent movements:\n{movements}"
    )


def scrap_context() -> str:
    from scrap.models import ScrapDeal, ScrapGrade

    grades = list(
        ScrapGrade.objects.values(
            "code", "material", "buy_price_per_kg", "sell_price_per_kg"
        )
    )
    deals = list(
        ScrapDeal.objects.select_related("grade")
        .order_by("-deal_date")[:20]
        .values(
            "deal_date",
            "deal_type",
            "grade__code",
            "party_name",
            "weight_kg",
            "rate_per_kg",
            "total_amount",
        )
    )
    deal_total = ScrapDeal.objects.aggregate(t=Sum("total_amount"))["t"]
    return (
        "=== SCRAP TRADING DATA ===\n"
        f"Grades:\n{grades}\n\n"
        f"Total deal value: ₹{_money(deal_total)}\n\n"
        f"Recent deals:\n{deals}"
    )


def documents_context() -> str:
    from documents.models import BusinessDocument

    docs = list(
        BusinessDocument.objects.order_by("-uploaded_at")[:15].values(
            "title", "doc_type", "description", "uploaded_at", "ai_summary"
        )
    )
    return f"=== DOCUMENTS METADATA ===\nRecent documents:\n{docs}"


def workflow_context(workflow_id: str) -> str:
    parts = [
        accounting_context(),
        banking_context(),
        gst_context(),
        inventory_context(),
        scrap_context(),
    ]
    if workflow_id == "invoice_processing":
        parts.append(documents_context())
    return "\n\n".join(parts)


AGENT_CONTEXT_BUILDERS = {
    "accountant": accounting_context,
    "banker": banking_context,
    "gst_officer": gst_context,
    "inventory_manager": inventory_context,
    "scrap_trader": scrap_context,
    "document_clerk": documents_context,
}


def build_agent_context(agent_id: str, extra: str = "") -> str:
    builder = AGENT_CONTEXT_BUILDERS.get(agent_id)
    base = builder() if builder else ""
    if extra:
        return f"{base}\n\n=== ADDITIONAL CONTEXT ===\n{extra}"
    return base
