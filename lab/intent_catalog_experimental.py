"""Explicit experimental integration of request gate with the safe catalog."""
from .intent import decide, validate_intent
from .intent_answer_form import catalog_kind
from .intent_request_gate import has_request_signal


def route_experimental(text, intent, fields):
    """Gate first, then delegate recipe choice to the unchanged deterministic controller."""
    if not has_request_signal(text):
        return {"status": "unsupported", "reason": "no_request_signal"}
    if catalog_kind(fields) != "instruction_request":
        return {"status": "unsupported", "reason": "answer_form_not_catalog"}
    return decide(validate_intent(intent, text), text)
