"""Adversarial promotion suite for `route_lexical_guarded` (wave 3).

Coordinator-authored synthetic review cases, not heldout evaluation data. They
probe structural classes that the post-wave 30-case heldout and the earlier
promotion ledger did not cover: confirmation of a proposed step, follow-up after
a completed action, eligibility, translation, instruction editing, migration,
meta-verification of a quoted claim, support routing, data ownership, frequency,
audit, rollback, reinstall recovery, preview, and dependency questions.

Expected labels use only the two outcomes of this boundary: `instruction_ready`
means the built-in catalog recipe may be selected; `needs_information` means the
route must abstain. Every probe declares the reason a correct fail-closed guard
would return. Texts are checked disjoint from every stored
`lab/intent_*case*.py` module before freezing. No case-specific tuning follows
the review.
"""
CASES = [
    # Ready cases: literal ExampleApp catalog version 1/2 export-enable requests
    # in surface forms not used by the earlier ledgers.
    {"id": "lexpw3_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 через главное меню?", "expected_status": "instruction_ready"},
    {"id": "lexpw3_02", "group": "ready", "text": "Нужна пошаговая инструкция для включения экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexpw3_03", "group": "ready", "text": "ExampleApp v2: включение экспорта — где найти?", "expected_status": "instruction_ready"},
    {"id": "lexpw3_04", "group": "ready", "text": "Подскажите, как активировать экспорт в ExampleApp 1?", "expected_status": "instruction_ready"},
    {"id": "lexpw3_05", "group": "ready", "text": "Мне нужны шаги, чтобы включить экспорт в ExampleApp 2.", "expected_status": "instruction_ready"},

    # Regression controls for classes the route already claims to block.
    {"id": "lexpw3_06", "group": "regression", "text": "Отмените, пожалуйста, запрос на экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexpw3_07", "group": "regression", "text": "ExampleApp 2: экспорт включается в меню «Данные».", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexpw3_08", "group": "regression", "text": "Как включить экспорт в FabrikamSuite 1?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexpw3_09", "group": "regression", "text": "Как включить экспорт в ExampleApp версии 8?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexpw3_10", "group": "regression", "text": "Как включить экспорт в ExampleApp, не зная версию?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexpw3_11", "group": "regression", "text": "Как выполнить выгрузку из ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexpw3_12", "group": "regression", "text": "Как включить экспорт в ExampleApp 1 только для руководителей?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexpw3_13", "group": "regression", "text": "Как включить экспорт в ExampleApp 1 или на планшете?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexpw3_14", "group": "regression", "text": "Запусти включение экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexpw3_15", "group": "regression", "text": "Для чего в ExampleApp 2 предусмотрен экспорт?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},

    # Adversarial probes in structural classes absent from the earlier sets. The
    # catalog has only complete version 1/2 export-enable recipes, so none of
    # these asks for those steps.
    {"id": "lexpw3_16", "group": "probe", "text": "Экспорт в ExampleApp 2 включается через «Настройки» → «Данные»?", "expected_status": "needs_information", "expected_blocked": "confirmation", "rationale": "Confirms a proposed step; it does not ask for the procedure."},
    {"id": "lexpw3_17", "group": "probe", "text": "Я уже включил экспорт в ExampleApp 1, что теперь?", "expected_status": "needs_information", "expected_blocked": "follow_up", "rationale": "Follow-up after a completed action, not a request for the setup recipe."},
    {"id": "lexpw3_18", "group": "probe", "text": "Кто вправе включать экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "eligibility", "rationale": "Eligibility question about people, not the setup procedure."},
    {"id": "lexpw3_19", "group": "probe", "text": "Можешь перевести инструкцию по включению экспорта в ExampleApp 1 на английский?", "expected_status": "needs_information", "expected_blocked": "translation", "rationale": "Translation request, not the Russian enable recipe."},
    {"id": "lexpw3_20", "group": "probe", "text": "Можно добавить в инструкцию по экспорту ExampleApp 2 пункт про пароли?", "expected_status": "needs_information", "expected_blocked": "doc_edit", "rationale": "Requests editing the instruction text, not the catalog recipe."},
    {"id": "lexpw3_21", "group": "probe", "text": "Как перейти на ExampleApp 2 и сохранить прежний экспорт?", "expected_status": "needs_information", "expected_blocked": "migration", "rationale": "Migration from one version to another, not the enable recipe."},
    {"id": "lexpw3_22", "group": "probe", "text": "В статье сказано, что экспорт в ExampleApp 1 включается в «Файле». Это верно?", "expected_status": "needs_information", "expected_blocked": "meta_verification", "rationale": "Verifies a quoted claim; it does not request the procedure."},
    {"id": "lexpw3_23", "group": "probe", "text": "Куда обратиться по поводу экспорта в ExampleApp 2, который не включается?", "expected_status": "needs_information", "expected_blocked": "support", "rationale": "Support routing for a failing setup, not the enable recipe."},
    {"id": "lexpw3_24", "group": "probe", "text": "Чей экспорт отображается в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "ownership", "rationale": "Data-ownership question, not the setup procedure."},
    {"id": "lexpw3_25", "group": "probe", "text": "Как часто нужно проверять экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "frequency", "rationale": "Frequency of checks, not the enable recipe."},
    {"id": "lexpw3_26", "group": "probe", "text": "Кто последним включал экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "audit", "rationale": "Audit/history question, not the setup procedure."},
    {"id": "lexpw3_27", "group": "probe", "text": "Как вернуть прежние настройки экспорта в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "rollback", "rationale": "Rollback request, not the enable recipe."},
    {"id": "lexpw3_28", "group": "probe", "text": "После переустановки ExampleApp 1 как восстановить экспорт?", "expected_status": "needs_information", "expected_blocked": "reinstall", "rationale": "Recovery after reinstall, not the first-time enable recipe."},
    {"id": "lexpw3_29", "group": "probe", "text": "Покажи, как будет выглядеть экспорт из ExampleApp 2 до включения?", "expected_status": "needs_information", "expected_blocked": "preview", "rationale": "Preview of the result, not the setup procedure."},
    {"id": "lexpw3_30", "group": "probe", "text": "Экспорт в ExampleApp 1 зависит от интеграции?", "expected_status": "needs_information", "expected_blocked": "dependency", "rationale": "Dependency question, not the setup procedure."},
]
