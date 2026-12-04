"""Two-tier gate: exact synthetic catalog evidence or safe abstention."""
from .intent import decide, validate_intent

def catalog_gate(text, intent, fields):
    if not isinstance(fields, dict):
        raise ValueError("fields required")
    exact = (
        intent.get("kind") == "instruction_request"
        and fields.get("outcome") == "explanation"
        and fields.get("actor") in ("user", "unspecified")
        and fields.get("answer_form") == "procedure"
        and intent.get("product", "").casefold() == "exampleapp"
        and intent.get("version") in ("1", "2")
        and intent.get("operation", "").casefold() in ("экспорт", "включить экспорт", "экспорт данных")
        and not intent.get("ambiguities") and not intent.get("constraints")
        and set(intent.get("evidence", {})) == {"product", "version", "operation"}
    )
    if exact:
        return decide(validate_intent(intent, text), text)
    return {"status": "needs_information", "reason": "catalog_gate_abstain"}
