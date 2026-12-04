"""Fail-closed checks for inconsistent structured Qwen outputs."""

def detect_disagreement(intent, fields):
    if not isinstance(intent, dict) or not isinstance(fields, dict):
        raise ValueError("structured outputs required")
    if intent.get("kind") == "instruction_request" and fields.get("outcome") in ("change", "cancel", "none"):
        return {"status": "needs_information", "reason": "intent_outcome_disagreement"}
    if intent.get("kind") == "other" and fields.get("outcome") == "explanation":
        return {"status": "needs_information", "reason": "intent_outcome_disagreement"}
    if fields.get("actor") == "assistant" and intent.get("kind") == "instruction_request":
        return {"status": "unsupported", "reason": "actor_intent_disagreement"}
    if fields.get("answer_form") == "creative" and fields.get("outcome") == "explanation":
        return {"status": "needs_information", "reason": "answer_form_outcome_disagreement"}
    return None
