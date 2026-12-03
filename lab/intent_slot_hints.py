"""Pre-extraction of approved literal slots for explicit procedure requests."""

import re

from .intent import decide, parse_intent
from .intent_form import route
from .intent_prerouter import pre_route_form

PRODUCT = re.compile(r"\b(ExampleApp|NewDesk|OrbitalDesk)\b", re.IGNORECASE)
VERSION = re.compile(r"\b(?:v|верси(?:я|и)|редакци(?:я|и))\s*([0-9]+)\b", re.IGNORECASE)
OPERATION = re.compile(r"\bэкспорт(?:а|у|ом|е|ы|ировать|ирование|ирования|ированный|ный)?\b", re.IGNORECASE)


def extract_slot_hints(text):
    """Return only literal spans that the bounded synthetic catalog recognizes."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    hints = {}
    product = PRODUCT.search(text)
    version = VERSION.search(text)
    operation = OPERATION.search(text)
    if product:
        hints["product"] = product.group(1)
    if version:
        hints["version"] = version.group(1)
    if operation:
        hints["operation"] = "экспорт"
    return hints


def route_with_slot_hints(text, transport):
    """Use pre-extracted spans as copy-exact data in the Qwen slot prompt."""
    if pre_route_form(text) != "procedure":
        return route(text, transport, form_variant="source")
    hints = extract_slot_hints(text)
    form = {"form": "procedure"}
    intent, usage = parse_intent(text, transport, prompt_variant="structured_v3",
                                ground_source=True, slot_hints=hints)
    return {"form": form, "intent": intent, "decision": decide(intent, text)}, usage
