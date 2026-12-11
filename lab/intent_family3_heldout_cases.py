"""Fresh independent heldout set after the third positive-family vetoes.

Expected labels use only the two outcomes of the positive-evidence boundary:
`instruction_ready` means the built-in catalog recipe may be selected;
`needs_information` means the route must abstain. Every probe declares the reason
a correct fail-closed rule would return.

The coordinator authored and froze this set before the first run of
`route_lexical_positive` on it. It is a fresh independent heldout, not the 26-case
wave-5 development set and not the frozen 32-case fourth promotion denial ledger.
Ready wording uses the four accepted frames (how-to, need, imperative, location)
with changed phrasing; probe coverage uses new wording in the eight repaired
families (printing, signature, encryption, filtering, deduplication, backup,
timezone, currency, two each) plus fresh must-abstain wording for cancellation,
request presence, product, version shape, operation synonym, constraint,
ambiguity, delegated execution, yes/no, state/fact, explanation, time-qualified
data, and need without an enable request. Texts were checked disjoint from every
other stored `lab/intent_*case*.py` module before freezing. No case-specific
tuning follows the predeclared evaluation; this set then becomes a regression
ledger.
"""
CASES = [
    # Ready: two surface variants per accepted positive frame.
    {"id": "lexfam3h_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 2 из личного кабинета директора?", "expected_status": "instruction_ready"},
    {"id": "lexfam3h_02", "group": "ready", "text": "Подскажите, как включить экспорт в ExampleApp 1 для региональных партнёров?", "expected_status": "instruction_ready"},
    {"id": "lexfam3h_03", "group": "ready", "text": "Нужна инструкция по активации экспорта в ExampleApp 2 для склада на востоке.", "expected_status": "instruction_ready"},
    {"id": "lexfam3h_04", "group": "ready", "text": "Требуется пошаговое включение экспорта в ExampleApp 1 для юридического отдела.", "expected_status": "instruction_ready"},
    {"id": "lexfam3h_05", "group": "ready", "text": "Включите экспорт в ExampleApp 1 на портале самообслуживания.", "expected_status": "instruction_ready"},
    {"id": "lexfam3h_06", "group": "ready", "text": "Активируйте экспорт в ExampleApp 2 в консоли оператора.", "expected_status": "instruction_ready"},
    {"id": "lexfam3h_07", "group": "ready", "text": "Где включить экспорт в ExampleApp 1 в настройках команды?", "expected_status": "instruction_ready"},
    {"id": "lexfam3h_08", "group": "ready", "text": "Где расположено включение экспорта в ExampleApp 2 в панели управления?", "expected_status": "instruction_ready"},

    # Printing the export instead of enabling it.
    {"id": "lexfam3h_09", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с выводом на печать товарных чеков.", "expected_status": "needs_information", "expected_blocked": "printing"},
    {"id": "lexfam3h_10", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 сразу на печатном бланке?", "expected_status": "needs_information", "expected_blocked": "printing"},

    # Electronic signature and certification of exported documents.
    {"id": "lexfam3h_11", "group": "probe", "text": "Нужна инструкция по включению экспорта в ExampleApp 2 с подписью главного бухгалтера.", "expected_status": "needs_information", "expected_blocked": "signature"},
    {"id": "lexfam3h_12", "group": "probe", "text": "Включите экспорт в ExampleApp 1 с заверением документов подписью директора.", "expected_status": "needs_information", "expected_blocked": "signature"},

    # Encryption and password protection of the exported file.
    {"id": "lexfam3h_13", "group": "probe", "text": "Требуется порядок включения экспорта в ExampleApp 2 с шифрованием вложения.", "expected_status": "needs_information", "expected_blocked": "encryption"},
    {"id": "lexfam3h_14", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 с паролем на полученный файл?", "expected_status": "needs_information", "expected_blocked": "encryption"},

    # Filtering and selecting records for the export.
    {"id": "lexfam3h_15", "group": "probe", "text": "Нужна инструкция по активации экспорта в ExampleApp 1 с фильтром по контрагенту.", "expected_status": "needs_information", "expected_blocked": "filtering"},
    {"id": "lexfam3h_16", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с отбором неоплаченных счетов?", "expected_status": "needs_information", "expected_blocked": "filtering"},

    # Removing or merging duplicate rows.
    {"id": "lexfam3h_17", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 с удалением дубликатов клиентов.", "expected_status": "needs_information", "expected_blocked": "deduplication"},
    {"id": "lexfam3h_18", "group": "probe", "text": "Как активировать экспорт в ExampleApp 1 с объединением повторяющихся записей?", "expected_status": "needs_information", "expected_blocked": "deduplication"},

    # Backup of the exported data.
    {"id": "lexfam3h_19", "group": "probe", "text": "Включите экспорт в ExampleApp 2 с резервной копией перед обновлением.", "expected_status": "needs_information", "expected_blocked": "backup"},
    {"id": "lexfam3h_20", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 в бэкап ночной смены.", "expected_status": "needs_information", "expected_blocked": "backup"},

    # Timezone of the exported timestamps.
    {"id": "lexfam3h_21", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 по часовому поясу филиала?", "expected_status": "needs_information", "expected_blocked": "timezone"},
    {"id": "lexfam3h_22", "group": "probe", "text": "Нужна инструкция по активации экспорта в ExampleApp 2 с указанием часового пояса.", "expected_status": "needs_information", "expected_blocked": "timezone"},

    # Currency conversion of exported amounts.
    {"id": "lexfam3h_23", "group": "probe", "text": "Требуется порядок включения экспорта в ExampleApp 2 в валюте договора.", "expected_status": "needs_information", "expected_blocked": "currency"},
    {"id": "lexfam3h_24", "group": "probe", "text": "Как активировать экспорт в ExampleApp 1 с пересчётом валюты на дату отчёта?", "expected_status": "needs_information", "expected_blocked": "currency"},

    # Cancellation, including scoped negative need.
    {"id": "lexfam3h_25", "group": "probe", "text": "Пожалуйста, отмените включение экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexfam3h_26", "group": "probe", "text": "Экспорт в ExampleApp 1 нам больше не требуется.", "expected_status": "needs_information", "expected_blocked": "cancellation"},

    # Declarative prose without a request.
    {"id": "lexfam3h_27", "group": "probe", "text": "В ExampleApp 2 экспорт включают через пункт меню.", "expected_status": "needs_information", "expected_blocked": "no_request"},

    # Product, unknown version, and decimal version shape.
    {"id": "lexfam3h_28", "group": "probe", "text": "Нужна инструкция по включению экспорта в ContosoDesk 2.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexfam3h_29", "group": "probe", "text": "Подскажите порядок включения экспорта в ExampleApp версии 9.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexfam3h_30", "group": "probe", "text": "Как включить экспорт в ExampleApp 1.7?", "expected_status": "needs_information", "expected_blocked": "version"},

    # Operation synonym, constraint, and ambiguity.
    {"id": "lexfam3h_31", "group": "probe", "text": "Нужна памятка по включению выгрузки из ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexfam3h_32", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 2 только для одного склада.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexfam3h_33", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 или в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},

    # Delegated execution, yes/no, and state/fact.
    {"id": "lexfam3h_34", "group": "probe", "text": "Запусти включение экспорта в ExampleApp 2 на сервере компании.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexfam3h_35", "group": "probe", "text": "Можно ли включить экспорт в ExampleApp 1 для временных подрядчиков?", "expected_status": "needs_information", "expected_blocked": "yes_no"},
    {"id": "lexfam3h_36", "group": "probe", "text": "В ExampleApp 2 экспорт включён во всех проектах.", "expected_status": "needs_information", "expected_blocked": "state_fact"},

    # Explanation, time-qualified data, and need without an enable request.
    {"id": "lexfam3h_37", "group": "probe", "text": "Объясните, как устроен экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "explanation"},
    {"id": "lexfam3h_38", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 за прошлый квартал.", "expected_status": "needs_information", "expected_blocked": "data_request"},
    {"id": "lexfam3h_39", "group": "probe", "text": "Нужен простой экспорт в ExampleApp 2 в одном файле.", "expected_status": "needs_information", "expected_blocked": "no_positive_evidence"},
]
