"""Read document files for AI analysis (text, PDF via Gemini, images via Gemini)."""

import mimetypes
from pathlib import Path


TEXT_EXTENSIONS = {".txt", ".csv", ".md", ".json", ".xml", ".html", ".htm", ".log"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp"}
PDF_EXTENSIONS = {".pdf"}


def get_file_kind(file_path: str) -> str:
    ext = Path(file_path).suffix.lower()
    if ext in TEXT_EXTENSIONS:
        return "text"
    if ext in IMAGE_EXTENSIONS:
        return "image"
    if ext in PDF_EXTENSIONS:
        return "pdf"
    mime, _ = mimetypes.guess_type(file_path)
    if mime and mime.startswith("image/"):
        return "image"
    if mime == "application/pdf":
        return "pdf"
    if mime and mime.startswith("text/"):
        return "text"
    return "unknown"


def read_text_file(file_path: str, max_chars: int = 12000) -> str:
    for encoding in ("utf-8", "latin-1", "cp1252"):
        try:
            with open(file_path, encoding=encoding) as f:
                content = f.read(max_chars)
            if len(content) >= max_chars:
                content += "\n...[truncated]"
            return content
        except (UnicodeDecodeError, OSError):
            continue
    return "[Could not read file as text]"
