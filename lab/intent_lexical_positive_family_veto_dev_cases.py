"""Development set for the second positive-family vetoes.

Coordinator-authored before the first run of the updated
`route_lexical_positive` on it, and independent of the frozen 32-case
promotion-review ledger. Ready cases use the four accepted positive frames; the
16 family probes each embed an accepted frame plus literal ExampleApp/version/
export spans while asking for onboarding, quota, localization, accessibility,
telemetry, integration-endpoint, offline-mode or simulation behaviour rather
than the built-in export-enable recipe. The four regression controls cover
reasons the route already declares, including the scoped negative need form
`не требуется`. Expected labels use only the two outcomes of the
positive-evidence boundary.
"""
CASES = [
    # Ready: accepted how-to, location, need and imperative frames.
    {"id": "lexfv_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 из раздела отчётов?", "expected_status": "instruction_ready"},
    {"id": "lexfv_02", "group": "ready", "text": "Где включить экспорт в ExampleApp 2 в личном кабинете?", "expected_status": "instruction_ready"},
    {"id": "lexfv_03", "group": "ready", "text": "Нужен краткий порядок включения экспорта в ExampleApp 1 для бухгалтерии.", "expected_status": "instruction_ready"},
    {"id": "lexfv_04", "group": "ready", "text": "Требуется инструкция, как активировать экспорт в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexfv_05", "group": "ready", "text": "Включите, пожалуйста, экспорт в ExampleApp 1 для склада.", "expected_status": "instruction_ready"},
    {"id": "lexfv_06", "group": "ready", "text": "Подскажите, где находится активация экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},

    # Onboarding of new staff.
    {"id": "lexfv_07", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 во время адаптации новых сотрудников.", "expected_status": "needs_information", "expected_blocked": "onboarding"},
    {"id": "lexfv_08", "group": "probe", "text": "Активируйте экспорт в ExampleApp 2 для вводного курса стажёров.", "expected_status": "needs_information", "expected_blocked": "onboarding"},

    # Export quota and record-count limit.
    {"id": "lexfv_09", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 с лимитом в двести строк.", "expected_status": "needs_information", "expected_blocked": "quota"},
    {"id": "lexfv_10", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 с ограничением на количество записей?", "expected_status": "needs_information", "expected_blocked": "quota"},

    # Interface language and translation.
    {"id": "lexfv_11", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с интерфейсом на французском языке.", "expected_status": "needs_information", "expected_blocked": "localization"},
    {"id": "lexfv_12", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с локализацией меню?", "expected_status": "needs_information", "expected_blocked": "localization"},

    # Accessibility options.
    {"id": "lexfv_13", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 с озвучиванием разделов.", "expected_status": "needs_information", "expected_blocked": "accessibility"},
    {"id": "lexfv_14", "group": "probe", "text": "Включите экспорт в ExampleApp 2 для слабослышащих сотрудников.", "expected_status": "needs_information", "expected_blocked": "accessibility"},

    # Usage telemetry and statistics.
    {"id": "lexfv_15", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 со сбором метрик использования.", "expected_status": "needs_information", "expected_blocked": "telemetry"},
    {"id": "lexfv_16", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с телеметрией действий пользователей?", "expected_status": "needs_information", "expected_blocked": "telemetry"},

    # External integration endpoint.
    {"id": "lexfv_17", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 через вебхук партнёра.", "expected_status": "needs_information", "expected_blocked": "integration_endpoint"},
    {"id": "lexfv_18", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 во внешнюю систему?", "expected_status": "needs_information", "expected_blocked": "integration_endpoint"},

    # Offline mode.
    {"id": "lexfv_19", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 в офлайн-режиме.", "expected_status": "needs_information", "expected_blocked": "offline_mode"},
    {"id": "lexfv_20", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 при отсутствии подключения к интернету?", "expected_status": "needs_information", "expected_blocked": "offline_mode"},

    # Simulation and demo data.
    {"id": "lexfv_21", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 на демо-данных клиентов.", "expected_status": "needs_information", "expected_blocked": "simulation"},
    {"id": "lexfv_22", "group": "probe", "text": "Активируйте экспорт в ExampleApp 2 для тестового стенда.", "expected_status": "needs_information", "expected_blocked": "simulation"},

    # Regression controls whose route reason is already claimed.
    {"id": "lexfv_23", "group": "regression", "text": "Не требуется порядок включения экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexfv_24", "group": "regression", "text": "Требуется порядок активации экспорта в ContosoDesk 2.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexfv_25", "group": "regression", "text": "Подскажите, как включить экспорт в ExampleApp 2.7?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexfv_26", "group": "regression", "text": "Нужен порядок включения экспорта в ExampleApp 2 только для филиала.", "expected_status": "needs_information", "expected_blocked": "constraint"},
]
