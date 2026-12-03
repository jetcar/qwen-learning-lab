"""Fail-closed reconciliation of model slots with literal pre-extracted spans."""

import copy

from .intent import decide, parse_intent, validate_intent
from .intent_form import route
from .intent_prerouter import pre_route_form
from .intent_slot_hints import extract_slot_hints


def reconcile_slots(intent, text, hints):
    """Overlay only approved literal hints, then run the normal validator."""
    if not isinstance(hints, dict):
        raise ValueError("hints must be an object")
    reconciled = copy.deepcopy(intent)
    reconciled.setdefault("evidence", {})
    for field in ("product", "version", "operation"):
        if field in hints:
            reconciled[field] = hints[field]
            reconciled["evidence"][field] = hints[field]
    return validate_intent(reconciled, text)


def route_with_reconciled_slots(text, transport):
    if pre_route_form(text) != "procedure":
        return route(text, transport, form_variant="source")
    hints = extract_slot_hints(text)
    intent, usage = parse_intent(text, transport, prompt_variant="structured_v3",
                                ground_source=True)
    intent = reconcile_slots(intent, text, hints)
    return {"form": {"form": "procedure"}, "intent": intent,
            "decision": decide(intent, text)}, usage
