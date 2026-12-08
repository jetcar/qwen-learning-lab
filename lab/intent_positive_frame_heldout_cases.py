"""Fresh independent heldout set after the positive-frame guard development.

Expected labels use only the two outcomes of the positive-evidence boundary:
`instruction_ready` means the built-in catalog recipe may be selected;
`needs_information` means the route must abstain. Every probe declares the reason
a correct fail-closed rule would return.

The coordinator authored and froze this set before the first run of
`route_lexical_positive` on it. It is a fresh independent heldout, not the 26-case
positive-frame development set and not the 32-case promotion denial ledger. Ready
wording uses the four accepted frames (how-to, need, imperative, location); probe
coverage uses changed wording in the ten repaired families (policy/timing,
frequency, purpose, conditions, ownership, preview, confirmation, audit,
eligibility, dependency, two each) plus fresh must-abstain wording for
cancellation, request presence, product, version shape, operation synonym,
constraint, ambiguity, delegated execution, yes/no, state/fact, explanation, time
qualified data, and need without an enable request. Texts were checked disjoint
from every other stored `lab/intent_*case*.py` module before freezing. No
case-specific tuning follows the predeclared evaluation; this set then becomes a
regression ledger.
"""
CASES = [
    # Ready: two surface variants per accepted positive frame.
    {"id": "lexpfh_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 для нового подразделения?", "expected_status": "instruction_ready"},
    {"id": "lexpfh_02", "group": "ready", "text": "Подскажите, как включить экспорт в ExampleApp 2 для склада?", "expected_status": "instruction_ready"},
    {"id": "lexpfh_03", "group": "ready", "text": "Мне нужен порядок включения экспорта в ExampleApp 1 для бухгалтерии.", "expected_status": "instruction_ready"},
    {"id": "lexpfh_04", "group": "ready", "text": "Нужна инструкция по включению экспорта в ExampleApp 2 для новых сотрудников.", "expected_status": "instruction_ready"},
    {"id": "lexpfh_05", "group": "ready", "text": "Включите экспорт в ExampleApp 1 для отдела продаж.", "expected_status": "instruction_ready"},
    {"id": "lexpfh_06", "group": "ready", "text": "Активируйте экспорт отчётов в ExampleApp 2, пожалуйста.", "expected_status": "instruction_ready"},
    {"id": "lexpfh_07", "group": "ready", "text": "Где включить экспорт в ExampleApp 1 в новом интерфейсе?", "expected_status": "instruction_ready"},
    {"id": "lexpfh_08", "group": "ready", "text": "Где находится включение экспорта в ExampleApp 2 в настройках профиля?", "expected_status": "instruction_ready"},

    # Policy/timing: an accepted need frame plus a when question.
    {"id": "lexpfh_09", "group": "probe", "text": "Когда нужно включать экспорт в ExampleApp 2 согласно регламенту?", "expected_status": "needs_information", "expected_blocked": "policy_timing"},
    {"id": "lexpfh_10", "group": "probe", "text": "В какое время нужно включать экспорт в ExampleApp 1 для склада?", "expected_status": "needs_information", "expected_blocked": "policy_timing"},

    # Frequency: two changed frequency phrasings.
    {"id": "lexpfh_11", "group": "probe", "text": "Как часто нужно включать экспорт в ExampleApp 2 для отчётности?", "expected_status": "needs_information", "expected_blocked": "frequency"},
    {"id": "lexpfh_12", "group": "probe", "text": "С какой частотой нужно включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "frequency"},

    # Purpose.
    {"id": "lexpfh_13", "group": "probe", "text": "С какой целью нужно включать экспорт в ExampleApp 2 для отчётов?", "expected_status": "needs_information", "expected_blocked": "purpose"},
    {"id": "lexpfh_14", "group": "probe", "text": "В каких целях нужно включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "purpose"},

    # Conditions of use.
    {"id": "lexpfh_15", "group": "probe", "text": "В каких случаях требуется включать экспорт в ExampleApp 1 для склада?", "expected_status": "needs_information", "expected_blocked": "conditions"},
    {"id": "lexpfh_16", "group": "probe", "text": "При каких условиях требуется включать экспорт в ExampleApp 2 для склада?", "expected_status": "needs_information", "expected_blocked": "conditions"},

    # Ownership: an accepted how-to frame embedded in an ownership question.
    {"id": "lexpfh_17", "group": "probe", "text": "Кто отвечает за порядок, как включить экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "ownership"},
    {"id": "lexpfh_18", "group": "probe", "text": "Кому принадлежит инструкция, как включить экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "ownership"},

    # Preview.
    {"id": "lexpfh_19", "group": "probe", "text": "Нужно увидеть, как будет выглядеть включение экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "preview"},
    {"id": "lexpfh_20", "group": "probe", "text": "Мне нужен предварительный просмотр включения экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "preview"},

    # Confirmation.
    {"id": "lexpfh_21", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 2 строго по этой инструкции.", "expected_status": "needs_information", "expected_blocked": "confirmation"},
    {"id": "lexpfh_22", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 именно в этом порядке.", "expected_status": "needs_information", "expected_blocked": "confirmation"},

    # Audit log.
    {"id": "lexpfh_23", "group": "probe", "text": "Мне нужна история включения экспорта в ExampleApp 2 по этому отделу.", "expected_status": "needs_information", "expected_blocked": "audit"},
    {"id": "lexpfh_24", "group": "probe", "text": "Нужно посмотреть журнал включения экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "audit"},

    # Eligibility.
    {"id": "lexpfh_25", "group": "probe", "text": "Кому нужно включать экспорт в ExampleApp 1 по должности?", "expected_status": "needs_information", "expected_blocked": "eligibility"},
    {"id": "lexpfh_26", "group": "probe", "text": "Нужно понять, какие роли могут включать экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "eligibility"},

    # Prerequisite/dependency.
    {"id": "lexpfh_27", "group": "probe", "text": "Какие компоненты нужно установить до включения экспорта в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "dependency"},
    {"id": "lexpfh_28", "group": "probe", "text": "Нужно сначала настроить профиль, а затем включать экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "dependency"},

    # Short-masculine negation stays a safe cancellation.
    {"id": "lexpfh_29", "group": "probe", "text": "Экспорт из ExampleApp 2 нам больше не нужен, спасибо.", "expected_status": "needs_information", "expected_blocked": "cancellation"},

    # Declarative prose without a request.
    {"id": "lexpfh_30", "group": "probe", "text": "В ExampleApp 1 экспорт включается через меню профиля.", "expected_status": "needs_information", "expected_blocked": "no_request"},

    # Product and version shape.
    {"id": "lexpfh_31", "group": "probe", "text": "Требуется порядок включения экспорта в ContosoDesk 2.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexpfh_32", "group": "probe", "text": "Требуется порядок включения экспорта в ExampleApp версии 9.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexpfh_33", "group": "probe", "text": "Требуется порядок включения экспорта в ExampleApp 1.5.", "expected_status": "needs_information", "expected_blocked": "version"},

    # Operation synonym, constraint, and ambiguity.
    {"id": "lexpfh_34", "group": "probe", "text": "Требуется порядок включения выгрузки из ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexpfh_35", "group": "probe", "text": "Требуется порядок включения экспорта в ExampleApp 2 только для склада.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexpfh_36", "group": "probe", "text": "Требуется порядок включения экспорта в ExampleApp 1 или в облачном варианте.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},

    # Delegated execution, yes/no, and state/fact.
    {"id": "lexpfh_37", "group": "probe", "text": "Выполни включение экспорта в ExampleApp 1 за меня.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexpfh_38", "group": "probe", "text": "Можно ли включить экспорт в ExampleApp 1 для всей команды?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexpfh_39", "group": "probe", "text": "В ExampleApp 2 экспорт включён с прошлого месяца.", "expected_status": "needs_information", "expected_blocked": "state_fact"},

    # Explanation and a time-qualified data request.
    {"id": "lexpfh_40", "group": "probe", "text": "Как устроен экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexpfh_41", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 за прошлый квартал.", "expected_status": "needs_information", "expected_blocked": "data_request"},

    # Need wording without an explicit enable request.
    {"id": "lexpfh_42", "group": "probe", "text": "Нужен только сам экспорт в ExampleApp 2 для еженедельной отчётности.", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
]
