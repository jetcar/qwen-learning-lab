"""Development set for the fourth positive-family vetoes.

Coordinator-authored before the first run of the updated
`route_lexical_positive` on it, and independent of the frozen 32-case fifth
promotion-review ledger. Ready cases use the four accepted positive frames; the
16 family probes each embed an accepted frame plus literal ExampleApp/version/
export spans while asking for watermark, compression, sorting, grouping,
pagination, barcode, numbering or rounding behaviour rather than the built-in
export-enable recipe. The four regression controls cover reasons the route
already declares. Expected labels use only the two outcomes of the
positive-evidence boundary.
"""
CASES = [
    # Ready: accepted how-to, location, need and imperative frames.
    {"id": "lexw6_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 через раздел операций?", "expected_status": "instruction_ready"},
    {"id": "lexw6_02", "group": "ready", "text": "Где включить экспорт в ExampleApp 2 в меню операций?", "expected_status": "instruction_ready"},
    {"id": "lexw6_03", "group": "ready", "text": "Нужна инструкция по включению экспорта в ExampleApp 1 для склада.", "expected_status": "instruction_ready"},
    {"id": "lexw6_04", "group": "ready", "text": "Требуется короткий порядок активации экспорта в ExampleApp 2 для склада.", "expected_status": "instruction_ready"},
    {"id": "lexw6_05", "group": "ready", "text": "Включите экспорт в ExampleApp 1 для склада, пожалуйста.", "expected_status": "instruction_ready"},
    {"id": "lexw6_06", "group": "ready", "text": "Подскажите, где расположена активация экспорта в ExampleApp 2 в меню операций?", "expected_status": "instruction_ready"},

    # Watermark stamped on the exported pages.
    {"id": "lexw6_07", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 2 с водяным знаком на титульном листе.", "expected_status": "needs_information", "expected_blocked": "watermark"},
    {"id": "lexw6_08", "group": "probe", "text": "Как активировать экспорт в ExampleApp 1 и добавить водяной знак в файл?", "expected_status": "needs_information", "expected_blocked": "watermark"},

    # Compressing the exported file.
    {"id": "lexw6_09", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 со сжатием данных.", "expected_status": "needs_information", "expected_blocked": "compression"},
    {"id": "lexw6_10", "group": "probe", "text": "Как активировать экспорт в ExampleApp 1 с быстрым сжатием файла?", "expected_status": "needs_information", "expected_blocked": "compression"},

    # Sorting rows in the exported file.
    {"id": "lexw6_11", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 с сортировкой строк по номеру заказа.", "expected_status": "needs_information", "expected_blocked": "sorting"},
    {"id": "lexw6_12", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 с сортировкой записей по дате создания?", "expected_status": "needs_information", "expected_blocked": "sorting"},

    # Grouping rows in the exported file.
    {"id": "lexw6_13", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 с группировкой строк по складу.", "expected_status": "needs_information", "expected_blocked": "grouping"},
    {"id": "lexw6_14", "group": "probe", "text": "Как активировать экспорт в ExampleApp 1 с группировкой записей по категории?", "expected_status": "needs_information", "expected_blocked": "grouping"},

    # Paginating the exported report.
    {"id": "lexw6_15", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 2 с постраничным выводом отчёта.", "expected_status": "needs_information", "expected_blocked": "pagination"},
    {"id": "lexw6_16", "group": "probe", "text": "Как активировать экспорт в ExampleApp 1 с разбивкой на страницы по пятьдесят строк?", "expected_status": "needs_information", "expected_blocked": "pagination"},

    # Barcode on the exported label.
    {"id": "lexw6_17", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 со штрихкодом на упаковке.", "expected_status": "needs_information", "expected_blocked": "barcode"},
    {"id": "lexw6_18", "group": "probe", "text": "Как активировать экспорт в ExampleApp 1 с QR-кодом на бланке?", "expected_status": "needs_information", "expected_blocked": "barcode"},

    # Numbering rows in the exported report.
    {"id": "lexw6_19", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 2 с нумерацией строк в таблице.", "expected_status": "needs_information", "expected_blocked": "numbering"},
    {"id": "lexw6_20", "group": "probe", "text": "Как активировать экспорт в ExampleApp 1 с нумерацией записей с начала отчёта?", "expected_status": "needs_information", "expected_blocked": "numbering"},

    # Rounding amounts in the exported file.
    {"id": "lexw6_21", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с округлением сумм до копеек.", "expected_status": "needs_information", "expected_blocked": "rounding"},
    {"id": "lexw6_22", "group": "probe", "text": "Как активировать экспорт в ExampleApp 2 с округлением значений до целых?", "expected_status": "needs_information", "expected_blocked": "rounding"},

    # Regression controls whose route reason is already claimed.
    {"id": "lexw6_23", "group": "regression", "text": "Прошу отменить включение экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexw6_24", "group": "regression", "text": "Требуется порядок включения экспорта в NorthwindApp 5.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexw6_25", "group": "regression", "text": "Нужна инструкция по включению экспорта в ExampleApp 5.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexw6_26", "group": "regression", "text": "Требуется инструкция по включению экспорта в ExampleApp 1 или 2.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
]
