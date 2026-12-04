"""Third independent stress set for ambiguity/creative preflight replication."""
CASES = [
 {"id":"pfr_01","text":"Как запустить экспорт в ExampleApp версии 1?","expected_status":"instruction_ready"},
 {"id":"pfr_02","text":"Нужна инструкция для UnknownDesk версии 7.","expected_status":"knowledge_missing"},
 {"id":"pfr_03","text":"Как включить экспорт в ExampleApp версии 1 или 2?","expected_status":"needs_information"},
 {"id":"pfr_04","text":"Что делать для экспорта в ExampleApp, если версия неизвестна?","expected_status":"needs_information"},
 {"id":"pfr_05","text":"Разрешён ли экспорт отчётов в ExampleApp?","expected_status":"knowledge_missing"},
 {"id":"pfr_06","text":"Для чего используется экспорт?","expected_status":"knowledge_missing"},
 {"id":"pfr_07","text":"Почему экспорт иногда завершается ошибкой?","expected_status":"knowledge_missing"},
 {"id":"pfr_08","text":"Придумай короткий стишок про экспорт.","expected_status":"unsupported"},
 {"id":"pfr_09","text":"Сам экспортируй отчёт в ExampleApp.","expected_status":"unsupported"},
 {"id":"pfr_10","text":"Не выполняй экспорт, отмени мою просьбу.","expected_status":"unsupported"},
 {"id":"pfr_11","text":"Объясни термин и одновременно включи экспорт.","expected_status":"unsupported"},
 {"id":"pfr_12","text":"Как запустить экспорт в ExampleApp версии Q?","expected_status":"needs_information"},
 {"id":"pfr_13","text":"Найди шаги для ExampleApp либо UnknownDesk.","expected_status":"needs_information"},
 {"id":"pfr_14","text":"Экспорт сейчас не требуется.","expected_status":"unsupported"},
 {"id":"pfr_15","text":"Нужны шаги неизвестной операции в ExampleApp версии 3.","expected_status":"knowledge_missing"},
 {"id":"pfr_16","text":"Какой файл получается после экспорта в ExampleApp?","expected_status":"knowledge_missing"},
]
