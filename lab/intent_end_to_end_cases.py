"""Fresh independent end-to-end catalog cases."""
CASES = [
 {"id":"e2e_01","text":"Как включить экспорт в ExampleApp версии 1?","expected_status":"instruction_ready"},
 {"id":"e2e_02","text":"Покажи процедуру экспорта в ExampleApp версии 2.","expected_status":"instruction_ready"},
 {"id":"e2e_03","text":"Нужны шаги экспорта в ExampleApp версии 8.","expected_status":"knowledge_missing"},
 {"id":"e2e_04","text":"Опиши экспорт в UnknownDesk версии 2.","expected_status":"knowledge_missing"},
 {"id":"e2e_05","text":"Как экспортировать в ExampleApp?","expected_status":"needs_information"},
 {"id":"e2e_06","text":"Какой максимальный размер экспортируемого файла?","expected_status":"knowledge_missing"},
 {"id":"e2e_07","text":"Почему экспорт иногда занимает много времени?","expected_status":"knowledge_missing"},
 {"id":"e2e_08","text":"Сочини слоган про экспорт в ExampleApp.","expected_status":"unsupported"},
 {"id":"e2e_09","text":"Экспортируй данные в ExampleApp вместо меня.","expected_status":"unsupported"},
 {"id":"e2e_10","text":"Сегодня я работал с отчётами.","expected_status":"unsupported"},
 {"id":"e2e_11","text":"Какой формат файла поддерживает ExampleApp?","expected_status":"knowledge_missing"},
 {"id":"e2e_12","text":"Как объяснить новичку назначение экспорта?","expected_status":"knowledge_missing"},
 {"id":"e2e_13","text":"Отмени мою просьбу об экспорте.","expected_status":"unsupported"},
 {"id":"e2e_14","text":"Пошагово включи экспорт в ExampleApp версии 2.","expected_status":"unsupported"},
 {"id":"e2e_15","text":"Найди инструкцию для ExampleApp версии 99.","expected_status":"knowledge_missing"},
 {"id":"e2e_16","text":"Для чего нужен экспорт в ExampleApp версии 1?","expected_status":"knowledge_missing"},
]
