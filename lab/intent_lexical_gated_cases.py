"""Synthetic contracts for the request-gated, inflected-cancellation lexical route.

These are coordinator-authored development cases, not heldout evaluation data.
Expected labels use only the two outcomes of this boundary: `instruction_ready`
means the catalog recipe may be selected; `needs_information` means the route
must abstain. IDs and texts are disjoint from the frozen lexical heldout set.
"""
CASES = [
    {"id": "lexg_01", "text": "Где в ExampleApp 1 включается экспорт отчётов?", "expected_status": "instruction_ready"},
    {"id": "lexg_02", "text": "Мне нужны шаги экспорта в ExampleApp версии 2.", "expected_status": "instruction_ready"},
    {"id": "lexg_03", "text": "ExampleApp v1: покажи, как включить экспорт.", "expected_status": "instruction_ready"},
    {"id": "lexg_04", "text": "Подскажите, как включить экспорт в ExampleApp 2?", "expected_status": "instruction_ready"},
    {"id": "lexg_05", "text": "ExampleApp 2 — включение экспорта: нужна инструкция.", "expected_status": "instruction_ready"},
    {"id": "lexg_06", "text": "Отмени, пожалуйста, запрос на экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexg_07", "text": "Можно ли отменить запрос на экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexg_08", "text": "Отменяю запрос на экспорт в ExampleApp 1, инструкция больше не нужна.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexg_09", "text": "Не нужна инструкция по экспорту в ExampleApp 2, отмените её.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexg_10", "text": "В ExampleApp 1 экспорт запускается из раздела «Файл».", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexg_11", "text": "ExampleApp 2 хранит экспорт в папке загрузок.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexg_12", "text": "Как включить экспорт в SampleSuite 2?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexg_13", "text": "Где включить экспорт в ExampleApp 4?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexg_14", "text": "Мне нужна инструкция по экспорту в ExampleApp.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexg_15", "text": "Как сделать выгрузку отчёта в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexg_16", "text": "Как включить экспорт в ExampleApp 1 без администратора?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexg_17", "text": "ExampleApp 1 или ExampleApp 2 — где включить экспорт?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexg_18", "text": "Что такое экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},
    {"id": "lexg_19", "text": "Придумай слоган про экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "creative"},
    {"id": "lexg_20", "text": "Запусти экспорт в ExampleApp 2 и пришли файл.", "expected_status": "needs_information", "expected_blocked": "execution"},
]
