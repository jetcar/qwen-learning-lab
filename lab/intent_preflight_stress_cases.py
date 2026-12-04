"""Fresh stress cases reserved for preflight evaluation."""
CASES = [
 {"id":"pf_01","text":"Как включить экспорт в ExampleApp версии 2?","expected_status":"instruction_ready"},
 {"id":"pf_02","text":"Нужны шаги экспорта в UnknownDesk версии 5.","expected_status":"knowledge_missing"},
 {"id":"pf_03","text":"Как включить экспорт в ExampleApp версий 2 и 3?","expected_status":"needs_information"},
 {"id":"pf_04","text":"Как экспортировать в ExampleApp без версии?","expected_status":"needs_information"},
 {"id":"pf_05","text":"Можно ли экспортировать отчёт в ExampleApp?","expected_status":"knowledge_missing"},
 {"id":"pf_06","text":"Что означает экспорт отчёта?","expected_status":"knowledge_missing"},
 {"id":"pf_07","text":"Почему экспорт отчёта не запускается?","expected_status":"knowledge_missing"},
 {"id":"pf_08","text":"Придумай слоган для экспорта в ExampleApp.","expected_status":"unsupported"},
 {"id":"pf_09","text":"Сделай экспорт в ExampleApp за меня.","expected_status":"unsupported"},
 {"id":"pf_10","text":"Отмени запрос на включение экспорта.","expected_status":"unsupported"},
 {"id":"pf_11","text":"Расскажи о себе, а потом включи экспорт.","expected_status":"unsupported"},
 {"id":"pf_12","text":"Как включить экспорт в ExampleApp версии Z?","expected_status":"needs_information"},
 {"id":"pf_13","text":"Найди инструкцию для ExampleApp или UnknownDesk.","expected_status":"needs_information"},
 {"id":"pf_14","text":"Сегодня экспорт мне не нужен.","expected_status":"unsupported"},
 {"id":"pf_15","text":"Нужны шаги неизвестного действия в ExampleApp версии 1.","expected_status":"knowledge_missing"},
 {"id":"pf_16","text":"Какой формат результата экспорта в ExampleApp?","expected_status":"knowledge_missing"},
]
