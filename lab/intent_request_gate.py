"""Conservative deterministic gate for messages that actually contain a request."""
import re

_START = re.compile(r"^(?:как|почему|зачем|что|какой|какие|сколько|чем|где|когда|можно ли)\b", re.I)
_ACTION = re.compile(r"\b(?:объясни|расскажи|покажи|помоги|опиши|сравни|научи|составь|напиши|придумай|сочини|выполни|запусти|удали|отмени|отправь|создай|проверь|найди)\b", re.I)
_NEED = re.compile(r"\b(?:нужен|нужна|нужны|нужно)\b", re.I)


def has_request_signal(text):
    if not isinstance(text, str) or not text.strip():
        return False
    normalized = " ".join(text.split())
    return bool("?" in normalized or _START.search(normalized) or _ACTION.search(normalized) or _NEED.search(normalized))


def classify_with_request_gate(text, extractor, catalog_classifier):
    if not has_request_signal(text):
        return "other", {"gated": True}
    fields, usage = extractor(text)
    return catalog_classifier(fields), usage
