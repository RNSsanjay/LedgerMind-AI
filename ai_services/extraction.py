"""Parse structured JSON extractions from AI responses."""

import json
import re


def _strip_json_comments(text: str) -> str:
    return re.sub(r",\s*}", "}", text)


def parse_extraction(text: str) -> dict | None:
    if not text:
        return None

    candidates = []

    for match in re.finditer(r"```(?:json)?\s*([\s\S]*?)```", text, re.IGNORECASE):
        candidates.append(match.group(1).strip())

    brace_match = re.search(r"\{[\s\S]*\}", text)
    if brace_match:
        candidates.append(brace_match.group(0).strip())

    for raw in candidates:
        try:
            data = json.loads(_strip_json_comments(raw))
            if isinstance(data, dict):
                return data
        except json.JSONDecodeError:
            continue
    return None


def format_extraction_display(data: dict | None) -> str:
    if not data:
        return ""
    return json.dumps(data, indent=2, ensure_ascii=False)
