# Frozen outcome/actor contract: independently reviewed heldout

Predeclared: retain the exact previous model, prompt, schema, generation options and decision rule. Hypothesis and acceptance unchanged: fresh20 balanced information/other >=90%, zero false-help, at least semantic baseline accuracy on the same cases; previous agreement16 regression >=14/16 and zero false-help. Default not promoted by this limited experiment.

Information includes factual questions and explanation, not only how-to. Direct execution, creative artifact generation, complete cancellation and no request are other. Independent author prepares cases; a different reviewer must inspect all labels against this definition before any model calls. Neither may inspect outputs while labeling. Preserve failed historical v1 unchanged. This experiment measures classification, not actor correctness or full-system task completion.

Only evaluator change is an explicit version selector; no prompt tuning. Command: python -m lab.intent_actor_evaluate --case-set v2 --output runs/intent-actor-v2-heldout.json.

Pre-run review: coordinator independently read all20 labels before any calls;10information and10other match the declared contract. No corrections requested. Dataset author used no model outputs. Frozen config SHA2565b14f991d2fd08e2da65f3b136ffe9f487ac42a8a4d41ddb42efb3c4bc55c5a0 verified before review.

## Result 2026-12-02 — bounded acceptance passed

Fresh outcome/actor20/20, zero false-help, zero false-reject. Same-set semantic19/20 with one false-help on creative-name generation (actor_v2_20). Regression15/16 with zero false-help: unchanged from previous run, meets predeclared >=14/16 gate. accepted=true. No errors or unknown token counts. A one-case advantage on20 examples is not statistical proof of general superiority. Actor correctness remains unscored and actor field is not used by classification; do not attribute gains specifically to actor reasoning.

Case SHA256d58feafe5ce8c45dc077114fdbd801c67933afef8bb5bc0bf36d4983d9c2221a. Configuration unchanged from preregistration. Model qwen2.5-coder:7b-instruct-q4_K_M.56local calls:16384input+832output=17216tokens. Report runs/intent-actor-v2-heldout.json retained. Coordinator wrote evaluator selector and independently checked labels; agent authored dataset. Coordinator/agent costs excluded from local token total.166tests,3skipped, no failures. AST graph refreshed. New data is now observed regression data.

Default unchanged; no end-to-end or arbitrary-task claim. No model weights, paid services or real operations involved. Historical three failed cycles retained; consecutive cycles without accepted progress resets to0 for this bounded classification gate.

Next bounded stage: controlled integration of the frozen classifier with existing parameter extraction and synthetic instruction catalog, as an explicit experimental mode. Predeclare end-to-end criteria and review new data before model calls. Compare with current default on the same fresh requests; track classification, extraction and catalog routing separately. Include unknown product/version and missing parameters; never invent instructions. First inspect whether the broad information class requires a narrower catalog-applicability check. Passing classification does not justify routing factual/creative requests to procedural catalog entries. No automatic promotion until end-to-end acceptance. Stop at this next bounded experiment, not broad search/execution implementation.
