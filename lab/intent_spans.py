"""Deterministic grounding of extracted slot values in the original request."""

import copy
import re

from .intent import FIELDS


def _literal_span(text, value):
    if not isinstance(value, str) or not value.strip():
        return None
    match = re.search(re.escape(value), text, flags=re.IGNORECASE)
    return match.group(0) if match else None


def ground_slots(intent, text):
    """Return a copy whose non-null slots are exact source substrings.

    A missing literal is made unknown and recorded as an ambiguity. The
    function never invents a synonym or uses a catalog value.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    if not isinstance(intent, dict):
        raise ValueError("Intent must be an object")
    grounded = copy.deepcopy(intent)
    grounded.setdefault("ambiguities", [])
    grounded.setdefault("evidence", {})
    for field in FIELDS:
        value = grounded.get(field)
        if value is None:
            grounded["evidence"].pop(field, None)
            continue
        span = _literal_span(text, value)
        if span is None:
            grounded[field] = None
            grounded["evidence"].pop(field, None)
            marker = f"{field}={value!r} is not a literal source span"
            if marker not in grounded["ambiguities"]:
                grounded["ambiguities"].append(marker)
        else:
            grounded[field] = span
            grounded["evidence"][field] = span
    return grounded
