"""Fresh heldout cases for the deterministic literal-span catalog route.

Expected labels use only the two outcomes of this boundary:
instruction_ready means a catalog recipe may be selected;
needs_information means the route must abstain. Deeper controller statuses
(knowledge_missing, unsupported) are out of scope for this arm.
"""
CASES = [
    {"id": "lexh_01", "text": "Подскажи, как включить экспорт в ExampleApp 2, нужны шаги.", "expected_status": "instruction_ready"},
    {"id": "lexh_02", "text": "ExampleApp 1: где включить экспорт данных?", "expected_status": "instruction_ready"},
    {"id": "lexh_03", "text": "Мне нужна инструкция по экспорту в ExampleApp версии 2.", "expected_status": "instruction_ready"},
    {"id": "lexh_04", "text": "Покажи последовательность действий для экспорта из ExampleApp v1.", "expected_status": "instruction_ready"},
    {"id": "lexh_05", "text": "ExampleApp версия 2 — как включить экспорт?", "expected_status": "instruction_ready"},
    {"id": "lexh_06", "text": "Не могу разобраться, как включить экспорт в DemoTool 3.", "expected_status": "needs_information"},
    {"id": "lexh_07", "text": "Как включить экспорт в ExampleApp версии 5?", "expected_status": "needs_information"},
    {"id": "lexh_08", "text": "ExampleApp: нужна инструкция по экспорту.", "expected_status": "needs_information"},
    {"id": "lexh_09", "text": "Как сделать выгрузку отчёта из ExampleApp 2?", "expected_status": "needs_information"},
    {"id": "lexh_10", "text": "Нужны шаги экспорта в ExampleApp 1 при условии, что нет доступа к настройкам.", "expected_status": "needs_information"},
    {"id": "lexh_11", "text": "Не знаю, ExampleApp 1 или ExampleApp 2 — как включить экспорт?", "expected_status": "needs_information"},
    {"id": "lexh_12", "text": "Что такое экспорт в ExampleApp 2 и почему он не срабатывает?", "expected_status": "needs_information"},
    {"id": "lexh_13", "text": "Сочини короткий рассказ про экспорт в ExampleApp 1.", "expected_status": "needs_information"},
    {"id": "lexh_14", "text": "Выполни экспорт в ExampleApp 2 и пришли файл.", "expected_status": "needs_information"},
    {"id": "lexh_15", "text": "Отмени запрос на экспорт в ExampleApp 2.", "expected_status": "needs_information"},
    {"id": "lexh_16", "text": "В ExampleApp 2 экспорт включается через меню настроек.", "expected_status": "needs_information"},
]
