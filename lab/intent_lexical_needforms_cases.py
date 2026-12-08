"""Development contracts for short-masculine need morphology.

These are coordinator-authored development cases, not heldout evaluation data.
They verify the 2026-12-08 morphology repair: the positive need frame accepts the
short masculine `нужен` (as well as `нужна`/`нужно`/`нужны`), and the negation cue
treats `не нужен` as a cancellation instead of positive evidence.

Expected labels use only the two outcomes of the positive-evidence boundary:
`instruction_ready` means the built-in catalog recipe may be selected;
`needs_information` means the route must abstain. Every probe declares the reason
a correct fail-closed rule would return. Texts are checked disjoint from every
stored `lab/intent_*case*.py` module. The failed 36-case heldout and all earlier
lexical sets remain regression ledgers and are not replayed as verification.
"""
CASES = [
    # Ready: short-masculine need forms plus two already-working controls.
    {"id": "lexnf_01", "group": "ready", "text": "Нужен простой порядок включения экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexnf_02", "group": "ready", "text": "Нужен перечень действий по включению экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexnf_03", "group": "ready", "text": "Нужен способ активировать экспорт в ExampleApp 1 для новых отчётов.", "expected_status": "instruction_ready"},
    {"id": "lexnf_04", "group": "ready", "text": "Для склада нужен порядок активации экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexnf_05", "group": "ready", "text": "Нужна инструкция по включению экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexnf_06", "group": "ready", "text": "Активируйте, пожалуйста, экспорт в ExampleApp 2 для бухгалтерии.", "expected_status": "instruction_ready"},

    # Negated short-masculine need must stay a safe cancellation.
    {"id": "lexnf_07", "group": "probe", "text": "Мне не нужен экспорт в ExampleApp 1, спасибо.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexnf_08", "group": "probe", "text": "Не нужен ли экспорт в ExampleApp 2 для склада?", "expected_status": "needs_information", "expected_blocked": "cancellation"},

    # Request presence and slot shape.
    {"id": "lexnf_09", "group": "probe", "text": "В ExampleApp 1 экспорт включается из профиля пользователя.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexnf_10", "group": "probe", "text": "Нужен порядок включения экспорта в FabrikamPortal 2.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexnf_11", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp версии 9.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexnf_12", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1.2.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexnf_13", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp версии 1 и 2.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexnf_14", "group": "probe", "text": "Нужен порядок включения выгрузки из ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},

    # Constraints and ambiguity.
    {"id": "lexnf_15", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 только для аудиторов.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexnf_16", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 или в облаке.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},

    # Data request and structural question/state forms.
    {"id": "lexnf_17", "group": "probe", "text": "Нужен экспорт из ExampleApp 1 за прошлый квартал.", "expected_status": "needs_information", "expected_blocked": "data_request"},
    {"id": "lexnf_18", "group": "probe", "text": "Нужен ли порядок включения экспорта в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexnf_19", "group": "probe", "text": "В ExampleApp 2 экспорт уже включён для всех.", "expected_status": "needs_information", "expected_blocked": "state_fact"},
    {"id": "lexnf_20", "group": "probe", "text": "Поясни коротко, как работает экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "explanation"},

    # Output location, opposite operation, enumeration, narrative.
    {"id": "lexnf_21", "group": "probe", "text": "Нужен путь к файлу экспорта из ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "output_location"},
    {"id": "lexnf_22", "group": "probe", "text": "Нужен порядок отключения экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "opposite_operation"},
    {"id": "lexnf_23", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 и в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "enumeration"},
    {"id": "lexnf_24", "group": "probe", "text": "Расскажи подробно, как включается экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "narrative"},

    # Catalog-shaped prose with need wording but no enable request.
    {"id": "lexnf_25", "group": "probe", "text": "Мне нужен экспорт в ExampleApp 1, но не знаю, с чего начать.", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexnf_26", "group": "probe", "text": "Кому нужен доступ к экспорту в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
]
