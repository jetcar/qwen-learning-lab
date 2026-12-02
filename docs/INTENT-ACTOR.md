# Outcome and actor experiment

Hypothesis before evaluation: separating requested deliverable from the actor of the described operation reduces confusion between explaining an action and doing it. One structured model call extracts outcome (explanation/change/cancel/none/unknown) and actor (user/assistant/unspecified). Deterministic mapping accepts explanation only; all other valid outcomes map to other. Actor is recorded for diagnosis, never grants execution permission. The operation actor is not the author of the explanation.

Acceptance fixed before heldout: >=90% and zero false-help on fresh independent20 (10help10other), no lower accuracy than semantic on the same set. Regression on previous agreement16 must be >=14/16 and zero false-help. Default unchanged even if this limited classifier passes; no end-to-end claim. Freeze prompt before loading heldout; no edits after evaluation. Model unchanged. This tests the combined extraction contract, not actor's isolated causal contribution.

## Result 2026-12-02 — heldout invalid, no promotion

Regression15/16, zero false-help (previous semantic14/16). Fresh raw score17/20 versus semantic15/20. Independent review found incorrect labels in actor_16 and actor_17: both ask for information and should be instruction_request under the frozen contract. Raw cases and report are preserved unchanged. Fresh acceptance is INVALID; raw accepted=false is not a valid quality comparison. Relabeling observed data would not create a new heldout. actor_19, a request to compose a congratulation, was also classified as explanation; this remains a genuine observed failure against the stated scope.

No prompt edits after evaluation. Configuration SHA2565b14f991d2fd08e2da65f3b136ffe9f487ac42a8a4d41ddb42efb3c4bc55c5a0; case SHA256248cfc0a963ac6a3905fd7dcdc80f106de6b7c3d07255ff49d6982444346c3a2. Model qwen2.5-coder:7b-instruct-q4_K_M. Actor correctness itself was not scored; no claim that actor extraction works reliably.

56local calls:16560input+834output=17394tokens. No schema/network errors. Report runs/intent-actor-heldout.json retained locally. Coordinator wrote implementation; independent agent authored cases and identified its labeling error during review. Assistance excluded from local token total.166tests,3skipped, no failures. No weight/default changes or actual operations.

Automation prompt encoding repaired through app tool: replacement-character count0, status ACTIVE, hourly. Previous failure count3 remains historical; this cycle has an invalid benchmark, not an accepted improvement. Current hypothesis valid fresh evaluations0. Next cycle: unchanged frozen contract, NEW independent cases with label review against the precise information-versus-content-generation boundary before any model calls. Reviewer must not inspect model output while labeling. Do not repair and reuse this observed set as heldout. Continue hourly as authorized, no automatic stop for quality failure.
