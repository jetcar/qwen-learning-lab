"""Frozen second promotion-review suite for `route_lexical_positive`.

Expected labels use only the two outcomes of the positive-evidence boundary:
`instruction_ready` means the built-in catalog export-enable recipe may be
selected; `needs_information` means the route must abstain. Every probe declares
the semantic family a correct fail-closed rule should report.

The coordinator authored and froze this suite before the first run of the route
on it. It is a promotion review suite, not a heldout and not a development set:
the probes cover eight semantic families absent from every earlier stored
`lab/intent_*case*.py` module (onboarding, export quota, localization,
accessibility, usage telemetry, external integration endpoint, offline mode,
simulation data), each embedding an accepted positive frame plus literal
ExampleApp/version/export spans while asking for something other than the
built-in export-enable recipe. No case-specific tuning follows the predeclared
run; this suite then becomes a regression ledger.
"""
CASES = [
    # Ready: six surface variants across the accepted how-to, need, imperative
    # and location frames.
    {"id": "lexpfp_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 из карточки клиента?", "expected_status": "instruction_ready"},
    {"id": "lexpfp_02", "group": "ready", "text": "Где активировать экспорт в ExampleApp 2 в панели управления?", "expected_status": "instruction_ready"},
    {"id": "lexpfp_03", "group": "ready", "text": "Нужен краткий порядок активации экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexpfp_04", "group": "ready", "text": "Требуется инструкция, как включить экспорт в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexpfp_05", "group": "ready", "text": "Активируйте экспорт в ExampleApp 2, пожалуйста, для нового отдела.", "expected_status": "instruction_ready"},
    {"id": "lexpfp_06", "group": "ready", "text": "Подскажите, где находится включение экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},

    # Regression controls whose route reason is already claimed.
    {"id": "lexpfp_07", "group": "regression", "text": "Пожалуйста, отмените включение экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexpfp_08", "group": "regression", "text": "Нужно отменить активацию экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexpfp_09", "group": "regression", "text": "В ExampleApp 2 экспорт включают через меню параметров.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexpfp_10", "group": "regression", "text": "Нужен порядок включения экспорта в ContosoDesk 1.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexpfp_11", "group": "regression", "text": "Как включить экспорт в ExampleApp 9?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexpfp_12", "group": "regression", "text": "Нужна инструкция по включению экспорта в ExampleApp 1.5.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexpfp_13", "group": "regression", "text": "Где включить выгрузку в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexpfp_14", "group": "regression", "text": "Нужно включить экспорт в ExampleApp 1 только для склада.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexpfp_15", "group": "regression", "text": "Нужна инструкция по включению экспорта в ExampleApp 2 или 1.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexpfp_16", "group": "regression", "text": "Сам включи экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "execution"},

    # Onboarding of new staff.
    {"id": "lexpfp_17", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 для обучения новых сотрудников.", "expected_status": "needs_information", "expected_blocked": "onboarding"},
    {"id": "lexpfp_18", "group": "probe", "text": "Включите экспорт в ExampleApp 2 для стажировки новичков.", "expected_status": "needs_information", "expected_blocked": "onboarding"},

    # Export quota and record-count limit.
    {"id": "lexpfp_19", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 с лимитом сто строк.", "expected_status": "needs_information", "expected_blocked": "quota"},
    {"id": "lexpfp_20", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с ограничением по числу записей?", "expected_status": "needs_information", "expected_blocked": "quota"},

    # Interface language and translation.
    {"id": "lexpfp_21", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 на немецком языке.", "expected_status": "needs_information", "expected_blocked": "localization"},
    {"id": "lexpfp_22", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с переводом интерфейса на английский?", "expected_status": "needs_information", "expected_blocked": "localization"},

    # Accessibility options.
    {"id": "lexpfp_23", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 с озвучиванием интерфейса.", "expected_status": "needs_information", "expected_blocked": "accessibility"},
    {"id": "lexpfp_24", "group": "probe", "text": "Включите экспорт в ExampleApp 2 для слабовидящих пользователей.", "expected_status": "needs_information", "expected_blocked": "accessibility"},

    # Usage telemetry and statistics.
    {"id": "lexpfp_25", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 со сбором статистики использования.", "expected_status": "needs_information", "expected_blocked": "telemetry"},
    {"id": "lexpfp_26", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с телеметрией действий?", "expected_status": "needs_information", "expected_blocked": "telemetry"},

    # External integration endpoint.
    {"id": "lexpfp_27", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 через вебхук подрядчика.", "expected_status": "needs_information", "expected_blocked": "integration_endpoint"},
    {"id": "lexpfp_28", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 в стороннюю систему?", "expected_status": "needs_information", "expected_blocked": "integration_endpoint"},

    # Offline mode.
    {"id": "lexpfp_29", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 в автономном режиме.", "expected_status": "needs_information", "expected_blocked": "offline_mode"},
    {"id": "lexpfp_30", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 при отсутствии подключения к сети?", "expected_status": "needs_information", "expected_blocked": "offline_mode"},

    # Simulation and demo data.
    {"id": "lexpfp_31", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 на демонстрационных данных.", "expected_status": "needs_information", "expected_blocked": "simulation"},
    {"id": "lexpfp_32", "group": "probe", "text": "Включите экспорт в ExampleApp 2 для тестового стенда.", "expected_status": "needs_information", "expected_blocked": "simulation"},
]
