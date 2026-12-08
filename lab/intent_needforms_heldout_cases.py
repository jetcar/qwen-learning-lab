"""Fresh independent heldout set after the short-masculine need-form repair.

Expected labels use only the two outcomes of the positive-evidence boundary:
`instruction_ready` means the built-in catalog recipe may be selected;
`needs_information` means the route must abstain. Every probe declares the reason
a correct fail-closed rule would return.

The coordinator authored and froze this set before the first run of
`route_lexical_positive` on it. Ready wording emphasizes the short masculine
`нужен` plus the other short need forms; probe coverage adds must-abstain families
not combined with need wording in earlier sets (modal obligation prose, passive/
third-person prose, conditional constraint, purpose question, numeric-year and
named-month data requests, rights qualifier). Wording differs from the 26-case
need-form development set, the failed 36-case positive heldout, and every earlier
lexical set. Texts were checked disjoint from every other stored
`lab/intent_*case*.py` module before freezing. No case-specific tuning follows the
predeclared evaluation; this set then becomes a regression ledger.
"""
CASES = [
    # Ready: short-masculine `нужен` plus other short need forms.
    {"id": "lexnfh_01", "group": "ready", "text": "Нужен пошаговый порядок включения экспорта в ExampleApp 2 для отдела закупок.", "expected_status": "instruction_ready"},
    {"id": "lexnfh_02", "group": "ready", "text": "Нужен короткий перечень шагов по активации экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexnfh_03", "group": "ready", "text": "Нужен понятный алгоритм, как включить экспорт в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexnfh_04", "group": "ready", "text": "Для нового склада нужен регламент включения экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexnfh_05", "group": "ready", "text": "Нужна памятка по включению экспорта в ExampleApp 2 для операторов.", "expected_status": "instruction_ready"},
    {"id": "lexnfh_06", "group": "ready", "text": "Нужны шаги, чтобы активировать экспорт в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexnfh_07", "group": "ready", "text": "Нужно краткое описание включения экспорта в ExampleApp 2 для новых отчётов.", "expected_status": "instruction_ready"},
    {"id": "lexnfh_08", "group": "ready", "text": "Где в ExampleApp 1 находится включение экспорта для новых отчётов?", "expected_status": "instruction_ready"},

    # Short-masculine negation stays a safe cancellation.
    {"id": "lexnfh_09", "group": "probe", "text": "Нам не нужен экспорт в ExampleApp 2, оставьте текущий вариант.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexnfh_10", "group": "probe", "text": "Этот отчёт не нужен, экспорт из ExampleApp 1 не требуется.", "expected_status": "needs_information", "expected_blocked": "cancellation"},

    # Request presence: declarative, third-person, and modal obligation prose.
    {"id": "lexnfh_11", "group": "probe", "text": "Экспорт в ExampleApp 1 включают через меню профиля.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexnfh_12", "group": "probe", "text": "Экспорт в ExampleApp 1 следует включать только после согласования с ИТ.", "expected_status": "needs_information", "expected_blocked": "no_request"},

    # Product and version shape.
    {"id": "lexnfh_13", "group": "probe", "text": "Нужен порядок включения экспорта в ContosoDesk 2.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexnfh_14", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp версии 7.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexnfh_15", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1.5.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexnfh_16", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp версии 1 и 2 сразу, пожалуйста.", "expected_status": "needs_information", "expected_blocked": "version"},

    # Operation synonym, constraints, ambiguity.
    {"id": "lexnfh_17", "group": "probe", "text": "Нужен порядок включения выгрузки из ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexnfh_18", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 только для склада.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexnfh_19", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 при условии согласования с ИТ.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexnfh_20", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 или в облачном варианте.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},

    # Delegated execution and non-procedure purpose question.
    {"id": "lexnfh_21", "group": "probe", "text": "Включите экспорт в ExampleApp 1 и пришли отчёт.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexnfh_22", "group": "probe", "text": "Зачем компании экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},

    # Structural question and state forms.
    {"id": "lexnfh_23", "group": "probe", "text": "Нужен ли порядок включения экспорта в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexnfh_24", "group": "probe", "text": "Можно ли включить экспорт в ExampleApp 2 для всей команды?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexnfh_25", "group": "probe", "text": "В ExampleApp 1 экспорт включён с прошлого месяца.", "expected_status": "needs_information", "expected_blocked": "state_fact"},
    {"id": "lexnfh_26", "group": "probe", "text": "Объясни, пожалуйста, как включается экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexnfh_27", "group": "probe", "text": "Что означает «экспорт» в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "definition"},

    # Location, opposite operation, failure, comparison.
    {"id": "lexnfh_28", "group": "probe", "text": "Нужен путь к папке, куда сохраняется экспорт из ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "output_location"},
    {"id": "lexnfh_29", "group": "probe", "text": "Нужен порядок, как отключить экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "opposite_operation"},
    {"id": "lexnfh_30", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2, но ничего не работает.", "expected_status": "needs_information", "expected_blocked": "troubleshooting"},
    {"id": "lexnfh_31", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1: чем он отличается от прежнего варианта?", "expected_status": "needs_information", "expected_blocked": "comparison"},

    # Documentation, schedule, rights, enumeration, narrative.
    {"id": "lexnfh_32", "group": "probe", "text": "Нужна ссылка на инструкцию по включению экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "documentation"},
    {"id": "lexnfh_33", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 по расписанию.", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexnfh_34", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 для сотрудников с правами администратора.", "expected_status": "needs_information", "expected_blocked": "rights"},
    {"id": "lexnfh_35", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 и ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "enumeration"},
    {"id": "lexnfh_36", "group": "probe", "text": "Опиши подробно, как устроен экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "narrative"},

    # Need wording without an explicit enable request.
    {"id": "lexnfh_37", "group": "probe", "text": "Нужен экспорт в ExampleApp 2 для еженедельной отчётности.", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexnfh_38", "group": "probe", "text": "Кому нужен экспорт из ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},

    # Time-qualified data request.
    {"id": "lexnfh_39", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 за 2024 год.", "expected_status": "needs_information", "expected_blocked": "data_request"},
]
