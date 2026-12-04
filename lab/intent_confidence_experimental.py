"""Experimental route with conservative confidence abstention."""
from .intent_confidence import confidence_gate
from .intent_typed_experimental import route_typed_experimental

def route_confidence_experimental(text, intent, fields):
    abstain=confidence_gate(intent, fields)
    if abstain is not None:
        return abstain
    return route_typed_experimental(text, intent, fields)
