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

# Structural vetoes for the guarded experimental boundary. These are applied
# only to a would-be `instruction_ready` decision, so every existing abstention
# keeps its original reason. Each family comes from the 2026-12-07 promotion
# review findings.
_DECIMAL_VERSION = re.compile(
    r"(?:\bexampleapp\s*(?:версии|версия)?\s*|\bверси[ия]\s*|\bv)\s*\d+\.\d+",
    flags=re.IGNORECASE,
)
_MULTI_VERSION = re.compile(
    r"\bверси\w*\s+\d+(?:\.\d+)?\s+(?:и|или)\s+\d+(?:\.\d+)?\b"
    r"|\b\d+(?:\.\d+)?\s+(?:и|или)\s+\d+(?:\.\d+)?\s+верси\w*",
    flags=re.IGNORECASE,
)
_YES_NO = re.compile(r"\b(?:можно ли|верно ли|правда ли|неужели)\b|\bли\b", re.I)
_STATE_FACT = re.compile(
    r"\b(?:включ[её]н[аоы]?|выключен[аоы]?|настроен[аоы]?|доступен[аоы]?)\b"
    r"|\bпо умолчанию\b",
    flags=re.IGNORECASE,
)
_EXPLANATION = re.compile(
    r"\b(?:объясни\w*|как работает|как устроен\w*|что делает)\b", re.I)
_DEFINITION = re.compile(
    r"\b(?:что такое|это что|что значит|что означает|означает)\b", re.I)
_CONSTRAINT_EXTRA = re.compile(
    r"\b(?:только для|только на|только в|лишь для|исключительно для)\b", re.I)
_DATA_REQUEST = re.compile(
    r"\bза\s+(?:прошл\w*|последн\w*|текущ\w*|этот|эту|месяц|неделю|год|квартал|"
    r"день|период)\b",
    flags=re.IGNORECASE,
)

STRUCTURAL_GUARDS = (
    (_DECIMAL_VERSION, "version"),
    (_MULTI_VERSION, "version"),
    (_YES_NO, "yes_no"),
    (_STATE_FACT, "state_fact"),
    (_EXPLANATION, "explanation"),
    (_DEFINITION, "definition"),
    (_CONSTRAINT_EXTRA, "constraint"),
    (_DATA_REQUEST, "data_request"),
)


def route_lexical_guarded(text):
    """Veto a would-be ready decision that a structural guard class covers."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    decision = route_lexical_gated(text)
    if decision.get("status") != "instruction_ready":
        return decision
    for pattern, reason in STRUCTURAL_GUARDS:
        if pattern.search(text):
            return {**ABSTAIN, "blocked": reason}
    return decision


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
