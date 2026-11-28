# Interface guidance and diagnostic repair

Scope: clarify that AST interfaces and context files describe collaborators, not
installed runtime modules. Preserve existing interface hashes, task fingerprints,
attempt budgets, test isolation and accepted-artifact checks. No model weights change.

Generate explicit availability guidance with every interface. Add a concise repair
hint to real NameError/ModuleNotFoundError results, retaining the original traceback.
Do not reject a valid program merely for an optional import or deferred annotation.
Hints are diagnostics, not permission to install dependencies or weaken tests.

Acceptance: regression tests prove prompt boundary, bounded hints for missing
modules/names, unchanged raw errors and unchanged success; all offline tests pass.
Compare two new synthetic contracts with legacy/new interface presentation under
equal budgets; report actual results without claiming broad improvement.
