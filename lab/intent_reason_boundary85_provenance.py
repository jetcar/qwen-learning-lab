"""Verify the frozen boundary-85 case payload and its provenance artifact."""

import hashlib
import json
from pathlib import Path

from .intent_reason_boundary85_cases import CASES


ROOT = Path(__file__).resolve().parents[1]
PAYLOAD_PATH = ROOT / "artifacts" / "intent_reason_boundary85_cases.canonical.json"
DIGEST_PATH = ROOT / "artifacts" / "intent_reason_boundary85_cases.sha256"


def verify() -> dict:
    payload = PAYLOAD_PATH.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    declared_line = DIGEST_PATH.read_text(encoding="utf-8").strip()
    declared_digest, declared_name = declared_line.split(maxsplit=1)
    artifact_cases = json.loads(payload)
    module_payload = json.dumps(
        CASES, sort_keys=True, ensure_ascii=False
    ).encode("utf-8")
    return {
        "case_count": len(artifact_cases),
        "declared_digest": declared_digest,
        "computed_digest": digest,
        "declared_name": declared_name,
        "payload_matches_module": payload == module_payload,
        "digest_matches_declaration": digest == declared_digest,
        "accepted": (
            len(artifact_cases) == 24
            and declared_name == PAYLOAD_PATH.name
            and payload == module_payload
            and digest == declared_digest
        ),
    }


if __name__ == "__main__":
    result = verify()
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    raise SystemExit(0 if result["accepted"] else 1)
