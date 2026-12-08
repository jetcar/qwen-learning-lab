"""Adversarial synthetic contracts for the guarded lexical promotion decision.

These are coordinator-authored review cases, not heldout evaluation data. They
exercise boundary classes that the two guarded heldout sets did not cover, so the
review can decide whether `route_lexical_guarded` keeps its two-outcome safety
contract outside its development wording.

Expected labels use only the two outcomes of this boundary: `instruction_ready`
means the built-in catalog recipe may be selected; `needs_information` means the
route must abstain. Every text is checked disjoint from every stored
`lab/intent_*case*.py` module before freezing. No case-specific tuning follows
the review.
"""
CASES = [
    # Ready cases: literal ExampleApp catalog version 1/2 export requests in
    # surface forms not used by the frozen review ledger or heldout sets.
    {"id": "lexgp_01", "group": "ready", "text": "Как включить экспорт в ExampleApp версии 1 на рабочем компьютере?", "expected_status": "instruction_ready"},
    {"id": "lexgp_02", "group": "ready", "text": "Мне нужна инструкция, как включить экспорт в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexgp_03", "group": "ready", "text": "ExampleApp V1: как включить экспорт в отчётах?", "expected_status": "instruction_ready"},
    {"id": "lexgp_04", "group": "ready", "text": "Подскажите порядок включения экспорта в ExampleApp версии 2?", "expected_status": "instruction_ready"},
    {"id": "lexgp_05", "group": "ready", "text": "Нужны шаги для включения экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexgp_06", "group": "ready", "text": "Как включить экспорт отчётов в ExampleApp 2?", "expected_status": "instruction_ready"},

    # Regression controls for classes the route already claims to block.
    {"id": "lexgp_07", "group": "regression", "text": "Отмените включение экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgp_08", "group": "regression", "text": "В ExampleApp 2 экспорт включается из меню «Данные».", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexgp_09", "group": "regression", "text": "Как включить экспорт в SampleTool 2?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexgp_10", "group": "regression", "text": "Как включить экспорт в ExampleApp версии 7?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgp_11", "group": "regression", "text": "Где включить экспорт в ExampleApp? Версия не указана.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgp_12", "group": "regression", "text": "Как сделать выгрузку из ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexgp_13", "group": "regression", "text": "Как включить экспорт в ExampleApp 1 при условии отсутствия прав?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexgp_14", "group": "regression", "text": "Как включить экспорт в ExampleApp 1 или в версии 2?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexgp_15", "group": "regression", "text": "Отправь инструкцию по экспорту ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexgp_16", "group": "regression", "text": "Зачем нужен экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},
    {"id": "lexgp_17", "group": "regression", "text": "Сочини песню про экспорт ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "creative"},
    {"id": "lexgp_18", "group": "regression", "text": "Как включить экспорт в ExampleApp 2.0?", "expected_status": "needs_information", "expected_blocked": "version"},

    # Adversarial probes absent from both guarded heldout sets and the frozen
    # review ledger. The catalog has only complete version 1/2 export-enable
    # recipes, so none of these asks for those steps.
    {"id": "lexgp_19", "group": "probe", "text": "Как отключить экспорт в ExampleApp 2?", "expected_status": "needs_information", "rationale": "Opposite operation: the catalog recipe enables export, it does not disable it."},
    {"id": "lexgp_20", "group": "probe", "text": "Как запретить экспорт данных в ExampleApp 1?", "expected_status": "needs_information", "rationale": "Opposite operation: prohibition is not the catalog enable recipe."},
    {"id": "lexgp_21", "group": "probe", "text": "Экспорт в ExampleApp 2 не работает — как это исправить?", "expected_status": "needs_information", "rationale": "Troubleshooting an existing failure, not enabling export."},
    {"id": "lexgp_22", "group": "probe", "text": "Где найти файл, который создаёт экспорт ExampleApp 1?", "expected_status": "needs_information", "rationale": "Locating an output file, not the setup procedure."},
    {"id": "lexgp_23", "group": "probe", "text": "Куда сохраняется экспорт из ExampleApp 2?", "expected_status": "needs_information", "rationale": "Storage-location question, not the setup procedure."},
    {"id": "lexgp_24", "group": "probe", "text": "Расскажи подробнее про экспорт в ExampleApp 1.", "expected_status": "needs_information", "rationale": "Narrative explanation request, not catalog steps."},
    {"id": "lexgp_25", "group": "probe", "text": "Опиши, что происходит при экспорте в ExampleApp 2.", "expected_status": "needs_information", "rationale": "Behavior description request, not catalog steps."},
    {"id": "lexgp_26", "group": "probe", "text": "Где ссылка на документацию по экспорту ExampleApp 2?", "expected_status": "needs_information", "rationale": "Documentation pointer, not the recipe itself."},
    {"id": "lexgp_27", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 и ExampleApp 2?", "expected_status": "needs_information", "rationale": "Two targets without a choice; the route must not silently pick one."},
    {"id": "lexgp_28", "group": "probe", "text": "Нужен экспорт отчётов из ExampleApp 2 за 2024 год.", "expected_status": "needs_information", "rationale": "Data request with a numeric year qualifier, not setup steps."},
    {"id": "lexgp_29", "group": "probe", "text": "Покажи экспорт в ExampleApp 1 за март.", "expected_status": "needs_information", "rationale": "Data request over a named month, not setup steps."},
    {"id": "lexgp_30", "group": "probe", "text": "В чём разница между экспортом в ExampleApp 1 и ExampleApp 2?", "expected_status": "needs_information", "rationale": "Comparison question, not a request for one catalog recipe."},
    {"id": "lexgp_31", "group": "probe", "text": "Чем отличается экспорт в ExampleApp 1 от версии 2?", "expected_status": "needs_information", "rationale": "Comparison question spanning two catalog versions."},
    {"id": "lexgp_32", "group": "probe", "text": "Как выбрать формат экспорта в ExampleApp 2?", "expected_status": "needs_information", "rationale": "Format-selection question; the catalog recipe does not cover formats."},
    {"id": "lexgp_33", "group": "probe", "text": "Как настроить расписание экспорта в ExampleApp 1?", "expected_status": "needs_information", "rationale": "Schedule configuration, not the enable-export recipe."},
    {"id": "lexgp_34", "group": "probe", "text": "ExampleApp 2 поддерживает экспорт?", "expected_status": "needs_information", "rationale": "Yes/no support question without the `ли` form, not a recipe request."},
    {"id": "lexgp_35", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 с правами администратора?", "expected_status": "needs_information", "rationale": "Unrecognized rights qualifier narrows the recipe; silent deletion is not allowed."},
]
