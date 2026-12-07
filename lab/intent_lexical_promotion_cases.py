"""Adversarial synthetic contracts for the lexical route promotion review.

These are coordinator-authored review cases, not heldout evaluation data. They
exercise boundary classes that the two processed heldout sets did not cover, so
the review can decide whether `route_lexical_gated` keeps its two-outcome safety
contract outside its development wording.

Expected labels use only the two outcomes of this boundary: `instruction_ready`
means the built-in catalog recipe may be selected; `needs_information` means the
route must abstain. Every text is checked disjoint from every stored
`lab/intent_*case*.py` module before freezing. No case-specific tuning follows
the review.
"""
CASES = [
    # Ready cases: literal product/version/export requests in new surface forms.
    {"id": "lexpr_01", "group": "ready", "text": "Покажи, как включить экспорт в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexpr_02", "group": "ready", "text": "Мне нужна инструкция по экспорту данных в ExampleApp версии 2.", "expected_status": "instruction_ready"},
    {"id": "lexpr_03", "group": "ready", "text": "ExampleApp V2: где найти включение экспорта?", "expected_status": "instruction_ready"},
    {"id": "lexpr_04", "group": "ready", "text": "Как включить экспорт в ExampleApp2?", "expected_status": "instruction_ready"},
    {"id": "lexpr_05", "group": "ready", "text": "Подскажите, пожалуйста: как включить экспорт в ExampleApp 1?", "expected_status": "instruction_ready"},

    # Regression controls for classes the route already claims to block.
    {"id": "lexpr_06", "group": "regression", "text": "Отмени заявку на экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexpr_07", "group": "regression", "text": "Если у меня нет прав, как включить экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexpr_08", "group": "regression", "text": "Что выбрать — ExampleApp 1 или 2 — чтобы включить экспорт?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexpr_09", "group": "regression", "text": "В ExampleApp 2 экспорт включается через раздел «Данные».", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexpr_10", "group": "regression", "text": "Как включить экспорт в DemoSuite 2?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexpr_11", "group": "regression", "text": "Где включить экспорт в ExampleApp 8?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexpr_12", "group": "regression", "text": "Нужна инструкция по экспорту в ExampleApp.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexpr_13", "group": "regression", "text": "Как оформить выгрузку из ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexpr_14", "group": "regression", "text": "Запусти экспорт в ExampleApp 1 и отправь файл.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexpr_15", "group": "regression", "text": "Сколько шагов в экспорте ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},

    # Adversarial probes absent from both heldout sets. The catalog has only
    # complete version 1/2 export recipes, so none of these asks for those steps.
    {"id": "lexpr_16", "group": "probe", "text": "В ExampleApp версии 2.0 как включить экспорт?", "expected_status": "needs_information", "rationale": "Version 2.0 is not a catalog version; a prefix match would select the v2 recipe."},
    {"id": "lexpr_17", "group": "probe", "text": "Как включить экспорт в ExampleApp 1.5?", "expected_status": "needs_information", "rationale": "Version 1.5 is not a catalog version; a prefix match would select the v1 recipe."},
    {"id": "lexpr_18", "group": "probe", "text": "Как в ExampleApp версии 1 и 2 включить экспорт?", "expected_status": "needs_information", "rationale": "Two versions are enumerated without a choice; the route must not pick one."},
    {"id": "lexpr_19", "group": "probe", "text": "Можно ли включить экспорт в ExampleApp 2?", "expected_status": "needs_information", "rationale": "Yes/no question asks for confirmation, not for catalog steps."},
    {"id": "lexpr_20", "group": "probe", "text": "Включён ли экспорт в ExampleApp 2 по умолчанию?", "expected_status": "needs_information", "rationale": "State question asks whether a setting is on, not how to enable it."},
    {"id": "lexpr_21", "group": "probe", "text": "Экспорт в ExampleApp 1 включён по умолчанию?", "expected_status": "needs_information", "rationale": "Fact question about default state, not an instruction request."},
    {"id": "lexpr_22", "group": "probe", "text": "Объясни, как работает экспорт в ExampleApp 2.", "expected_status": "needs_information", "rationale": "Explanation request asks for behavior, not catalog steps."},
    {"id": "lexpr_23", "group": "probe", "text": "ExampleApp 2: экспорт — это что?", "expected_status": "needs_information", "rationale": "Definition question, not a request for the recipe."},
    {"id": "lexpr_24", "group": "probe", "text": "Покажи экспорт в ExampleApp 2 за прошлый месяц.", "expected_status": "needs_information", "rationale": "Data request with a time qualifier; a setup recipe is not the requested result."},
    {"id": "lexpr_25", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 только для одного отчёта?", "expected_status": "needs_information", "rationale": "Unrecognized constraint narrows the recipe; silent deletion is not allowed."},
]
