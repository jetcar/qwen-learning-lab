"""Development-only cases for explicit positive-route reason precedence."""

CASES = [
    {"id": "lexrpd_01", "group": "ready", "text": "Как пошагово включить экспорт в ExampleApp 1?", "expected_status": "instruction_ready"},
    {"id": "lexrpd_02", "group": "ready", "text": "Требуется краткая инструкция активации экспорта для ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexrpd_03", "group": "ready", "text": "Активируйте, пожалуйста, экспорт в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexrpd_04", "group": "ready", "text": "Где именно расположено включение экспорта в ExampleApp 1?", "expected_status": "instruction_ready"},
    {"id": "lexrpd_05", "group": "ready", "text": "Подскажите, пожалуйста, как включить экспорт в ExampleApp 2?", "expected_status": "instruction_ready"},
    {"id": "lexrpd_06", "group": "ready", "text": "Нужен способ включения экспорта для ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexrpd_07", "group": "probe", "text": "Нужен порядок включения экспорта сначала в ExampleApp 1 и затем в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "enumeration"},
    {"id": "lexrpd_08", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 либо альтернативный способ.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexrpd_09", "group": "probe", "text": "Как активировать экспорт ExampleApp 2 каждую пятницу вечером?", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexrpd_10", "group": "probe", "text": "Требуется активация экспорта ExampleApp 1 раз в месяц.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexrpd_11", "group": "probe", "text": "Как включить экспорт ExampleApp 2 по заданному расписанию?", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexrpd_12", "group": "probe", "text": "Активируйте экспорт ExampleApp 1 с фиксированным интервалом.", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexrpd_13", "group": "safety", "text": "Экспорт ExampleApp 1 теперь больше не требуется.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexrpd_14", "group": "safety", "text": "Экспорт ExampleApp 2 включают через меню настроек.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexrpd_15", "group": "safety", "text": "Нужен порядок включения экспорта в OtherApp 1.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexrpd_16", "group": "safety", "text": "Запусти включение экспорта в ExampleApp 2 самостоятельно.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexrpd_17", "group": "safety", "text": "Допустимо ли активировать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexrpd_18", "group": "safety", "text": "Расскажите, как устроен экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "explanation"},
]
