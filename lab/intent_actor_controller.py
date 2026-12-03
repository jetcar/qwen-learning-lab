"""Deterministic boundary between outcome/actor understanding and actions."""

from .intent_actor import ACTORS, OUTCOMES


def classify_fields(fields):
    """Return a safe intent kind and catalog eligibility from extracted fields."""
    if not isinstance(fields, dict) or set(fields) != {"outcome", "actor"}:
        raise ValueError("outcome/actor fields required")
    if fields["outcome"] not in OUTCOMES or fields["actor"] not in ACTORS:
        raise ValueError("invalid outcome/actor")
    if fields["outcome"] == "explanation":
        return {"kind": "instruction_request", "catalog_eligible": True,
                "status": "understand_request"}
    if fields["outcome"] == "unknown":
        return {"kind": "other", "catalog_eligible": False,
                "status": "needs_information"}
    return {"kind": "other", "catalog_eligible": False,
            "status": "unsupported"}


def classify_extracted(extractor, text):
    """Extract fields with Qwen, then apply only deterministic controller rules."""
    fields, usage = extractor(text)
    return {"fields": fields, "decision": classify_fields(fields)}, usage
