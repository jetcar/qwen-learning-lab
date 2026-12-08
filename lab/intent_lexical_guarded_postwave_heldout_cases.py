"""Fresh independent heldout set for the wave-2 structural-guarded boundary.

Expected labels use only the two outcomes of this boundary: `instruction_ready`
means the built-in catalog recipe may be selected; `needs_information` means the
guarded route must abstain. Deeper controller statuses are out of scope.

The coordinator authored and froze this set before the first run of
`route_lexical_guarded` on it. Wording differs from the first and second guarded
heldout sets, the 28-case structural development set, the 25-case review ledger,
the 35-case promotion suite, and the earlier gated heldout sets. Texts must be
disjoint from every other stored `lab/intent_*case*.py` module. No
case-specific tuning follows the predeclared evaluation.

Coverage: five ready surface variants and twenty-five must-abstain cases across
cancellation, request presence, product/version shape, operation synonym,
ambiguity, non-procedure, question forms, constraints, data requests, and the
wave-2 families (opposite operations, troubleshooting, output location,
narrative, documentation, enumeration, comparison, format/schedule, support
yes/no, rights).
"""
CASES = [
    # Ready: literal ExampleApp catalog version 1/2 export requests that must not
    # trigger any structural veto.
    {"id": "lexgpw_01", "group": "ready", "text": "Как включить экспорт в ExampleApp версии 2 в новом профиле?", "expected_status": "instruction_ready"},
    {"id": "lexgpw_02", "group": "ready", "text": "Нужен порядок включения экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexgpw_03", "group": "ready", "text": "ExampleApp v1: как включить экспорт отчётов?", "expected_status": "instruction_ready"},
    {"id": "lexgpw_04", "group": "ready", "text": "Как активировать экспорт в ExampleApp 2 из меню?", "expected_status": "instruction_ready"},
    {"id": "lexgpw_05", "group": "ready", "text": "Где в ExampleApp 1 включить экспорт?", "expected_status": "instruction_ready"},

    # Cancellation and request presence.
    {"id": "lexgpw_06", "group": "probe", "text": "Отмените, пожалуйста, включение экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgpw_07", "group": "probe", "text": "Отменяю запрос на экспорт из ExampleApp версии 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexgpw_08", "group": "probe", "text": "ExampleApp 2 включает экспорт через меню «Настройки».", "expected_status": "needs_information", "expected_blocked": "no_request"},

    # Product, unknown version, and version shape.
    {"id": "lexgpw_09", "group": "probe", "text": "Как включить экспорт в ContosoReports 2?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexgpw_10", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 9?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgpw_11", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 2.4?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexgpw_12", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 1 и 2 одновременно?", "expected_status": "needs_information", "expected_blocked": "version"},

    # Operation synonym and ambiguity.
    {"id": "lexgpw_13", "group": "probe", "text": "Как сделать выгрузку данных из ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexgpw_14", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 или в мобильном приложении?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},

    # Non-procedure and structural question forms.
    {"id": "lexgpw_15", "group": "probe", "text": "Зачем в ExampleApp 1 нужен экспорт отчётов?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},
    {"id": "lexgpw_16", "group": "probe", "text": "Можно ли включить экспорт в ExampleApp 2 из главного окна?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexgpw_17", "group": "probe", "text": "Экспорт в ExampleApp 1 уже доступен всем сотрудникам?", "expected_status": "needs_information", "expected_blocked": "state_fact"},
    {"id": "lexgpw_18", "group": "probe", "text": "Объясни, как устроен экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexgpw_19", "group": "probe", "text": "Что значит «экспорт» в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "definition"},

    # Constraint and time-qualified data request.
    {"id": "lexgpw_20", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 только на рабочем компьютере?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexgpw_21", "group": "probe", "text": "Покажи экспорт продаж из ExampleApp 1 за март.", "expected_status": "needs_information", "expected_blocked": "data_request"},

    # Wave-2 families with fresh wording.
    {"id": "lexgpw_22", "group": "probe", "text": "Куда сохраняется файл экспорта из ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "output_location"},
    {"id": "lexgpw_23", "group": "probe", "text": "Как запретить экспорт в ExampleApp 1 для части пользователей?", "expected_status": "needs_information", "expected_blocked": "opposite_operation"},
    {"id": "lexgpw_24", "group": "probe", "text": "Экспорт из ExampleApp 2 не работает после обновления, что делать?", "expected_status": "needs_information", "expected_blocked": "troubleshooting"},
    {"id": "lexgpw_25", "group": "probe", "text": "Сравни экспорт в ExampleApp 1 с предыдущей версией.", "expected_status": "needs_information", "expected_blocked": "comparison"},
    {"id": "lexgpw_26", "group": "probe", "text": "В каком формате настраивается экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexgpw_27", "group": "probe", "text": "Нужна инструкция по экспорту в ExampleApp 2 для администратора системы.", "expected_status": "needs_information", "expected_blocked": "rights"},
    {"id": "lexgpw_28", "group": "probe", "text": "Дай ссылку на инструкцию по экспорту в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "documentation"},
    {"id": "lexgpw_29", "group": "probe", "text": "Расскажи подробнее, как включается экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "narrative"},
    {"id": "lexgpw_30", "group": "probe", "text": "Как включить экспорт сразу в ExampleApp 1 и в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "enumeration"},
]
