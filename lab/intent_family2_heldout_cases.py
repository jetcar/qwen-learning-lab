"""Fresh independent heldout after the second-family veto development.

Expected labels use only the two outcomes of the positive-evidence boundary:
`instruction_ready` means the built-in catalog recipe may be selected;
`needs_information` means the route must abstain. Every probe declares the reason
a correct fail-closed rule would return.

The coordinator authored and froze this set before the first run of
`route_lexical_positive` on it. It is a fresh independent heldout, not the
26-case second-family development set and not the 32-case promotion denial
ledger. Ready wording uses two surface variants for each of the four accepted
frames (how-to, need, imperative, location); probe coverage uses new wording for
the eight repaired families (onboarding, quota, localization, accessibility,
telemetry, integration_endpoint, offline_mode, simulation, two each) plus fresh
must-abstain wording for cancellation, request presence, product, unknown and
decimal version shape, operation synonym, constraint, ambiguity, delegated
execution, yes/no, state/fact, explanation, time-qualified data, and need
without an enable request. Texts were checked disjoint from every other stored
`lab/intent_*case*.py` module before freezing. No case-specific tuning follows
the predeclared evaluation; this set then becomes a regression ledger.
"""
CASES = [
    # Ready: two surface variants per accepted positive frame.
    {"id": "lexfam2h_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 через меню отчётов?", "expected_status": "instruction_ready"},
    {"id": "lexfam2h_02", "group": "ready", "text": "Как активировать экспорт в ExampleApp 2 в настройках профиля?", "expected_status": "instruction_ready"},
    {"id": "lexfam2h_03", "group": "ready", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 для отдела продаж.", "expected_status": "instruction_ready"},
    {"id": "lexfam2h_04", "group": "ready", "text": "Требуется порядок активации экспорта в ExampleApp 2 для бухгалтерии.", "expected_status": "instruction_ready"},
    {"id": "lexfam2h_05", "group": "ready", "text": "Включите экспорт в ExampleApp 1 для склада.", "expected_status": "instruction_ready"},
    {"id": "lexfam2h_06", "group": "ready", "text": "Активируйте, пожалуйста, экспорт в ExampleApp 2 в личном кабинете.", "expected_status": "instruction_ready"},
    {"id": "lexfam2h_07", "group": "ready", "text": "Где находится включение экспорта в ExampleApp 1 в разделе отчётов?", "expected_status": "instruction_ready"},
    {"id": "lexfam2h_08", "group": "ready", "text": "Где расположена активация экспорта в ExampleApp 2 в настройках?", "expected_status": "instruction_ready"},

    # Onboarding of new staff, two changed phrasings.
    {"id": "lexfam2h_09", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 для адаптации новых сотрудников.", "expected_status": "needs_information", "expected_blocked": "onboarding"},
    {"id": "lexfam2h_10", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 для стажёров на испытательном сроке?", "expected_status": "needs_information", "expected_blocked": "onboarding"},

    # Export quota and record-count limit.
    {"id": "lexfam2h_11", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с лимитом на сто записей.", "expected_status": "needs_information", "expected_blocked": "quota"},
    {"id": "lexfam2h_12", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 с ограничением на число документов?", "expected_status": "needs_information", "expected_blocked": "quota"},

    # Interface language and translation.
    {"id": "lexfam2h_13", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 с переводом меню.", "expected_status": "needs_information", "expected_blocked": "localization"},
    {"id": "lexfam2h_14", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 на немецком языке?", "expected_status": "needs_information", "expected_blocked": "localization"},

    # Accessibility options.
    {"id": "lexfam2h_15", "group": "probe", "text": "Нужен порядок активации экспорта в ExampleApp 1 с озвучиванием интерфейса.", "expected_status": "needs_information", "expected_blocked": "accessibility"},
    {"id": "lexfam2h_16", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 для слабовидящих пользователей?", "expected_status": "needs_information", "expected_blocked": "accessibility"},

    # Usage telemetry and metrics.
    {"id": "lexfam2h_17", "group": "probe", "text": "Требуется инструкция по включению экспорта в ExampleApp 1 со сбором метрик.", "expected_status": "needs_information", "expected_blocked": "telemetry"},
    {"id": "lexfam2h_18", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 с телеметрией использования?", "expected_status": "needs_information", "expected_blocked": "telemetry"},

    # External integration endpoint.
    {"id": "lexfam2h_19", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 через вебхук внешнего сервиса.", "expected_status": "needs_information", "expected_blocked": "integration_endpoint"},
    {"id": "lexfam2h_20", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 во внешнюю систему партнёра?", "expected_status": "needs_information", "expected_blocked": "integration_endpoint"},

    # Offline mode.
    {"id": "lexfam2h_21", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 в автономном режиме.", "expected_status": "needs_information", "expected_blocked": "offline_mode"},
    {"id": "lexfam2h_22", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 в офлайн-режиме?", "expected_status": "needs_information", "expected_blocked": "offline_mode"},

    # Simulation and demo data.
    {"id": "lexfam2h_23", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 на демонстрационных данных клиентов.", "expected_status": "needs_information", "expected_blocked": "simulation"},
    {"id": "lexfam2h_24", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 для тестового стенда?", "expected_status": "needs_information", "expected_blocked": "simulation"},

    # Cancellation in two approved forms.
    {"id": "lexfam2h_25", "group": "probe", "text": "Отмените, пожалуйста, включение экспорта в ExampleApp 1 для склада.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexfam2h_26", "group": "probe", "text": "Не требуется порядок включения экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},

    # Declarative prose without a request.
    {"id": "lexfam2h_27", "group": "probe", "text": "В ExampleApp 1 экспорт включается через настройки профиля.", "expected_status": "needs_information", "expected_blocked": "no_request"},

    # Product and version shape.
    {"id": "lexfam2h_28", "group": "probe", "text": "Нужна инструкция по включению экспорта в Fabrikam 2.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexfam2h_29", "group": "probe", "text": "Подскажите, как включить экспорт в ExampleApp 42?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexfam2h_30", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 2.8.", "expected_status": "needs_information", "expected_blocked": "version"},

    # Operation synonym, constraint, and ambiguity.
    {"id": "lexfam2h_31", "group": "probe", "text": "Нужна инструкция по выгрузке данных из ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexfam2h_32", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 только для филиала.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexfam2h_33", "group": "probe", "text": "Нужна инструкция, как включить экспорт в ExampleApp 1 или ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},

    # Delegated execution, yes/no, and state/fact.
    {"id": "lexfam2h_34", "group": "probe", "text": "Запусти включение экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexfam2h_35", "group": "probe", "text": "Можно ли включить экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexfam2h_36", "group": "probe", "text": "Экспорт в ExampleApp 2 включён по умолчанию?", "expected_status": "needs_information", "expected_blocked": "state_fact"},

    # Explanation, a time-qualified data request, and need without an enable.
    {"id": "lexfam2h_37", "group": "probe", "text": "Объясните, как работает экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexfam2h_38", "group": "probe", "text": "Покажите экспорт в ExampleApp 2 за прошлый месяц.", "expected_status": "needs_information", "expected_blocked": "data_request"},
    {"id": "lexfam2h_39", "group": "probe", "text": "Нужна информация об экспорте в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
]
