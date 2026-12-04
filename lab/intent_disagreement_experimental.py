"""Experimental route that rejects inconsistent model views before routing."""
from .intent_disagreement import detect_disagreement
from .intent_typed_experimental import route_typed_experimental

def route_disagreement_experimental(text, intent, fields):
    conflict = detect_disagreement(intent, fields)
    if conflict is not None:
        return conflict
    return route_typed_experimental(text, intent, fields)
