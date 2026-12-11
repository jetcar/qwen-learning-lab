"""Fresh heldout for the fifth positive-family guard stage.

Coordinator-authored and frozen before route evaluation.  The set uses new
wording for the four accepted request frames and the eight newly guarded
families from wave 6.
"""

CASES = [
    {"id": "lexw6h_01", "group": "ready", "text": "Как активировать экспорт в ExampleApp 1 через настройки отчёта?", "expected_status": "instruction_ready"},
    {"id": "lexw6h_02", "group": "ready", "text": "Нужна инструкция по включению экспорта в ExampleApp 2 для отдела закупок.", "expected_status": "instruction_ready"},
    {"id": "lexw6h_03", "group": "ready", "text": "Включите экспорт в ExampleApp 1, пожалуйста, для рабочего профиля.", "expected_status": "instruction_ready"},
    {"id": "lexw6h_04", "group": "ready", "text": "Где находится включение экспорта в ExampleApp 2 в разделе отчётов?", "expected_status": "instruction_ready"},
    {"id": "lexw6h_05", "group": "ready", "text": "Подскажите, как включить экспорт в ExampleApp 2 через меню документов.", "expected_status": "instruction_ready"},
    {"id": "lexw6h_06", "group": "ready", "text": "Требуется порядок активации экспорта в ExampleApp 1 для новой команды.", "expected_status": "instruction_ready"},

    {"id": "lexw6h_07", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 с водяным знаком на каждой странице.", "expected_status": "needs_information", "expected_blocked": "watermark"},
    {"id": "lexw6h_08", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 и поставить водяной знак в документе?", "expected_status": "needs_information", "expected_blocked": "watermark"},
    {"id": "lexw6h_09", "group": "probe", "text": "Нужен способ включения экспорта в ExampleApp 1 с компрессией файла.", "expected_status": "needs_information", "expected_blocked": "compression"},
    {"id": "lexw6h_10", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 со сжатием отчёта?", "expected_status": "needs_information", "expected_blocked": "compression"},
    {"id": "lexw6h_11", "group": "probe", "text": "Нужно активировать экспорт в ExampleApp 1 с сортировкой по коду.", "expected_status": "needs_information", "expected_blocked": "sorting"},
    {"id": "lexw6h_12", "group": "probe", "text": "Как включить экспорт в ExampleApp 2, отсортированный по дате?", "expected_status": "needs_information", "expected_blocked": "sorting"},
    {"id": "lexw6h_13", "group": "probe", "text": "Требуется включить экспорт в ExampleApp 1 с группировкой по подразделениям.", "expected_status": "needs_information", "expected_blocked": "grouping"},
    {"id": "lexw6h_14", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 со сгруппированными строками?", "expected_status": "needs_information", "expected_blocked": "grouping"},
    {"id": "lexw6h_15", "group": "probe", "text": "Нужна активация экспорта в ExampleApp 1 с постраничным отчётом.", "expected_status": "needs_information", "expected_blocked": "pagination"},
    {"id": "lexw6h_16", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с разбивкой на страницы?", "expected_status": "needs_information", "expected_blocked": "pagination"},
    {"id": "lexw6h_17", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 со штрих-кодом на этикетке.", "expected_status": "needs_information", "expected_blocked": "barcode"},
    {"id": "lexw6h_18", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 и добавить QR-код?", "expected_status": "needs_information", "expected_blocked": "barcode"},
    {"id": "lexw6h_19", "group": "probe", "text": "Требуется включить экспорт в ExampleApp 1 с нумерацией строк.", "expected_status": "needs_information", "expected_blocked": "numbering"},
    {"id": "lexw6h_20", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 с пронумерованными записями?", "expected_status": "needs_information", "expected_blocked": "numbering"},
    {"id": "lexw6h_21", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с округлением сумм.", "expected_status": "needs_information", "expected_blocked": "rounding"},
    {"id": "lexw6h_22", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с округлёнными значениями?", "expected_status": "needs_information", "expected_blocked": "rounding"},

    {"id": "lexw6h_23", "group": "regression", "text": "Прошу отменить активацию экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexw6h_24", "group": "regression", "text": "Нужна инструкция по включению экспорта в OtherSuite 1.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexw6h_25", "group": "regression", "text": "Требуется порядок включения экспорта в ExampleApp 3.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexw6h_26", "group": "regression", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 только для менеджеров.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexw6h_27", "group": "regression", "text": "Нужна инструкция по включению выгрузки в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexw6h_28", "group": "regression", "text": "Как активировать экспорт в ExampleApp 1 либо ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexw6h_29", "group": "regression", "text": "Выполните включение экспорта в ExampleApp 1 за меня.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexw6h_30", "group": "regression", "text": "Экспорт в ExampleApp 2 включается в разделе отчётов.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexw6h_31", "group": "regression", "text": "Подскажите, включён ли экспорт в ExampleApp 1 по умолчанию?", "expected_status": "needs_information", "expected_blocked": "state_fact"},
    {"id": "lexw6h_32", "group": "regression", "text": "Объясните, как работает экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexw6h_33", "group": "regression", "text": "Покажите экспорт в ExampleApp 1 за прошлый месяц.", "expected_status": "needs_information", "expected_blocked": "data_request"},
    {"id": "lexw6h_34", "group": "regression", "text": "Нужно проверить экспорт в ExampleApp 2 перед отчётом.", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexw6h_35", "group": "regression", "text": "Нужно включить экспорт в ExampleApp 1 по расписанию каждую пятницу.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexw6h_36", "group": "regression", "text": "Нужно согласовать включение экспорта в ExampleApp 2 с руководителем.", "expected_status": "needs_information", "expected_blocked": "approval"},
    {"id": "lexw6h_37", "group": "regression", "text": "Нужно включать экспорт в ExampleApp 1 после закрытия смены.", "expected_status": "needs_information", "expected_blocked": "trigger"},
    {"id": "lexw6h_38", "group": "regression", "text": "Нужно включить экспорт в ExampleApp 2 с отправкой на почту.", "expected_status": "needs_information", "expected_blocked": "delivery"},
    {"id": "lexw6h_39", "group": "regression", "text": "Нужно включить экспорт в ExampleApp 1 с резервной копией.", "expected_status": "needs_information", "expected_blocked": "backup"},
]
