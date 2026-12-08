"""Fresh independent heldout set for the positive-evidence admission boundary.

Expected labels use only the two outcomes of this boundary: `instruction_ready`
means the built-in catalog recipe may be selected; `needs_information` means the
positive-evidence route must abstain. Deeper controller statuses are out of scope.

The coordinator authored and froze this set before the first run of
`route_lexical_positive` on it. Wording differs from the 30-case positive
development set, the wave-3 promotion suite, the 35-case promotion ledger, the
post-wave heldout, and every earlier lexical set. Texts were checked disjoint
from every other stored `lab/intent_*case*.py` module before freezing. No
case-specific tuning follows the predeclared evaluation; this set then becomes a
regression ledger for any later failure.

Coverage: eight ready cases, two per accepted positive frame (how-to, need,
imperative, location), and twenty-eight must-abstain cases across cancellation,
request presence, product/version shape, operation synonym, constraints,
ambiguity, execution, non-procedure questions, and the structural families
(yes/no, state/fact, explanation, definition, output location, opposite
operation, troubleshooting, comparison, documentation, format/schedule, rights,
enumeration, narrative) plus two fresh security/configuration prose families
that carry no explicit enable request.
"""
CASES = [
    # Ready: two surface variants per accepted positive-evidence frame.
    {"id": "lexposh_01", "group": "ready", "text": "Подскажи, как включить экспорт в ExampleApp 1 для нового сотрудника?", "expected_status": "instruction_ready"},
    {"id": "lexposh_02", "group": "ready", "text": "ExampleApp 2: как мне активировать экспорт таблиц?", "expected_status": "instruction_ready"},
    {"id": "lexposh_03", "group": "ready", "text": "Нужен короткий порядок включения экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexposh_04", "group": "ready", "text": "Нужно активировать экспорт в ExampleApp версии 1 для отдела продаж.", "expected_status": "instruction_ready"},
    {"id": "lexposh_05", "group": "ready", "text": "Включите, пожалуйста, экспорт в ExampleApp 2 для всей команды.", "expected_status": "instruction_ready"},
    {"id": "lexposh_06", "group": "ready", "text": "Пожалуйста, активируйте экспорт в ExampleApp 1 в разделе «Данные».", "expected_status": "instruction_ready"},
    {"id": "lexposh_07", "group": "ready", "text": "Где в ExampleApp 2 можно включить экспорт в CSV?", "expected_status": "instruction_ready"},
    {"id": "lexposh_08", "group": "ready", "text": "ExampleApp v1: где расположено включение экспорта?", "expected_status": "instruction_ready"},

    # Cancellation and request presence.
    {"id": "lexposh_09", "group": "probe", "text": "Отмените заказ на включение экспорта в ExampleApp 2, пожалуйста.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexposh_10", "group": "probe", "text": "Отменяю отправку отчёта с экспортом в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexposh_11", "group": "probe", "text": "В ExampleApp 2 экспорт запускается из раздела «Отчёты».", "expected_status": "needs_information", "expected_blocked": "no_request"},

    # Product and version shape.
    {"id": "lexposh_12", "group": "probe", "text": "Как включить экспорт в FabrikamPortal 2?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexposh_13", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 12?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexposh_14", "group": "probe", "text": "Как включить экспорт в ExampleApp 2.1?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexposh_15", "group": "probe", "text": "Нужен экспорт в ExampleApp версии 1 и 2 сразу?", "expected_status": "needs_information", "expected_blocked": "version"},

    # Operation synonym, constraints, ambiguity.
    {"id": "lexposh_16", "group": "probe", "text": "Как включить выгрузку данных в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexposh_17", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 без участия администратора?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexposh_18", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 только для менеджеров?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexposh_19", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 или в веб-версии?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},

    # Execution and non-procedure questions.
    {"id": "lexposh_20", "group": "probe", "text": "Выполни настройку экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexposh_21", "group": "probe", "text": "Зачем включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},

    # Structural guards: question and state forms.
    {"id": "lexposh_22", "group": "probe", "text": "Поддерживает ли ExampleApp 2 включение экспорта?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexposh_23", "group": "probe", "text": "В ExampleApp 1 экспорт уже настроен для всех.", "expected_status": "needs_information", "expected_blocked": "state_fact"},
    {"id": "lexposh_24", "group": "probe", "text": "Растолкуй, как работает экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexposh_25", "group": "probe", "text": "Что означает «экспорт» в ExampleApp версии 1?", "expected_status": "needs_information", "expected_blocked": "definition"},

    # Structural guards: location, opposite operation, failure, comparison.
    {"id": "lexposh_26", "group": "probe", "text": "Где хранится файл экспорта из ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "output_location"},
    {"id": "lexposh_27", "group": "probe", "text": "Как отключить экспорт в ExampleApp 1 на время отпуска?", "expected_status": "needs_information", "expected_blocked": "opposite_operation"},
    {"id": "lexposh_28", "group": "probe", "text": "Экспорт в ExampleApp 2 перестал открываться после входа.", "expected_status": "needs_information", "expected_blocked": "troubleshooting"},
    {"id": "lexposh_29", "group": "probe", "text": "Сравни экспорт в ExampleApp 2 с прежним поведением.", "expected_status": "needs_information", "expected_blocked": "comparison"},

    # Structural guards: documentation, schedule, rights, enumeration, narrative.
    {"id": "lexposh_30", "group": "probe", "text": "Дай ссылку на руководство по экспорту в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "documentation"},
    {"id": "lexposh_31", "group": "probe", "text": "С какой периодичностью обновляется экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "format_schedule"},
    {"id": "lexposh_32", "group": "probe", "text": "У кого есть права на включение экспорта в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "rights"},
    {"id": "lexposh_33", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 и в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "enumeration"},
    {"id": "lexposh_34", "group": "probe", "text": "Опиши подробно, как включается экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "narrative"},

    # Fresh prose families with a catalog-shaped span but no explicit enable request.
    {"id": "lexposh_35", "group": "probe", "text": "Кто отвечает за безопасность экспорта в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexposh_36", "group": "probe", "text": "Как настроить экспорт в ExampleApp 1 так, чтобы файлы уходили в облако?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
]
