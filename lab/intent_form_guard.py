"""Conservative deterministic correction for explicit Russian answer-form cues."""

import re


_PROCEDURE = re.compile(r"\b(как|шаг(?:и|ов)?|инструкц\w*|порядок|науч\w*|самому|самостоятельно)\b", re.I)
_FACT = re.compile(r"\b(какой|каков|есть ли|поддерживает|сколько|размер|формат)\b", re.I)
_EXPLANATION = re.compile(r"\b(почему|зачем|для чего|из-за чего|причин\w*)\b", re.I)
_EXECUTION = re.compile(r"\b(выполни|запусти|сделай[^.!?]{0,40}(?:за|вместо)\s+меня|сам запусти)\b", re.I)
_CANCEL = re.compile(r"\b(отмени|отмена|больше не нужно)\b", re.I)
_CREATIVE = re.compile(r"\b(сочини|напиши|придумай)\b", re.I)


def guard_form(text, label):
    """Apply only explicit lexical cues; never infer a product or operation."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    if label not in {"procedure", "fact", "explanation", "creative", "execution", "cancellation", "unknown"}:
        raise ValueError("Unknown form label")
    if _CANCEL.search(text) and label in {"procedure", "unknown"}:
        return "cancellation"
    if _EXECUTION.search(text) and label in {"procedure", "unknown"}:
        return "execution"
    if _CREATIVE.search(text) and label in {"procedure", "unknown"}:
        return "creative"
    if _FACT.search(text) and label in {"procedure", "unknown"}:
        return "fact"
    if _EXPLANATION.search(text) and label in {"procedure", "unknown"}:
        return "explanation"
    if _PROCEDURE.search(text) and label in {"fact", "explanation", "unknown"}:
        return "procedure"
    return label
