"""Cloud AI providers only: Google Gemini and Groq."""

import logging
from pathlib import Path

from django.conf import settings

logger = logging.getLogger(__name__)


class AIConfigurationError(Exception):
    pass


class AIProviderError(Exception):
    pass


def _require_key(key: str, provider: str) -> str:
    if not key:
        raise AIConfigurationError(
            f"{provider} API key is not set. Add it to your .env file."
        )
    return key


def _extract_gemini_text(response) -> str:
    if not response.candidates:
        raise AIProviderError("Gemini returned no candidates (content may be blocked).")
    parts = []
    for part in response.candidates[0].content.parts:
        if hasattr(part, "text") and part.text:
            parts.append(part.text)
    if not parts:
        raise AIProviderError("Gemini returned an empty response.")
    return "\n".join(parts).strip()


GEMINI_FALLBACK_MODELS = (
    "gemini-2.5-flash",
    "gemini-flash-latest",
    "gemini-2.5-flash-lite",
    "gemini-2.0-flash",
)


def _gemini_models_to_try():
    primary = settings.GEMINI_MODEL
    seen = set()
    for name in (primary, *GEMINI_FALLBACK_MODELS):
        if name and name not in seen:
            seen.add(name)
            yield name


def ask_gemini(prompt: str, system: str = "", file_path: str | None = None) -> str:
    import google.generativeai as genai

    api_key = _require_key(settings.GEMINI_API_KEY, "Gemini")
    genai.configure(api_key=api_key)

    last_error = None
    for model_name in _gemini_models_to_try():
        model = genai.GenerativeModel(
            model_name,
            system_instruction=system or None,
        )
        try:
            if file_path and Path(file_path).exists():
                uploaded = genai.upload_file(file_path)
                response = model.generate_content([uploaded, prompt])
            else:
                response = model.generate_content(prompt)
            return _extract_gemini_text(response)
        except Exception as e:
            last_error = e
            err = str(e).lower()
            if "quota" in err or "429" in err or "404" in err or "not found" in err:
                logger.warning("Gemini model %s failed, trying next: %s", model_name, e)
                continue
            logger.exception("Gemini API error on %s", model_name)
            raise AIProviderError(f"Gemini error: {e}") from e

    logger.exception("All Gemini models failed")
    raise AIProviderError(f"Gemini error (all models): {last_error}") from last_error


def ask_groq(prompt: str, system: str = "") -> str:
    from groq import Groq

    api_key = _require_key(settings.GROQ_API_KEY, "Groq")
    client = Groq(api_key=api_key)
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    try:
        completion = client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=messages,
            temperature=0.2,
            max_tokens=4096,
        )
        text = completion.choices[0].message.content
        if not text:
            raise AIProviderError("Groq returned an empty response.")
        return text.strip()
    except Exception as e:
        logger.exception("Groq API error")
        raise AIProviderError(f"Groq error: {e}") from e


def route_prompt(prompt: str, module: str = "general", prefer: str = "auto") -> dict:
    system = (
        "You are LedgerMind AI, an ERP and finance automation assistant for Indian businesses. "
        "Use INR and Indian tax context. Be accurate and actionable."
    )
    gemini_modules = {"documents", "gst", "scrap", "accounting"}
    use_gemini = prefer == "gemini" or (
        prefer == "auto" and module in gemini_modules
    )

    if use_gemini:
        provider = "gemini"
        text = ask_gemini(prompt, system=system)
    else:
        provider = "groq"
        text = ask_groq(prompt, system=system)

    return {"provider": provider, "text": text, "module": module}
