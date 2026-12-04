"""Conservative confidence gate over independently extracted structures."""

def confidence_gate(intent, fields):
    if not isinstance(intent, dict) or not isinstance(fields, dict):
        raise ValueError("structured outputs required")
    aligned = (
        intent.get("kind") == "instruction_request"
        and fields.get("outcome") == "explanation"
        and fields.get("actor") in ("user", "unspecified")
        and fields.get("answer_form") == "procedure"
        and all(intent.get(key) is not None for key in ("product", "version", "operation"))
        and not intent.get("ambiguities") and not intent.get("constraints")
    )
    if not aligned:
        return {"status": "needs_information", "reason": "confidence_gate_abstain"}
    return None
