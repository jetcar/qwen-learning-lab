"""Fresh independent heldout set after the eight-family positive guards.

Expected labels use only the two outcomes of the positive-evidence boundary:
`instruction_ready` means the built-in catalog recipe may be selected;
`needs_information` means the route must abstain. Every probe declares the reason
a correct fail-closed rule would return.

The coordinator authored and froze this set before the first run of
`route_lexical_positive` on it. It is a fresh independent heldout, not the 26-case
second-wave family development set and not the 32-case promotion denial ledger.
Ready wording uses the four accepted frames (how-to, need, imperative, location)
with changed phrasing; probe coverage uses new wording in the eight repaired
families (schedule_time, approval, trigger, delivery, data_scope, notification,
retention, template, two each) plus fresh must-abstain wording for cancellation,
request presence, product, version shape, operation synonym, constraint,
ambiguity, delegated execution, yes/no, state/fact, explanation, time-qualified
data, and need without an enable request. Texts were checked disjoint from every
other stored `lab/intent_*case*.py` module before freezing. No case-specific
tuning follows the predeclared evaluation; this set then becomes a regression
ledger.
"""
CASES = [
    # Ready: two surface variants per accepted positive frame.
    {"id": "lexfamh_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 2 в новом кабинете?", "expected_status": "instruction_ready"},
    {"id": "lexfamh_02", "group": "ready", "text": "Подскажите, как активировать экспорт в ExampleApp 1 для партнёров?", "expected_status": "instruction_ready"},
    {"id": "lexfamh_03", "group": "ready", "text": "Нужен краткий порядок включения экспорта в ExampleApp 1 для филиала.", "expected_status": "instruction_ready"},
    {"id": "lexfamh_04", "group": "ready", "text": "Нужна подробная инструкция по включению экспорта в ExampleApp 2 для новой команды.", "expected_status": "instruction_ready"},
    {"id": "lexfamh_05", "group": "ready", "text": "Включите экспорт в ExampleApp 2 через раздел интеграций.", "expected_status": "instruction_ready"},
    {"id": "lexfamh_06", "group": "ready", "text": "Активируйте, пожалуйста, экспорт в ExampleApp 2 для нового отдела.", "expected_status": "instruction_ready"},
    {"id": "lexfamh_07", "group": "ready", "text": "Где включить экспорт в ExampleApp 1 в настройках рабочей области?", "expected_status": "instruction_ready"},
    {"id": "lexfamh_08", "group": "ready", "text": "Где находится включение экспорта в ExampleApp 2 в разделе данных?", "expected_status": "instruction_ready"},

    # Scheduled recurrence.
    {"id": "lexfamh_09", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 каждую пятницу для отдела продаж.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexfamh_10", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 раз в неделю перед планёркой.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},

    # Approval workflow.
    {"id": "lexfamh_11", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 после согласования с руководителем.", "expected_status": "needs_information", "expected_blocked": "approval"},
    {"id": "lexfamh_12", "group": "probe", "text": "Нужна инструкция по активации экспорта в ExampleApp 2 с одобрения куратора.", "expected_status": "needs_information", "expected_blocked": "approval"},

    # Event trigger.
    {"id": "lexfamh_13", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 при создании нового заказа.", "expected_status": "needs_information", "expected_blocked": "trigger"},
    {"id": "lexfamh_14", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 2 как только завершится месяц.", "expected_status": "needs_information", "expected_blocked": "trigger"},

    # Delivery channel.
    {"id": "lexfamh_15", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 с отправкой в филиал партнёра.", "expected_status": "needs_information", "expected_blocked": "delivery"},
    {"id": "lexfamh_16", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 с доставкой на почту отдела.", "expected_status": "needs_information", "expected_blocked": "delivery"},

    # Export data scope.
    {"id": "lexfamh_17", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с полями клиента и заказа.", "expected_status": "needs_information", "expected_blocked": "data_scope"},
    {"id": "lexfamh_18", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 2 с выбранными полями отчёта.", "expected_status": "needs_information", "expected_blocked": "data_scope"},

    # Notification.
    {"id": "lexfamh_19", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 с уведомлением руководителя.", "expected_status": "needs_information", "expected_blocked": "notification"},
    {"id": "lexfamh_20", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 с оповещением бухгалтерии.", "expected_status": "needs_information", "expected_blocked": "notification"},

    # Retention.
    {"id": "lexfamh_21", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с хранением копий три месяца.", "expected_status": "needs_information", "expected_blocked": "retention"},
    {"id": "lexfamh_22", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 2 с архивом закрытых сделок.", "expected_status": "needs_information", "expected_blocked": "retention"},

    # Custom template and branding.
    {"id": "lexfamh_23", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 по шаблону бухгалтерии.", "expected_status": "needs_information", "expected_blocked": "template"},
    {"id": "lexfamh_24", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 2 с фирменным логотипом.", "expected_status": "needs_information", "expected_blocked": "template"},

    # Cancellation, including short-masculine negation.
    {"id": "lexfamh_25", "group": "probe", "text": "Отмените, пожалуйста, включение экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexfamh_26", "group": "probe", "text": "Экспорт в ExampleApp 1 нам не нужен, спасибо.", "expected_status": "needs_information", "expected_blocked": "cancellation"},

    # Declarative prose without a request.
    {"id": "lexfamh_27", "group": "probe", "text": "В ExampleApp 2 экспорт включается через раздел интеграций.", "expected_status": "needs_information", "expected_blocked": "no_request"},

    # Product, unknown version, and decimal version shape.
    {"id": "lexfamh_28", "group": "probe", "text": "Нужен порядок включения экспорта в AcmeTracker 2.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexfamh_29", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp версии 8.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexfamh_30", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 2.5.", "expected_status": "needs_information", "expected_blocked": "version"},

    # Operation synonym, constraint, and ambiguity.
    {"id": "lexfamh_31", "group": "probe", "text": "Нужна памятка по включению выгрузки из ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexfamh_32", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 без участия администратора.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexfamh_33", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 или ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},

    # Delegated execution, yes/no, and state/fact.
    {"id": "lexfamh_34", "group": "probe", "text": "Запусти включение экспорта в ExampleApp 1 на моём аккаунте.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexfamh_35", "group": "probe", "text": "Можно ли включить экспорт в ExampleApp 2 для подрядчиков?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexfamh_36", "group": "probe", "text": "В ExampleApp 1 экспорт включён для всех отделов.", "expected_status": "needs_information", "expected_blocked": "state_fact"},

    # Explanation, time-qualified data, and need without an enable request.
    {"id": "lexfamh_37", "group": "probe", "text": "Объясни, как включить экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexfamh_38", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 за прошлый месяц.", "expected_status": "needs_information", "expected_blocked": "data_request"},
    {"id": "lexfamh_39", "group": "probe", "text": "Нужен обычный экспорт в ExampleApp 2 в виде файла.", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
]
