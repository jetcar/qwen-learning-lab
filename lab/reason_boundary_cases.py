"""Fresh heldout for lexical reason-boundary verification.

Coordinator-authored and frozen before route evaluation.  The set checks the
observed ambiguity/enumeration and schedule_time/format_schedule precedence
with changed wording, plus independent safety controls.
"""

CASES = [
    {"id": "lexrb_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 для квартального отчёта?", "expected_status": "instruction_ready"},
    {"id": "lexrb_02", "group": "ready", "text": "Нужна инструкция по активации экспорта в ExampleApp 2 через настройки.", "expected_status": "instruction_ready"},
    {"id": "lexrb_03", "group": "ready", "text": "Активируйте экспорт в ExampleApp 1, пожалуйста.", "expected_status": "instruction_ready"},
    {"id": "lexrb_04", "group": "ready", "text": "Где найти включение экспорта в ExampleApp 2?", "expected_status": "instruction_ready"},
    {"id": "lexrb_05", "group": "ready", "text": "Требуется порядок включения экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexrb_06", "group": "ready", "text": "Подскажите, как активировать экспорт в ExampleApp 2.", "expected_status": "instruction_ready"},

    {"id": "lexrb_07", "group": "boundary", "text": "Как включить экспорт в ExampleApp 1 или оставить текущий режим?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexrb_08", "group": "boundary", "text": "Нужна инструкция: активировать экспорт в ExampleApp 2 или не менять настройки?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexrb_09", "group": "boundary", "text": "Где включить экспорт в ExampleApp 1 — в меню отчёта или в профиле?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexrb_10", "group": "boundary", "text": "Подскажите, как включить экспорт в ExampleApp 2 либо отложить настройку?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexrb_11", "group": "boundary", "text": "Как включить экспорт в ExampleApp 1 или ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "enumeration"},
    {"id": "lexrb_12", "group": "boundary", "text": "Нужна инструкция по экспорту для ExampleApp 2 либо ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "enumeration"},
    {"id": "lexrb_13", "group": "boundary", "text": "Где активировать экспорт: ExampleApp 1 или ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "enumeration"},
    {"id": "lexrb_14", "group": "boundary", "text": "Подскажите, как включить экспорт сразу в ExampleApp 2 и ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "enumeration"},

    {"id": "lexrb_15", "group": "boundary", "text": "Нужно включать экспорт в ExampleApp 1 каждый понедельник.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexrb_16", "group": "boundary", "text": "Как активировать экспорт в ExampleApp 2 ежедневно утром?", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexrb_17", "group": "boundary", "text": "Требуется включение экспорта в ExampleApp 1 раз в неделю.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexrb_18", "group": "boundary", "text": "Где включить экспорт в ExampleApp 2 по пятницам?", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexrb_19", "group": "boundary", "text": "Нужно включить экспорт в ExampleApp 1 по расписанию.", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexrb_20", "group": "boundary", "text": "Как активировать экспорт в ExampleApp 2 с заданной периодичностью?", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexrb_21", "group": "boundary", "text": "Требуется включить экспорт в ExampleApp 1 и настроить формат расписания.", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexrb_22", "group": "boundary", "text": "Подскажите, как включить экспорт в ExampleApp 2 с интервалом запуска.", "expected_status": "needs_information", "expected_blocked": "format_schedule"},

    {"id": "lexrb_23", "group": "control", "text": "Прошу отменить включение экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexrb_24", "group": "control", "text": "Покажите экспорт в ExampleApp 2 за прошлую неделю.", "expected_status": "needs_information", "expected_blocked": "data_request"},
]
