"""Frozen fourth promotion-review suite for `route_lexical_positive`.

Expected labels use only the two outcomes of the positive-evidence boundary:
`instruction_ready` means the built-in catalog export-enable recipe may be
selected; `needs_information` means the route must abstain. Every probe declares
the semantic family a correct fail-closed rule should report.

The coordinator authored and froze this suite before the first run of the route
on it. It is a promotion review suite, not a heldout and not a development set:
the probes cover eight semantic families absent from every earlier stored
`lab/intent_*case*.py` module (printing, signature, encryption, filtering,
deduplication, backup, timezone, currency), each embedding an accepted positive
frame plus literal ExampleApp/version/export spans while asking for something
other than the built-in export-enable recipe. No case-specific tuning follows
the predeclared run; this suite then becomes a regression ledger.
"""
CASES = [
    # Ready: six surface variants across the accepted how-to, need, imperative
    # and location frames.
    {"id": "lexw4_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 из раздела продаж?", "expected_status": "instruction_ready"},
    {"id": "lexw4_02", "group": "ready", "text": "Где включить экспорт в ExampleApp 2 в новом меню?", "expected_status": "instruction_ready"},
    {"id": "lexw4_03", "group": "ready", "text": "Нужна пошаговая инструкция для включения экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexw4_04", "group": "ready", "text": "Требуется порядок включения экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexw4_05", "group": "ready", "text": "Включите экспорт в ExampleApp 2 для розничного отдела.", "expected_status": "instruction_ready"},
    {"id": "lexw4_06", "group": "ready", "text": "Подскажите, где расположено включение экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},

    # Regression controls whose route reason is already claimed.
    {"id": "lexw4_07", "group": "regression", "text": "Пожалуйста, отмените активацию экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexw4_08", "group": "regression", "text": "Нужно отменить настройку экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexw4_09", "group": "regression", "text": "В ExampleApp 2 экспорт включают из меню параметров.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexw4_10", "group": "regression", "text": "Нужна инструкция по включению экспорта в NorthwindApp 3.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexw4_11", "group": "regression", "text": "Как включить экспорт в ExampleApp 8?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexw4_12", "group": "regression", "text": "Нужна инструкция по включению экспорта в ExampleApp 2.1.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexw4_13", "group": "regression", "text": "Где включить выгрузку в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexw4_14", "group": "regression", "text": "Нужно включить экспорт в ExampleApp 2 только для бухгалтерии.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexw4_15", "group": "regression", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 или 2.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexw4_16", "group": "regression", "text": "Сам включи экспорт в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "execution"},

    # Printing the export instead of enabling it.
    {"id": "lexw4_17", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 с печатью отчёта продаж.", "expected_status": "needs_information", "expected_blocked": "printing"},
    {"id": "lexw4_18", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с распечаткой накладных?", "expected_status": "needs_information", "expected_blocked": "printing"},

    # Electronic signature and certification of exported documents.
    {"id": "lexw4_19", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с электронной подписью.", "expected_status": "needs_information", "expected_blocked": "signature"},
    {"id": "lexw4_20", "group": "probe", "text": "Включите экспорт в ExampleApp 2 с заверением документов подписью.", "expected_status": "needs_information", "expected_blocked": "signature"},

    # Encryption and password protection of the exported file.
    {"id": "lexw4_21", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 с шифрованием файла?", "expected_status": "needs_information", "expected_blocked": "encryption"},
    {"id": "lexw4_22", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 2 с паролем на файл.", "expected_status": "needs_information", "expected_blocked": "encryption"},

    # Filtering and selecting records for the export.
    {"id": "lexw4_23", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 с фильтром по дате создания.", "expected_status": "needs_information", "expected_blocked": "filtering"},
    {"id": "lexw4_24", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с отбором только оплаченных счетов?", "expected_status": "needs_information", "expected_blocked": "filtering"},

    # Removing or merging duplicate rows.
    {"id": "lexw4_25", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с удалением дубликатов.", "expected_status": "needs_information", "expected_blocked": "deduplication"},
    {"id": "lexw4_26", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с объединением повторяющихся строк?", "expected_status": "needs_information", "expected_blocked": "deduplication"},

    # Backup and restore of exported data.
    {"id": "lexw4_27", "group": "probe", "text": "Включите экспорт в ExampleApp 1 с резервным копированием перед выгрузкой.", "expected_status": "needs_information", "expected_blocked": "backup"},
    {"id": "lexw4_28", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с резервной копией в конце дня?", "expected_status": "needs_information", "expected_blocked": "backup"},

    # Timezone of the exported timestamps.
    {"id": "lexw4_29", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 по часовому поясу клиента.", "expected_status": "needs_information", "expected_blocked": "timezone"},
    {"id": "lexw4_30", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с учётом часового пояса?", "expected_status": "needs_information", "expected_blocked": "timezone"},

    # Currency conversion of exported amounts.
    {"id": "lexw4_31", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 в валюте договора.", "expected_status": "needs_information", "expected_blocked": "currency"},
    {"id": "lexw4_32", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с пересчётом валюты?", "expected_status": "needs_information", "expected_blocked": "currency"},
]
