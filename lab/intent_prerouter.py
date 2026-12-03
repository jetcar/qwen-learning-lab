"""Deterministic pre-routing for unambiguous procedure requests."""

import hashlib
import re

from .intent import decide, parse_intent
from .intent_form import route

_PROCEDURE = re.compile(
    r"(?:\bкак\b|пошагов|\bшаг(?:и|ов)?\b|инструкц|порядок|"
    r"последовательност|проведи меня|научи|самостоятельно)", re.IGNORECASE)
_NON_PROCEDURE = re.compile(
    r"(?:\bкакой\b|\bкакие\b|\bесть ли\b|поддержива|ограничен|размер|формат|"
    r"почему|зачем|для чего|из-за чего|причин|сочини|придумай|"
    r"\bвыполни\b|\bзапусти\b|сделай .*за меня|отмени|отмена|больше не)", re.IGNORECASE)
_BLOCKING = re.compile(
    r"почему|зачем|для чего|из-за чего|причин|сочини|придумай|"
    r"\bвыполни\b|\bзапусти\b|сделай .*за меня|отмени|отмена|больше не",
    re.IGNORECASE,
)
_STRONG_PROCEDURE = re.compile(r"пошаг|\bшаг\w*|инструкц|порядок|последовательност", re.IGNORECASE)


def pre_route_form(text):
    """Return procedure only for explicit self-help wording, else ``None``."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    if _BLOCKING.search(text):
        return None
    if _NON_PROCEDURE.search(text) and not _STRONG_PROCEDURE.search(text):
        return None
    return "procedure" if _PROCEDURE.search(text) else None


def route_with_prerouter(text, transport):
    """Skip form-model classification only when lexical evidence is explicit."""
    if pre_route_form(text) != "procedure":
        return route(text, transport, form_variant="source")
    form = {"form": "procedure", "source_text": text,
            "source_sha256": hashlib.sha256(text.encode()).hexdigest()}
    intent, usage = parse_intent(text, transport, prompt_variant="structured_v3",
                                ground_source=True)
    return {"form": form, "intent": intent, "decision": decide(intent, text)}, usage
