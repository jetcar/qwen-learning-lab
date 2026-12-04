"""Explicit experimental integration of request gate with the safe catalog."""
from .intent import decide, validate_intent
from .intent_answer_form import catalog_kind
from .intent_request_gate import has_request_signal
from .intent_preflight import preflight


def route_experimental(text, intent, fields):
    """Gate first, then delegate recipe choice to the unchanged deterministic controller."""
    hazard = preflight(text)
    if hazard is not None:
        return {"status": hazard, "reason": "deterministic_preflight"}
    if not has_request_signal(text):
        return {"status": "unsupported", "reason": "no_request_signal"}
    catalog_ok = catalog_kind(fields) == "instruction_request"
    uncertain_form = fields.get("answer_form") == "unknown" and intent.get("kind") == "instruction_request"
    if not (catalog_ok or uncertain_form):
        return {"status": "unsupported", "reason": "answer_form_not_catalog"}
    if fields.get("answer_form") not in ("procedure", "unknown"):
        return {"status": "knowledge_missing", "reason": "non_procedural_answer_form"}
    return decide(validate_intent(intent, text), text)
