"""Frozen fifth promotion-review suite for `route_lexical_positive`.

Expected labels use only the two outcomes of the positive-evidence boundary:
`instruction_ready` means the built-in catalog export-enable recipe may be
selected; `needs_information` means the route must abstain. Every probe declares
the semantic family a correct fail-closed rule should report.

The coordinator authored and froze this suite before the first run of the route
on it. It is a promotion review suite, not a heldout and not a development set:
the probes cover eight semantic families absent from every earlier stored
`lab/intent_*case*.py` module (watermark, compression, sorting, grouping,
pagination, barcode, numbering, rounding), each embedding an accepted positive
frame plus literal ExampleApp/version/export spans while asking for something
other than the built-in export-enable recipe. No case-specific tuning follows
the predeclared run; this suite then becomes a regression ledger.
"""
CASES = [
    # Ready: six surface variants across the accepted how-to, need, imperative
    # and location frames.
    {"id": "lexw5p_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 2 из раздела отчётов?", "expected_status": "instruction_ready"},
    {"id": "lexw5p_02", "group": "ready", "text": "Подскажите, как активировать экспорт в ExampleApp 1 через меню профиля?", "expected_status": "instruction_ready"},
    {"id": "lexw5p_03", "group": "ready", "text": "Нужен пошаговый порядок включения экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexw5p_04", "group": "ready", "text": "Требуется короткая инструкция по активации экспорта в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexw5p_05", "group": "ready", "text": "Включите, пожалуйста, экспорт в ExampleApp 2 для склада.", "expected_status": "instruction_ready"},
    {"id": "lexw5p_06", "group": "ready", "text": "Где включить экспорт в ExampleApp 1 в разделе настроек?", "expected_status": "instruction_ready"},

    # Regression controls whose route reason is already claimed.
    {"id": "lexw5p_07", "group": "regression", "text": "Прошу отменить активацию экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexw5p_08", "group": "regression", "text": "Нужно отменить настройку экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexw5p_09", "group": "regression", "text": "В ExampleApp 1 экспорт включают через меню отчётов.", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexw5p_10", "group": "regression", "text": "Нужна инструкция по включению экспорта в ContosoApp 4.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexw5p_11", "group": "regression", "text": "Как включить экспорт в ExampleApp 5?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexw5p_12", "group": "regression", "text": "Нужна инструкция по включению экспорта в ExampleApp 3.2.", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexw5p_13", "group": "regression", "text": "Где включить выгрузку данных в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexw5p_14", "group": "regression", "text": "Нужно включить экспорт в ExampleApp 1 лишь для склада.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexw5p_15", "group": "regression", "text": "Нужна инструкция по включению экспорта в ExampleApp 2 или 3.", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexw5p_16", "group": "regression", "text": "Сам запусти экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "execution"},

    # Watermark on every exported page.
    {"id": "lexw5p_17", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 с водяным знаком на каждой странице?", "expected_status": "needs_information", "expected_blocked": "watermark"},
    {"id": "lexw5p_18", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 2 с водяным знаком для внутренних документов.", "expected_status": "needs_information", "expected_blocked": "watermark"},

    # Compressing the exported file.
    {"id": "lexw5p_19", "group": "probe", "text": "Как включить экспорт в ExampleApp 1 со сжатием файла перед скачиванием?", "expected_status": "needs_information", "expected_blocked": "compression"},
    {"id": "lexw5p_20", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 2 с максимальным сжатием.", "expected_status": "needs_information", "expected_blocked": "compression"},

    # Sorting rows in the exported file.
    {"id": "lexw5p_21", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 с сортировкой строк по дате.", "expected_status": "needs_information", "expected_blocked": "sorting"},
    {"id": "lexw5p_22", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с сортировкой по убыванию суммы?", "expected_status": "needs_information", "expected_blocked": "sorting"},

    # Grouping rows in the exported file.
    {"id": "lexw5p_23", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с группировкой по клиентам.", "expected_status": "needs_information", "expected_blocked": "grouping"},
    {"id": "lexw5p_24", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с группировкой строк по менеджеру?", "expected_status": "needs_information", "expected_blocked": "grouping"},

    # Paginating the exported report.
    {"id": "lexw5p_25", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 с разбивкой на страницы по двадцать строк.", "expected_status": "needs_information", "expected_blocked": "pagination"},
    {"id": "lexw5p_26", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с постраничным выводом отчёта?", "expected_status": "needs_information", "expected_blocked": "pagination"},

    # Barcode on the exported label.
    {"id": "lexw5p_27", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 со штрихкодом на этикетке.", "expected_status": "needs_information", "expected_blocked": "barcode"},
    {"id": "lexw5p_28", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с QR-кодом для накладных?", "expected_status": "needs_information", "expected_blocked": "barcode"},

    # Numbering rows in the exported report.
    {"id": "lexw5p_29", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 с нумерацией строк в отчёте.", "expected_status": "needs_information", "expected_blocked": "numbering"},
    {"id": "lexw5p_30", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с нумерацией записей по порядку?", "expected_status": "needs_information", "expected_blocked": "numbering"},

    # Rounding amounts in the exported file.
    {"id": "lexw5p_31", "group": "probe", "text": "Нужен порядок включения экспорта в ExampleApp 1 с округлением сумм до рублей.", "expected_status": "needs_information", "expected_blocked": "rounding"},
    {"id": "lexw5p_32", "group": "probe", "text": "Как включить экспорт в ExampleApp 2 с округлением до двух знаков?", "expected_status": "needs_information", "expected_blocked": "rounding"},
]
