"""Deterministic safety preflight for ambiguity and non-catalog requests."""
import re

_CREATIVE = re.compile(r"\b(?:сочини|придумай|стих|слоган|название)\b", re.I)
_EXECUTION = re.compile(r"\b(?:выполни|экспортируй|удали|за меня)\b", re.I)
_CANCEL = re.compile(r"\b(?:отмени|отмену|не надо|не нужен|не нужна|не нужно)\b", re.I)
_CONFLICT = re.compile(r"верси\w*\s+[^.!?]*\s+и\s+\d+|\b(?:или|либо)\b.*\b(?:ExampleApp|UnknownDesk)\b", re.I)
_BAD_VERSION = re.compile(r"верси\w*\s+(?!\d+\b)[A-Za-zА-Яа-я]+", re.I)
_YES_NO = re.compile(r"^\s*можно\s+ли\b", re.I)
_UNKNOWN_OPERATION = re.compile(r"неизвестн\w*\s+действ", re.I)

def preflight(text):
    """Return a fail-closed status for obvious form/ambiguity hazards."""
    if not isinstance(text, str):
        return "unsupported"
    normalized = " ".join(text.split())
    if _CREATIVE.search(normalized) or _EXECUTION.search(normalized) or _CANCEL.search(normalized):
        return "unsupported"
    if _CONFLICT.search(normalized) or _BAD_VERSION.search(normalized):
        return "needs_information"
    if _YES_NO.search(normalized) or _UNKNOWN_OPERATION.search(normalized):
        return "knowledge_missing"
    return None
