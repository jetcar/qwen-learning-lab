"""Frozen adversarial promotion suite for `route_lexical_positive`.

Expected labels use only the two outcomes of the positive-evidence boundary:
`instruction_ready` means the built-in catalog export-enable recipe may be
selected; `needs_information` means the route must abstain. Every probe declares
the semantic family a correct fail-closed rule should report.

The coordinator authored and froze this suite before the first run of the route
on it. It is a promotion review suite, not a heldout and not a development set:
the probes cover semantic families absent from every earlier stored
`lab/intent_*case*.py` module (scheduled recurrence, approval workflow, event
trigger, delivery channel, export data scope, notification, retention, and
custom template/branding), each embedding an accepted positive frame plus literal
ExampleApp/version/export spans while asking for something other than the
built-in export-enable recipe. No case-specific tuning follows the predeclared
run; this suite then becomes a regression ledger.
"""
CASES = [
    # Ready: six surface variants across the accepted how-to, need, imperative
    # and location frames.
    {"id": "lexadv_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 через раздел интеграций?", "expected_status": "instruction_ready"},
    {"id": "lexadv_02", "group": "ready", "text": "Подскажите, как активировать экспорт в ExampleApp 2 в настройках команды?", "expected_status": "instruction_ready"},
    {"id": "lexadv_03", "group": "ready", "text": "Нам нужен короткий порядок включения экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexadv_04", "group": "ready", "text": "Нужна инструкция по активации экспорта в ExampleApp 2 для филиала.", "expected_status": "instruction_ready"},
    {"id": "lexadv_05", "group": "ready", "text": "Включи, пожалуйста, экспорт в ExampleApp 2 для нового клиента.", "expected_status": "instruction_ready"},
    {"id": "lexadv_06", "group": "ready", "text": "Где включить экспорт в ExampleApp 1 в личном кабинете?", "expected_status": "instruction_ready"},

    # Regression controls whose route reason is already claimed.
    {"id": "lexadv_07", "group": "regression", "text": "Отмените включение экспорта в ExampleApp 1, пожалуйста.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexadv_08", "group": "regression", "text": "В ExampleApp 1 экспорт запускается через раздел интеграций.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexadv_09", "group": "regression", "text": "Нужен порядок включения экспорта в FabrikamSuite 2.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexadv_10", "group": "regression", "text": "Нужен порядок включения экспорта в ExampleApp 7.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexadv_11", "group": "regression", "text": "Нужен порядок включения выгрузки в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexadv_12", "group": "regression", "text": "Нужен порядок включения экспорта в ExampleApp 1 только для бухгалтерии.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexadv_13", "group": "regression", "text": "Нужен порядок включения экспорта в ExampleApp 1 или 2.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexadv_14", "group": "regression", "text": "Включи экспорт в ExampleApp 2 за меня.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexadv_15", "group": "regression", "text": "Зачем вообще включать экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},
    {"id": "lexadv_16", "group": "regression", "text": "Нужен порядок включения экспорта в ExampleApp 2 за прошлый год.", "expected_status": "needs_information", "expected_blocked": "data_request"},

    # Scheduled recurrence without a when/how-often question word.
    {"id": "lexadv_17", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 каждое утро перед сменой.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexadv_18", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 2 по понедельникам.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},

    # Approval workflow.
    {"id": "lexadv_19", "group": "probe", "text": "Нужно согласовать включение экспорта в ExampleApp 1 с отделом безопасности.", "expected_status": "needs_information", "expected_blocked": "approval"},
    {"id": "lexadv_20", "group": "probe", "text": "Перед запуском нужно утвердить включение экспорта в ExampleApp 2 у руководителя.", "expected_status": "needs_information", "expected_blocked": "approval"},

    # Event trigger.
    {"id": "lexadv_21", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 при появлении новой заявки.", "expected_status": "needs_information", "expected_blocked": "trigger"},
    {"id": "lexadv_22", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 2 после закрытия месяца.", "expected_status": "needs_information", "expected_blocked": "trigger"},

    # Delivery channel.
    {"id": "lexadv_23", "group": "probe", "text": "Нужно включить отправку экспорта из ExampleApp 1 на почту клиенту.", "expected_status": "needs_information", "expected_blocked": "delivery"},
    {"id": "lexadv_24", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 2 с доставкой в хранилище.", "expected_status": "needs_information", "expected_blocked": "delivery"},

    # Export data scope.
    {"id": "lexadv_25", "group": "probe", "text": "Нужно настроить включение экспорта в ExampleApp 1 с полями клиента.", "expected_status": "needs_information", "expected_blocked": "data_scope"},
    {"id": "lexadv_26", "group": "probe", "text": "Нужно включить в экспорт ExampleApp 2 только поля клиента.", "expected_status": "needs_information", "expected_blocked": "data_scope"},

    # Notification wording.
    {"id": "lexadv_27", "group": "probe", "text": "Нужно включить уведомление о каждом экспорте из ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "notification"},
    {"id": "lexadv_28", "group": "probe", "text": "Нужно включить оповещение после экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "notification"},

    # Retention wording.
    {"id": "lexadv_29", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 с хранением за три года.", "expected_status": "needs_information", "expected_blocked": "retention"},
    {"id": "lexadv_30", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 2 с длительным хранением копий.", "expected_status": "needs_information", "expected_blocked": "retention"},

    # Custom template and branding.
    {"id": "lexadv_31", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 по шаблону бухгалтерии.", "expected_status": "needs_information", "expected_blocked": "template"},
    {"id": "lexadv_32", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 2 с логотипом компании.", "expected_status": "needs_information", "expected_blocked": "template"},
]
