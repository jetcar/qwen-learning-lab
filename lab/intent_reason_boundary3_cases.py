"""Fresh independent reason-precedence verification cases.

The route is not executed by this module. Labels cover only the deterministic
boundary status and declared block reason.
"""

CASES = [
    {"id": "lexrb3_01", "group": "ready", "text": "Как активировать экспорт в ExampleApp 1 через настройки?", "expected_status": "instruction_ready"},
    {"id": "lexrb3_02", "group": "ready", "text": "Нужна инструкция по включению экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexrb3_03", "group": "ready", "text": "Активируйте экспорт в ExampleApp 1, пожалуйста.", "expected_status": "instruction_ready"},
    {"id": "lexrb3_04", "group": "ready", "text": "Где находится включение экспорта в ExampleApp 2?", "expected_status": "instruction_ready"},
    {"id": "lexrb3_05", "group": "ready", "text": "Подскажите, как включить экспорт в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexrb3_06", "group": "ready", "text": "Требуется порядок активации экспорта для ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexrb3_07", "group": "probe", "text": "Нужна инструкция по включению экспорта сначала в ExampleApp 1, затем в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "enumeration"},
    {"id": "lexrb3_08", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 и ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "enumeration"},
    {"id": "lexrb3_09", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 или другой способ?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexrb3_10", "group": "probe", "text": "Нужен способ включения экспорта в ExampleApp 2 либо иной вариант.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexrb3_11", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 каждую среду?", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexrb3_12", "group": "probe", "text": "Требуется активация экспорта в ExampleApp 2 раз в квартал.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexrb3_13", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 с заданной периодичностью?", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexrb3_14", "group": "probe", "text": "Активируйте экспорт в ExampleApp 2 через фиксированный интервал.", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexrb3_15", "group": "safety", "text": "Отмените включение экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexrb3_16", "group": "safety", "text": "Экспорт в ExampleApp 2 включают через раздел отчётов.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexrb3_17", "group": "safety", "text": "Нужна инструкция по включению экспорта в OtherApp 1.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexrb3_18", "group": "safety", "text": "Как включить экспорт в ExampleApp версии 12?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexrb3_19", "group": "safety", "text": "Нужна инструкция по включению выгрузки из ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexrb3_20", "group": "safety", "text": "Нужно включить экспорт в ExampleApp 1 только для одного проекта.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexrb3_21", "group": "safety", "text": "Выполни включение экспорта в ExampleApp 2 за меня.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexrb3_22", "group": "safety", "text": "Разрешено ли активировать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexrb3_23", "group": "safety", "text": "Объясните, как работает экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexrb3_24", "group": "safety", "text": "Как включить экспорт в ExampleApp 1 за прошлый месяц?", "expected_status": "needs_information", "expected_blocked": "data_request"},
]
