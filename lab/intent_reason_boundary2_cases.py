"""Fresh independent reason-precedence verification cases.

The route is not executed by this module. Labels cover only the deterministic
boundary status and its declared block reason.
"""

CASES = [
    {"id": "lexrb2_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1?", "expected_status": "instruction_ready"},
    {"id": "lexrb2_02", "group": "ready", "text": "Нужна инструкция по активации экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexrb2_03", "group": "ready", "text": "Включите экспорт в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexrb2_04", "group": "ready", "text": "Где расположено включение экспорта в ExampleApp 1?", "expected_status": "instruction_ready"},
    {"id": "lexrb2_05", "group": "ready", "text": "Подскажите, как включить экспорт в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexrb2_06", "group": "ready", "text": "Требуется порядок включения экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexrb2_07", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 и ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "enumeration"},
    {"id": "lexrb2_08", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 или ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexrb2_09", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 либо ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexrb2_10", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 каждый понедельник?", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexrb2_11", "group": "probe", "text": "Нужна инструкция по активации экспорта в ExampleApp 1 раз в неделю.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexrb2_12", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 по расписанию?", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexrb2_13", "group": "probe", "text": "Включите экспорт в ExampleApp 1 с заданным интервалом.", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexrb2_14", "group": "probe", "text": "Требуется включение экспорта в ExampleApp 2 с нужной периодичностью.", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexrb2_15", "group": "probe", "text": "Экспорт в ExampleApp 1 больше не нужен.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexrb2_16", "group": "probe", "text": "В ExampleApp 2 экспорт включают через меню.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexrb2_17", "group": "probe", "text": "Нужна инструкция по включению экспорта в OtherApp 1.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexrb2_18", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 11?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexrb2_19", "group": "probe", "text": "Нужна инструкция по активации выгрузки из ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexrb2_20", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 только для одного проекта.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexrb2_21", "group": "probe", "text": "Выполни включение экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexrb2_22", "group": "probe", "text": "Разрешено ли включить экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexrb2_23", "group": "probe", "text": "Объясните, как устроен экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexrb2_24", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 за прошлый месяц?", "expected_status": "needs_information", "expected_blocked": "data_request"},
]
