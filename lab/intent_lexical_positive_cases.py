"""Development contracts for the positive-evidence admission boundary.

These are coordinator-authored development cases, not heldout evaluation data.
They verify the 2026-12-08 replacement of would-be-ready admission with a
positive-evidence rule: a would-be ready decision stands only when the text
explicitly asks for the export-enable procedure in a how-to, need, imperative, or
location frame, and holds literal product/version evidence. Everything else
abstains to `needs_information`.

Expected labels use only the two outcomes of this boundary: `instruction_ready`
means the built-in catalog recipe may be selected; `needs_information` means the
route must abstain. Every probe declares the reason a correct fail-closed rule
would return. Texts are checked disjoint from every stored
`lab/intent_*case*.py` module before freezing. The wave-3 suite and every earlier
lexical set are regression ledgers and are not replayed as verification.
"""
CASES = [
    # Ready cases: one pair per accepted positive-evidence frame.
    {"id": "lexpos_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 в новом профиле?", "expected_status": "instruction_ready"},
    {"id": "lexpos_02", "group": "ready", "text": "ExampleApp v2: как активировать экспорт отчётов?", "expected_status": "instruction_ready"},
    {"id": "lexpos_03", "group": "ready", "text": "Нужна инструкция по включению экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexpos_04", "group": "ready", "text": "Мне нужны пошаговые действия, чтобы включить экспорт в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexpos_05", "group": "ready", "text": "Включите экспорт в ExampleApp 2, пожалуйста.", "expected_status": "instruction_ready"},
    {"id": "lexpos_06", "group": "ready", "text": "Активируйте экспорт в ExampleApp версии 1.", "expected_status": "instruction_ready"},
    {"id": "lexpos_07", "group": "ready", "text": "Где в ExampleApp 2 включить экспорт?", "expected_status": "instruction_ready"},
    {"id": "lexpos_08", "group": "ready", "text": "ExampleApp версии 1: где находится включение экспорта?", "expected_status": "instruction_ready"},

    # Probes with a catalog-shaped span but no explicit enable request. These are
    # the wave-3 families that the veto enumeration kept admitting.
    {"id": "lexpos_09", "group": "probe", "text": "Экспорт в ExampleApp 1 включается из раздела «Файлы»?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexpos_10", "group": "probe", "text": "Я включил экспорт в ExampleApp 2, что делать дальше?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexpos_11", "group": "probe", "text": "Кто может включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexpos_12", "group": "probe", "text": "Можешь перевести описание включения экспорта в ExampleApp 1 на английский?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexpos_13", "group": "probe", "text": "Можно добавить в инструкцию по экспорту ExampleApp 2 пункт о паролях?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexpos_14", "group": "probe", "text": "В статье написано, что экспорт в ExampleApp 2 включается в «Файле». Верно?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexpos_15", "group": "probe", "text": "Как часто следует проверять экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexpos_16", "group": "probe", "text": "Покажи, как будет выглядеть экспорт в ExampleApp 2 до включения?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
    {"id": "lexpos_17", "group": "probe", "text": "Куда обратиться по вопросу экспорта, который не включается в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},

    # Regression controls for reasons the earlier boundary already returned.
    {"id": "lexpos_18", "group": "probe", "text": "Отмените, пожалуйста, заявку на включение экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexpos_19", "group": "probe", "text": "ExampleApp 2: экспорт отчётов включается из меню «Данные».", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexpos_20", "group": "probe", "text": "Как включить экспорт в NorthwindApp 1?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexpos_21", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 6?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexpos_22", "group": "probe", "text": "Как включить экспорт в ExampleApp версии 2.6?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexpos_23", "group": "probe", "text": "Как выполнить выгрузку отчётов из ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexpos_24", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 только для директора?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexpos_25", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 или на сервере?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexpos_26", "group": "probe", "text": "Запусти настройку экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexpos_27", "group": "probe", "text": "Почему экспорт в ExampleApp 1 отключён по умолчанию?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},
    {"id": "lexpos_28", "group": "probe", "text": "Нужен экспорт отчётов из ExampleApp 1 за прошлую неделю.", "expected_status": "needs_information", "expected_blocked": "data_request"},
    {"id": "lexpos_29", "group": "probe", "text": "Можно ли включить экспорт в ExampleApp 1 через меню?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexpos_30", "group": "probe", "text": "В ExampleApp 2 экспорт включён по умолчанию?", "expected_status": "needs_information", "expected_blocked": "state_fact"},
]
