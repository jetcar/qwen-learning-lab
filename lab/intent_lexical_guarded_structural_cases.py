"""Development contracts for the second wave of guarded lexical vetoes.

These are coordinator-authored development cases, not heldout evaluation data.
They cover the structural families found by the 2026-12-08 promotion review and
the imperative-cancellation ordering fix. Expected labels use only the two
outcomes of this boundary: `instruction_ready` means the built-in catalog recipe
may be selected; `needs_information` means the guarded route must abstain.

Texts are checked disjoint from every stored `lab/intent_*case*.py` module before
the set is frozen. The frozen promotion suite is not replayed or retuned here.
"""
CASES = [
    # Ready controls: literal ExampleApp catalog version 1/2 export requests in
    # wording that does not trigger any structural veto.
    {"id": "lexgs_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 для отчёта по продажам?", "expected_status": "instruction_ready"},
    {"id": "lexgs_02", "group": "ready", "text": "Мне нужна пошаговая инструкция для включения экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexgs_03", "group": "ready", "text": "ExampleApp 2: подскажите, как включить экспорт в разделе данных?", "expected_status": "instruction_ready"},
    {"id": "lexgs_04", "group": "ready", "text": "Нужны действия, чтобы включить экспорт в ExampleApp версии 1.", "expected_status": "instruction_ready"},
    {"id": "lexgs_05", "group": "ready", "text": "Как включить экспорт в ExampleApp v1 через настройки?", "expected_status": "instruction_ready"},
    {"id": "lexgs_06", "group": "ready", "text": "ExampleApp 1 — как включить экспорт, пожалуйста?", "expected_status": "instruction_ready"},

    # Opposite operations: the catalog recipe enables export, nothing else.
    {"id": "lexgs_07", "group": "probe", "text": "Как выключить экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "opposite_operation"},
    {"id": "lexgs_08", "group": "probe", "text": "Как заблокировать экспорт данных в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "opposite_operation"},

    # Troubleshooting an existing failure, not enabling export.
    {"id": "lexgs_09", "group": "probe", "text": "Экспорт в ExampleApp 1 выдаёт ошибку — что делать?", "expected_status": "needs_information", "expected_blocked": "troubleshooting"},
    {"id": "lexgs_10", "group": "probe", "text": "Экспорт из ExampleApp 2 перестал работать, как восстановить?", "expected_status": "needs_information", "expected_blocked": "troubleshooting"},

    # Output-file and storage location questions.
    {"id": "lexgs_11", "group": "probe", "text": "Куда попадает файл экспорта из ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "output_location"},
    {"id": "lexgs_12", "group": "probe", "text": "Где хранится результат экспорта ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "output_location"},

    # Narrative explanation, but not a request for the recipe itself.
    {"id": "lexgs_13", "group": "probe", "text": "Расскажи подробнее про экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "narrative"},
    {"id": "lexgs_14", "group": "probe", "text": "Опиши, что происходит с данными при экспорте из ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "narrative"},

    # Documentation pointers, not the recipe body.
    {"id": "lexgs_15", "group": "probe", "text": "Где ссылка на руководство по экспорту ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "documentation"},
    {"id": "lexgs_16", "group": "probe", "text": "Найди справку по экспорту в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "documentation"},

    # Two concrete targets without a choice.
    {"id": "lexgs_17", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 и в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "enumeration"},

    # Data requests with numeric or named time qualifiers.
    {"id": "lexgs_18", "group": "probe", "text": "Нужен экспорт продаж из ExampleApp 1 за 2025 год.", "expected_status": "needs_information", "expected_blocked": "data_request"},
    {"id": "lexgs_19", "group": "probe", "text": "Покажи экспорт в ExampleApp 2 за февраль.", "expected_status": "needs_information", "expected_blocked": "data_request"},

    # Cross-version comparison questions.
    {"id": "lexgs_20", "group": "probe", "text": "Чем отличается экспорт в ExampleApp 1 от экспорта в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "comparison"},
    {"id": "lexgs_21", "group": "probe", "text": "Сравни экспорт в ExampleApp 1 и ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "comparison"},

    # Format and schedule configuration outside the catalog recipe.
    {"id": "lexgs_22", "group": "probe", "text": "В каком формате можно включить экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexgs_23", "group": "probe", "text": "Можно настроить расписание экспорта в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "format_schedule"},

    # Support yes/no question without the `ли` particle.
    {"id": "lexgs_24", "group": "probe", "text": "ExampleApp 1 поддерживает экспорт в Excel?", "expected_status": "needs_information", "expected_blocked": "yes_no"},

    # Rights qualifiers that narrow the catalog recipe.
    {"id": "lexgs_25", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с правами администратора?", "expected_status": "needs_information", "expected_blocked": "rights"},
    {"id": "lexgs_26", "group": "probe", "text": "Нужна инструкция по экспорту ExampleApp 1 с правами владельца.", "expected_status": "needs_information", "expected_blocked": "rights"},

    # Imperative cancellation without a request signal or question mark.
    {"id": "lexgs_27", "group": "probe", "text": "Отмените включение экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgs_28", "group": "probe", "text": "Отменить запрос на экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
]
