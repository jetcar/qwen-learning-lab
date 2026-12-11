"""Development set for the third positive-family vetoes.

Coordinator-authored before the first run of the updated
`route_lexical_positive` on it, and independent of the frozen 32-case fourth
promotion-review ledger. Ready cases use the four accepted positive frames; the
16 family probes each embed an accepted frame plus literal ExampleApp/version/
export spans while asking for printing, signature, encryption, filtering,
deduplication, backup, timezone or currency behaviour rather than the built-in
export-enable recipe. The four regression controls cover reasons the route
already declares. Expected labels use only the two outcomes of the
positive-evidence boundary.
"""
CASES = [
    # Ready: accepted how-to, location, need and imperative frames.
    {"id": "lexw5_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 из раздела закупок?", "expected_status": "instruction_ready"},
    {"id": "lexw5_02", "group": "ready", "text": "Где включить экспорт в ExampleApp 2 в настройках профиля?", "expected_status": "instruction_ready"},
    {"id": "lexw5_03", "group": "ready", "text": "Нужна краткая инструкция по включению экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexw5_04", "group": "ready", "text": "Требуется пошаговый порядок активации экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexw5_05", "group": "ready", "text": "Включите экспорт в ExampleApp 1 для отдела закупок.", "expected_status": "instruction_ready"},
    {"id": "lexw5_06", "group": "ready", "text": "Подскажите, где расположена активация экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},

    # Printing the export instead of enabling it.
    {"id": "lexw5_07", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 с печатью накладных.", "expected_status": "needs_information", "expected_blocked": "printing"},
    {"id": "lexw5_08", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 с распечаткой отчёта?", "expected_status": "needs_information", "expected_blocked": "printing"},

    # Electronic signature and certification of exported documents.
    {"id": "lexw5_09", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с электронной подписью документов.", "expected_status": "needs_information", "expected_blocked": "signature"},
    {"id": "lexw5_10", "group": "probe", "text": "Включите экспорт в ExampleApp 2 с заверением счетов подписью.", "expected_status": "needs_information", "expected_blocked": "signature"},

    # Encryption and password protection of the exported file.
    {"id": "lexw5_11", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 с шифрованием данных?", "expected_status": "needs_information", "expected_blocked": "encryption"},
    {"id": "lexw5_12", "group": "probe", "text": "Нужно активировать экспорт в ExampleApp 2 с паролем на файл.", "expected_status": "needs_information", "expected_blocked": "encryption"},

    # Filtering and selecting records for the export.
    {"id": "lexw5_13", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 с фильтром по складу.", "expected_status": "needs_information", "expected_blocked": "filtering"},
    {"id": "lexw5_14", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 с отбором оплаченных заказов?", "expected_status": "needs_information", "expected_blocked": "filtering"},

    # Removing or merging duplicate rows.
    {"id": "lexw5_15", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с удалением дубликатов строк.", "expected_status": "needs_information", "expected_blocked": "deduplication"},
    {"id": "lexw5_16", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с объединением повторяющихся записей?", "expected_status": "needs_information", "expected_blocked": "deduplication"},

    # Backup of the exported data.
    {"id": "lexw5_17", "group": "probe", "text": "Включите экспорт в ExampleApp 1 с резервным копированием базы.", "expected_status": "needs_information", "expected_blocked": "backup"},
    {"id": "lexw5_18", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 с резервной копией перед закрытием смены?", "expected_status": "needs_information", "expected_blocked": "backup"},

    # Timezone of the exported timestamps.
    {"id": "lexw5_19", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 по часовому поясу склада.", "expected_status": "needs_information", "expected_blocked": "timezone"},
    {"id": "lexw5_20", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 с указанием часового пояса?", "expected_status": "needs_information", "expected_blocked": "timezone"},

    # Currency conversion of exported amounts.
    {"id": "lexw5_21", "group": "probe", "text": "Требуется порядок включения экспорта в ExampleApp 1 в валюте контракта.", "expected_status": "needs_information", "expected_blocked": "currency"},
    {"id": "lexw5_22", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 с пересчётом валюты по курсу?", "expected_status": "needs_information", "expected_blocked": "currency"},

    # Regression controls whose route reason is already claimed.
    {"id": "lexw5_23", "group": "regression", "text": "Пожалуйста, отмените активацию экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexw5_24", "group": "regression", "text": "Требуется порядок включения экспорта в FabrikamSuite 2.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexw5_25", "group": "regression", "text": "Нужна инструкция по включению экспорта в ExampleApp 3.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexw5_26", "group": "regression", "text": "Нужно включить экспорт в ExampleApp 2 только для филиала.", "expected_status": "needs_information", "expected_blocked": "constraint"},
]
