"""Deterministic catalog-ready routing from literal source spans.

This boundary deliberately uses no model output. It recognizes only literal
product, version, and export-operation spans plus an explicit set of blocking
cues, and otherwise abstains.
"""
import re

from .intent import CATALOG
from .intent_request_gate import has_request_signal

PRODUCT = re.compile(r"exampleapp", flags=re.IGNORECASE)
VERSION = re.compile(
    r"(?:exampleapp\s*(?:версии|версия)?\s*|версии\s*|версия\s*|v)(\d+)",
    flags=re.IGNORECASE,
)
OPERATION = re.compile(r"\bэкспорт", flags=re.IGNORECASE)
OTHER_OPERATION = re.compile(r"\bвыгруз", flags=re.IGNORECASE)

# Approved inflected forms only; the bare `\bотмен\b` cue missed `Отмени`.
CANCELLATION_FORMS = (
    "отмените", "отменить", "отменил", "отменила", "отменили",
    "отменяете", "отменяют", "отменяет", "отменяем", "отменял", "отменяла",
    "отменяли", "отменяю", "отменяешь", "отменяя", "отменяющий",
    "отменена", "отменено", "отменены", "отменён", "отмене", "отменой",
    "отмени", "отменю", "отменит", "отменят", "отмена", "отмены", "отмену",
)
CANCELLATION = re.compile(r"\b(?:" + "|".join(CANCELLATION_FORMS) + r")\b", re.I)

BLOCKERS = (
    (re.compile(r"\b(придумай|сочини|стих|сказк|рассказ|слоган|шутк|анекдот)", re.I), "creative"),
    (re.compile(r"\b(выполни|запусти|пришли|отправь|удали|измени)\b", re.I), "execution"),
    (re.compile(r"\bсам\s+(включи|сделай|настрой|запусти|выполни)|\bза меня\b", re.I), "execution"),
    (CANCELLATION, "cancellation"),
    (re.compile(r"\b(не нужн|не надо|больше не)\b", re.I), "cancellation"),
    (re.compile(r"\b(без|если|при условии|только если)\b", re.I), "constraint"),
    (re.compile(r"\b(или|версий|может быть)\b", re.I), "ambiguity"),
    (re.compile(r"\b(почему|зачем|что делает|что такое|для чего|какой результат|сколько|правда ли)\b", re.I), "non_procedure"),
)

ABSTAIN = {"status": "needs_information", "reason": "lexical_route_abstain"}


def route_lexical_gated(text):
    """Apply the validated request-presence gate before the literal route."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    if not has_request_signal(text):
        return {**ABSTAIN, "blocked": "no_request"}
    return route_lexical(text)


def route_lexical(text):
    """Return a catalog decision from literal spans only, else fail closed."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    for pattern, reason in BLOCKERS:
        if pattern.search(text):
            return {**ABSTAIN, "blocked": reason}
    if not PRODUCT.search(text):
        return {**ABSTAIN, "blocked": "product"}
    version = VERSION.search(text)
    if version is None or version.group(1) not in CATALOG:
        return {**ABSTAIN, "blocked": "version"}
    if not OPERATION.search(text):
        return {**ABSTAIN, "blocked": "operation" + ("_synonym" if OTHER_OPERATION.search(text) else "")}
    value = version.group(1)
    return {
        "status": "instruction_ready",
        **CATALOG[value],
        "source": "built-in synthetic catalog; deterministic literal route",
    }
