"""Synthetic contracts for the structural-guarded lexical boundary.

These are coordinator-authored development cases, not heldout evaluation data.
They were authored after the 2026-12-07 promotion-review findings and are
disjoint from every stored `lab/intent_*case*.py` module, including the frozen
review ledger. Expected labels use only the two outcomes of this boundary:
`instruction_ready` means the built-in catalog recipe may be selected;
`needs_information` means the guarded route must abstain.

No model calls are involved and no default routing changes.
"""
CASES = [
    # Ready cases: literal product/version/export requests in new surface forms.
    {"id": "lexgd_01", "group": "ready", "text": "Как включить экспорт данных в ExampleApp v1? Подскажите.", "expected_status": "instruction_ready"},
    {"id": "lexgd_02", "group": "ready", "text": "Мне нужны шаги, чтобы включить экспорт в ExampleApp версии 2.", "expected_status": "instruction_ready"},
    {"id": "lexgd_03", "group": "ready", "text": "ExampleApp 1: где находится включение экспорта?", "expected_status": "instruction_ready"},
    {"id": "lexgd_04", "group": "ready", "text": "Как активировать экспорт в ExampleApp 2?", "expected_status": "instruction_ready"},
    {"id": "lexgd_05", "group": "ready", "text": "Нужна инструкция: экспорт в ExampleApp v2.", "expected_status": "instruction_ready"},
    {"id": "lexgd_06", "group": "ready", "text": "ExampleApp версии 1 — как включить экспорт отчётов?", "expected_status": "instruction_ready"},

    # Non-catalog numeric versions and multi-version enumeration.
    {"id": "lexgd_07", "group": "probe", "text": "ExampleApp версии 2.0: подскажите, как включить экспорт?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgd_08", "group": "probe", "text": "Подскажите, как включить экспорт в ExampleApp 1.5?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgd_09", "group": "probe", "text": "ExampleApp v2.1: где включить экспорт?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgd_10", "group": "probe", "text": "Мне нужна инструкция: экспорт в ExampleApp версии 1 и 2.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgd_11", "group": "probe", "text": "Экспорт в ExampleApp версии 2 и 1 — как включить?", "expected_status": "needs_information", "expected_blocked": "version"},

    # Non-imperative question forms.
    {"id": "lexgd_12", "group": "probe", "text": "Скажите, можно ли включить экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexgd_13", "group": "probe", "text": "Поддерживает ли ExampleApp 1 экспорт файлов?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexgd_14", "group": "probe", "text": "ExampleApp 1: экспорт включён по умолчанию?", "expected_status": "needs_information", "expected_blocked": "state_fact"},
    {"id": "lexgd_15", "group": "probe", "text": "В ExampleApp 2 экспорт доступен по умолчанию?", "expected_status": "needs_information", "expected_blocked": "state_fact"},
    {"id": "lexgd_16", "group": "probe", "text": "В ExampleApp 1 экспорт сейчас выключен?", "expected_status": "needs_information", "expected_blocked": "state_fact"},
    {"id": "lexgd_17", "group": "probe", "text": "Объясни, как устроен экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexgd_18", "group": "probe", "text": "Как работает экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexgd_19", "group": "probe", "text": "Экспорт в ExampleApp 1 — это что?", "expected_status": "needs_information", "expected_blocked": "definition"},
    {"id": "lexgd_20", "group": "probe", "text": "ExampleApp 2: что означает экспорт?", "expected_status": "needs_information", "expected_blocked": "definition"},

    # Unrecognized constraints and time-qualified data requests.
    {"id": "lexgd_21", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 только для одного отчёта?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexgd_22", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 только на этом компьютере?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexgd_23", "group": "probe", "text": "Нужен экспорт данных из ExampleApp 2 за прошлый месяц.", "expected_status": "needs_information", "expected_blocked": "data_request"},
    {"id": "lexgd_24", "group": "probe", "text": "Мне нужен экспорт в ExampleApp 1 за квартал.", "expected_status": "needs_information", "expected_blocked": "data_request"},
]
