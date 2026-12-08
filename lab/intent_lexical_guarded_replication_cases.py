"""Second independent heldout set for the structural-guarded lexical boundary.

Expected labels use only the two outcomes of this boundary: `instruction_ready`
means the built-in catalog recipe may be selected; `needs_information` means the
guarded route must abstain. Deeper controller statuses are out of scope.

The coordinator authored and froze this set before the first run of
`route_lexical_guarded` on it. Wording differs from the first guarded heldout
set, the structural-guard development set, the gated development contracts, the
frozen promotion review ledger, and both gated heldout sets. Texts are disjoint
from every other stored `lab/intent_*case*.py` module. No case-specific tuning
follows the predeclared evaluation.
"""
CASES = [
    # Ready cases: literal ExampleApp catalog version 1/2 export requests.
    {"id": "lexgrd_01", "group": "ready", "text": "Как включить экспорт в ExampleApp версии 2 на новом устройстве?", "expected_status": "instruction_ready"},
    {"id": "lexgrd_02", "group": "ready", "text": "Мне нужна пошаговая инструкция: экспорт в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexgrd_03", "group": "ready", "text": "ExampleApp v2 — где включить экспорт?", "expected_status": "instruction_ready"},
    {"id": "lexgrd_04", "group": "ready", "text": "Нужен порядок включения экспорта в ExampleApp версии 1.", "expected_status": "instruction_ready"},
    {"id": "lexgrd_05", "group": "ready", "text": "Как активировать экспорт отчётов в ExampleApp 2?", "expected_status": "instruction_ready"},

    # Must abstain: inflected cancellation and plain statements.
    {"id": "lexgrd_06", "group": "probe", "text": "Отмените, пожалуйста, запрос на экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgrd_07", "group": "probe", "text": "Отмена экспорта в ExampleApp 2 — где посмотреть статус?", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgrd_08", "group": "probe", "text": "В ExampleApp 2 экспорт данных запускается из раздела «Файлы».", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexgrd_09", "group": "probe", "text": "ExampleApp 1 сохраняет экспорт в папке Documents.", "expected_status": "needs_information", "expected_blocked": "no_request"},

    # Must abstain: product, version coverage, and version shape.
    {"id": "lexgrd_10", "group": "probe", "text": "Как включить экспорт в GreenfieldApp 2?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexgrd_11", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 3?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgrd_12", "group": "probe", "text": "Как включить экспорт в ExampleApp, версия не названа?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgrd_13", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 2.5?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgrd_14", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 1 и 2?", "expected_status": "needs_information", "expected_blocked": "version"},

    # Must abstain: operation synonym, structural constraint, ambiguity.
    {"id": "lexgrd_15", "group": "probe", "text": "Как сделать выгрузку отчётов из ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexgrd_16", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 только для бухгалтерии?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexgrd_17", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 или в веб-клиенте?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},

    # Must abstain: non-procedure and structural question forms.
    {"id": "lexgrd_18", "group": "probe", "text": "Почему экспорт в ExampleApp 2 называется именно так?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},
    {"id": "lexgrd_19", "group": "probe", "text": "Можно ли включить экспорт в ExampleApp 1 через настройки?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexgrd_20", "group": "probe", "text": "В ExampleApp 2 экспорт отчётов уже включён?", "expected_status": "needs_information", "expected_blocked": "state_fact"},
    {"id": "lexgrd_21", "group": "probe", "text": "Объясните, как устроен экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexgrd_22", "group": "probe", "text": "Что означает экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "definition"},
    {"id": "lexgrd_23", "group": "probe", "text": "Нужен экспорт данных из ExampleApp 1 за прошлую неделю.", "expected_status": "needs_information", "expected_blocked": "data_request"},
]
