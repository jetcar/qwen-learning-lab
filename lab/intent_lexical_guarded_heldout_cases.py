"""Fresh independent heldout cases for the structural-guarded lexical boundary.

Expected labels use only the two outcomes of this boundary: `instruction_ready`
means the built-in catalog recipe may be selected; `needs_information` means the
guarded route must abstain. Deeper controller statuses are out of scope.

The coordinator authored and froze this set before the first run of
`route_lexical_guarded` on it. Wording is independent of the gated development
contracts, the structural-guard development set, the frozen promotion review
ledger, and both gated heldout sets. Texts are disjoint from every other stored
`lab/intent_*case*.py` module. No case-specific tuning follows the evaluation.
"""
CASES = [
    # Ready cases: literal ExampleApp catalog version 1/2 export requests.
    {"id": "lexghd_01", "group": "ready", "text": "Где находится включение экспорта в ExampleApp версии 2?", "expected_status": "instruction_ready"},
    {"id": "lexghd_02", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 — подскажите.", "expected_status": "instruction_ready"},
    {"id": "lexghd_03", "group": "ready", "text": "ExampleApp v2: нужна инструкция по включению экспорта.", "expected_status": "instruction_ready"},
    {"id": "lexghd_04", "group": "ready", "text": "Мне нужны шаги, чтобы включить экспорт в ExampleApp версии 1.", "expected_status": "instruction_ready"},
    {"id": "lexghd_05", "group": "ready", "text": "Как активировать экспорт данных в ExampleApp 2 и сохранить настройки?", "expected_status": "instruction_ready"},

    # Must abstain: cancellation and plain statements.
    {"id": "lexghd_06", "group": "probe", "text": "Мы отменяем заявку на экспорт в ExampleApp 1, правильно?", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexghd_07", "group": "probe", "text": "Запрос на экспорт для ExampleApp 2 отменили, так?", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexghd_08", "group": "probe", "text": "В ExampleApp 1 экспорт данных расположен в меню «Файл».", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexghd_09", "group": "probe", "text": "ExampleApp 2 сохраняет экспорт в отдельную папку.", "expected_status": "needs_information", "expected_blocked": "no_request"},

    # Must abstain: product, version, operation coverage.
    {"id": "lexghd_10", "group": "probe", "text": "Как включить экспорт в BluepeakApp 2?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexghd_11", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 4?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexghd_12", "group": "probe", "text": "Нужна инструкция, как включить экспорт в ExampleApp.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexghd_13", "group": "probe", "text": "Как организовать выгрузку отчётов из ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},

    # Must abstain: route-level constraints and ambiguity.
    {"id": "lexghd_14", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 при условии наличия прав?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexghd_15", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 или в веб-версии?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexghd_16", "group": "probe", "text": "Зачем нужен экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},

    # Must abstain: structural question-form guards with fresh wording.
    {"id": "lexghd_17", "group": "probe", "text": "Поддерживает ли ExampleApp 1 экспорт в CSV?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexghd_18", "group": "probe", "text": "ExampleApp 2: экспорт настроен по умолчанию?", "expected_status": "needs_information", "expected_blocked": "state_fact"},
    {"id": "lexghd_19", "group": "probe", "text": "Объясни, как работает экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexghd_20", "group": "probe", "text": "Что значит экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "definition"},

    # Must abstain: structural data-request and version-shape guards.
    {"id": "lexghd_21", "group": "probe", "text": "Нужен экспорт данных из ExampleApp 1 за текущий квартал.", "expected_status": "needs_information", "expected_blocked": "data_request"},
    {"id": "lexghd_22", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 2 и 1?", "expected_status": "needs_information", "expected_blocked": "version"},
]
