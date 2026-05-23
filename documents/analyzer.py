"""Document analysis with Gemini multimodal + structured extraction."""

from ai_services.agents import run_agent
from ai_services.extraction import parse_extraction
from ai_services.providers import AIConfigurationError, AIProviderError, ask_gemini

from .file_reader import get_file_kind, read_text_file

DOCUMENT_TASK = """
Extract every important field from this business document.
Include: party names, dates, invoice/PO numbers, GSTIN, line items, all tax amounts, totals, payment terms.
For contracts list key clauses and obligations.
Flag any missing or inconsistent fields in anomalies.
"""


def analyze_document(doc) -> dict:
    """
    Run document_clerk agent on uploaded file.
    Returns dict with response, extractions, error (if any).
    """
    file_path = doc.file.path
    kind = get_file_kind(file_path)

    meta = (
        f"Title: {doc.title}\n"
        f"Declared type: {doc.get_doc_type_display()}\n"
        f"Description: {doc.description}\n"
        f"Filename: {doc.file.name}\n"
        f"File kind: {kind}\n"
    )

    try:
        if kind in ("pdf", "image"):
            system = (
                "You are LedgerMind Document Agent. Read the attached file carefully. "
                "Extract all visible fields. Output JSON first per schema, then summary."
            )
            from ai_services.agents import EXTRACTION_SCHEMAS, OUTPUT_RULES

            prompt = (
                f"{meta}\n{DOCUMENT_TASK}\n"
                f"{OUTPUT_RULES}\nSchema: {EXTRACTION_SCHEMAS['document_clerk']}"
            )
            text = ask_gemini(prompt, system=system, file_path=file_path)
            extractions = parse_extraction(text)
            return {
                "response": text,
                "extractions": extractions,
                "provider": "gemini",
                "error": None,
            }

        if kind == "text":
            body = read_text_file(file_path)
            result = run_agent(
                "document_clerk",
                DOCUMENT_TASK,
                context=f"{meta}\n\nDOCUMENT CONTENT:\n{body}",
            )
            return {**result, "error": None}

        result = run_agent(
            "document_clerk",
            DOCUMENT_TASK,
            context=meta,
        )
        return {**result, "error": None}

    except (AIConfigurationError, AIProviderError, ValueError) as e:
        return {
            "response": "",
            "extractions": None,
            "provider": "gemini",
            "error": str(e),
        }
