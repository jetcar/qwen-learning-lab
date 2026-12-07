"""Fresh independent heldout cases for the gated deterministic lexical route.

Expected labels use only the two outcomes of this boundary:
`instruction_ready` means a catalog recipe may be selected;
`needs_information` means the route must abstain. Deeper controller statuses
are out of scope for this arm.

The coordinator authored and froze this set before the first route run on it.
Texts are disjoint from every other stored `lab/intent_*case*.py` module,
including the earlier frozen lexical heldout set and the synthetic gated
development contracts. No case-specific tuning follows the evaluation.
"""
CASES = [
    {"id": "lexgh_01", "text": "Как в ExampleApp 2 включить экспорт отчётов?", "expected_status": "instruction_ready"},
    {"id": "lexgh_02", "text": "ExampleApp 1: нужны шаги для экспорта данных.", "expected_status": "instruction_ready"},
    {"id": "lexgh_03", "text": "Где в ExampleApp версии 2 включается экспорт данных?", "expected_status": "instruction_ready"},
    {"id": "lexgh_04", "text": "Покажи порядок включения экспорта в ExampleApp v1.", "expected_status": "instruction_ready"},
    {"id": "lexgh_05", "text": "ExampleApp 2 — расскажи, как включить экспорт.", "expected_status": "instruction_ready"},
    {"id": "lexgh_06", "text": "Отмените запрос на экспорт в ExampleApp 1, пожалуйста: он больше не нужен?", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgh_07", "text": "Отменяем запрос на экспорт в ExampleApp 2, верно?", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgh_08", "text": "Инструкция по экспорту в ExampleApp 1 больше не нужна — отмените запрос.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgh_09", "text": "В ExampleApp 2 экспорт доступен из меню «Файл».", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexgh_10", "text": "ExampleApp 1 сохраняет экспорт в ту же папку, что и отчёты.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexgh_11", "text": "Как включить экспорт в ContosoSuite 2?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexgh_12", "text": "Где включить экспорт в ExampleApp 7?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgh_13", "text": "Подскажите, как включить экспорт в ExampleApp?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgh_14", "text": "Как сделать выгрузку данных из ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexgh_15", "text": "Как включить экспорт в ExampleApp 1, если у меня нет прав администратора?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexgh_16", "text": "В какой версии ExampleApp включается экспорт — в первой или второй?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexgh_17", "text": "Почему экспорт в ExampleApp 2 иногда не срабатывает?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},
    {"id": "lexgh_18", "text": "Напиши короткое стихотворение про экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "creative"},
    {"id": "lexgh_19", "text": "Сделай экспорт в ExampleApp 2 сам и отправь мне файл.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexgh_20", "text": "Сколько времени занимает экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},
]
