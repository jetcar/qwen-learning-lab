"""Controller route using the typed uncertainty contract."""
from .intent import decide, validate_intent
from .intent_answer_form import catalog_kind
from .intent_request_gate import has_request_signal
from .intent_uncertainty import classify_uncertainty


def route_typed_experimental(text, intent, fields):
    uncertainty = classify_uncertainty(intent, fields)
    if uncertainty is not None:
        return uncertainty
    if not has_request_signal(text):
        return {"status": "unsupported", "reason": "no_request_signal"}
    catalog_ok = catalog_kind(fields) == "instruction_request"
    uncertain_form = fields.get("answer_form") == "unknown" and fields.get("outcome") == "explanation"
    non_catalog_explanation = fields.get("outcome") == "explanation"
    if not (catalog_ok or uncertain_form or non_catalog_explanation):
        return {"status": "unsupported", "reason": "answer_form_not_catalog"}
    if fields.get("answer_form") not in ("procedure", "unknown"):
        return {"status": "knowledge_missing", "reason": "non_procedural_answer_form"}
    return decide(validate_intent(intent, text), text)
