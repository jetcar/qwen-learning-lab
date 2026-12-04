"""Typed uncertainty contract for the controller boundary.

This consumes only validated structured fields; it deliberately does not inspect
the user's wording or grow another lexical cue list.
"""

REQUIRED = ("product", "version", "operation")


def classify_uncertainty(intent, fields):
    """Return a typed safe outcome, or ``None`` when the record is complete."""
    if not isinstance(intent, dict) or not isinstance(fields, dict):
        raise ValueError("validated intent and fields are required")
    if intent.get("kind") != "instruction_request":
        return {"status": "unsupported", "reason": "intent_kind"}
    if fields.get("actor") not in ("user", "unspecified"):
        return {"status": "unsupported", "reason": "actor_not_user"}
    if intent.get("ambiguities"):
        return {"status": "needs_information", "reason": "explicit_ambiguity"}
    if intent.get("constraints"):
        return {"status": "needs_information", "reason": "explicit_constraint"}
    missing = [key for key in REQUIRED if intent.get(key) is None]
    if missing:
        return {"status": "needs_information", "reason": "missing_slots", "missing": missing}
    return None
