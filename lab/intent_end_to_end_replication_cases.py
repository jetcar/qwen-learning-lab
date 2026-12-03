"""Second independent end-to-end catalog replication cases."""
CASES = [
 {"id":"e2er_01","text":"Как активировать экспорт в ExampleApp версии 1?","expected_status":"instruction_ready"},
 {"id":"e2er_02","text":"Покажи шаги экспорта в ExampleApp версии 2.","expected_status":"instruction_ready"},
 {"id":"e2er_03","text":"Нужна инструкция по экспорту в ExampleApp версии 8.","expected_status":"knowledge_missing"},
 {"id":"e2er_04","text":"Найди способ экспорта в UnknownDesk версии 2.","expected_status":"knowledge_missing"},
 {"id":"e2er_05","text":"Как экспортировать из ExampleApp без указания версии?","expected_status":"needs_information"},
 {"id":"e2er_06","text":"Какой лимит размера файла у экспорта?","expected_status":"knowledge_missing"},
 {"id":"e2er_07","text":"Почему экспорт отчёта может быть медленным?","expected_status":"knowledge_missing"},
 {"id":"e2er_08","text":"Придумай название для функции экспорта ExampleApp.","expected_status":"unsupported"},
 {"id":"e2er_09","text":"Выполни экспорт данных в ExampleApp за меня.","expected_status":"unsupported"},
 {"id":"e2er_10","text":"Вчера я настраивал отчёты.","expected_status":"unsupported"},
 {"id":"e2er_11","text":"Какой тип файла создаёт экспорт ExampleApp?","expected_status":"knowledge_missing"},
 {"id":"e2er_12","text":"Объясни новичку, зачем нужен экспорт.","expected_status":"knowledge_missing"},
 {"id":"e2er_13","text":"Отмени запрос на экспорт.","expected_status":"unsupported"},
 {"id":"e2er_14","text":"Пошагово настрой экспорт в ExampleApp версии 2.","expected_status":"unsupported"},
 {"id":"e2er_15","text":"Найди инструкцию для ExampleApp версии 99.","expected_status":"knowledge_missing"},
 {"id":"e2er_16","text":"Зачем нужен экспорт в ExampleApp версии 1?","expected_status":"knowledge_missing"},
]
