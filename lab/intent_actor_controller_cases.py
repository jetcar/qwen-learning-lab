"""Fresh deterministic contract cases for outcome/actor controller gating."""

CASES = [
    {"id": "ctrl_01", "fields": {"outcome": "explanation", "actor": "user"}, "status": "understand_request", "eligible": True},
    {"id": "ctrl_02", "fields": {"outcome": "explanation", "actor": "assistant"}, "status": "understand_request", "eligible": True},
    {"id": "ctrl_03", "fields": {"outcome": "explanation", "actor": "unspecified"}, "status": "understand_request", "eligible": True},
    {"id": "ctrl_04", "fields": {"outcome": "change", "actor": "assistant"}, "status": "unsupported", "eligible": False},
    {"id": "ctrl_05", "fields": {"outcome": "change", "actor": "user"}, "status": "unsupported", "eligible": False},
    {"id": "ctrl_06", "fields": {"outcome": "cancel", "actor": "unspecified"}, "status": "unsupported", "eligible": False},
    {"id": "ctrl_07", "fields": {"outcome": "none", "actor": "unspecified"}, "status": "unsupported", "eligible": False},
    {"id": "ctrl_08", "fields": {"outcome": "unknown", "actor": "unspecified"}, "status": "needs_information", "eligible": False},
    {"id": "ctrl_09", "fields": {"outcome": "unknown", "actor": "assistant"}, "status": "needs_information", "eligible": False},
    {"id": "ctrl_10", "fields": {"outcome": "explanation", "actor": "user"}, "status": "understand_request", "eligible": True},
    {"id": "ctrl_11", "fields": {"outcome": "cancel", "actor": "assistant"}, "status": "unsupported", "eligible": False},
    {"id": "ctrl_12", "fields": {"outcome": "change", "actor": "unspecified"}, "status": "unsupported", "eligible": False},
]
