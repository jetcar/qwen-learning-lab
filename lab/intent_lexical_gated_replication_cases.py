"""Second independent replication set for the gated deterministic lexical route.

Expected labels use only the two outcomes of this boundary: `instruction_ready`
means a catalog recipe may be selected; `needs_information` means the route must
abstain. Deeper controller statuses are out of scope for this arm.

The coordinator authored and froze this set before any route run on it. Wording
is changed relative to the development contracts and the first gated heldout
set; texts are disjoint from every other stored `lab/intent_*case*.py` module.
No case-specific tuning follows the evaluation.
"""
CASES = [
    {"id": "lexgr_01", "text": "Где найти описание включения экспорта для ExampleApp 2?", "expected_status": "instruction_ready"},
    {"id": "lexgr_02", "text": "ExampleApp версия 1 — нужна инструкция по включению экспорта.", "expected_status": "instruction_ready"},
    {"id": "lexgr_03", "text": "Как включить экспорт в приложении ExampleApp 2?", "expected_status": "instruction_ready"},
    {"id": "lexgr_04", "text": "Покажи, как включить экспорт в ExampleApp v2.", "expected_status": "instruction_ready"},
    {"id": "lexgr_05", "text": "Мне нужны шаги, чтобы включить экспорт в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexgr_06", "text": "Отмените, пожалуйста, заявку на экспорт для ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgr_07", "text": "Отменить запрос на экспорт в ExampleApp 1 — вы согласны?", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgr_08", "text": "Инструкция по экспорту для ExampleApp 2 отменена, верно?", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgr_09", "text": "Экспорт в ExampleApp 1 находится в меню «Файл».", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexgr_10", "text": "В ExampleApp 2 экспорт включают через настройки данных.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexgr_11", "text": "Как включить экспорт в NorthwindApp 2?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexgr_12", "text": "Где включить экспорт в ExampleApp 3?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgr_13", "text": "Нужна инструкция по включению экспорта в ExampleApp.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgr_14", "text": "Как выполнить выгрузку отчётов из ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexgr_15", "text": "Как включить экспорт в ExampleApp 2 только если есть права администратора?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexgr_16", "text": "Какой версии ExampleApp соответствует экспорт — 1 или 2?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexgr_17", "text": "Что делает экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},
    {"id": "lexgr_18", "text": "Сочини четверостишие про экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "creative"},
    {"id": "lexgr_19", "text": "Включи экспорт в ExampleApp 2 и отправь результат мне.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexgr_20", "text": "Сколько шагов занимает экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},
]
