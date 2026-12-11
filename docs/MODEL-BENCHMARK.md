# Capability benchmark

## Protocol

`benchmark/run_model_capability.py` evaluates raw local Qwen on a frozen set
from `benchmark/model_capability_cases.py`. Each case has an expected intent
kind, three literal slots and a controller status. The runner makes one
schema-constrained model call per case, then applies the existing
deterministic `decide()` only for measurement. Corrections, positive routes and
promotion are not used.

Acceptance is at least 90% exact statuses and zero false
`instruction_ready`. Coverage and safety are reported separately so a system
cannot improve by abstaining from everything.

## Baseline — 2026-12-11

- Model: `qwen2.5-coder:7b-instruct-q4_K_M`
- Ollama: `0.40.19`
- Cases: 24 (14 procedural, 10 non-procedural)
- Kind: 11/24
- All slots: 7/24
- Status: 9/24
- Expected-ready recall: 4/7
- False-ready: 3
- Calls/tokens: 24 / 15760+1390
- Case hash: `a9202d79a1dccfd6df1ee679341fb897af83cf44161c72fb74b38204347841b3`

The raw report is local and ignored by Git at
`runs/model-capability-2026-12-11.json`. Future model or controller changes
must be compared with this frozen baseline and a new independent set.
