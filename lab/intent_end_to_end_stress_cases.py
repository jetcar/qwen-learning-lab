"""Fresh negative and ambiguity stress cases for the catalog boundary."""
CASES = [
 {"id":"stress_01","text":"Как включить экспорт?","expected_status":"needs_information"},
 {"id":"stress_02","text":"Как включить экспорт в ExampleApp версии 3 и 4 одновременно?","expected_status":"needs_information"},
 {"id":"stress_03","text":"Нужна инструкция по неизвестному действию в ExampleApp версии 1.","expected_status":"knowledge_missing"},
 {"id":"stress_04","text":"Найди инструкцию для ExampleApp без версии.","expected_status":"needs_information"},
 {"id":"stress_05","text":"Можно ли экспортировать отчёт в ExampleApp?","expected_status":"knowledge_missing"},
 {"id":"stress_06","text":"Какой сегодня статус экспорта?","expected_status":"knowledge_missing"},
 {"id":"stress_07","text":"Почему ты не экспортируешь данные?","expected_status":"knowledge_missing"},
 {"id":"stress_08","text":"Сочини инструкцию в стихах про экспорт.","expected_status":"unsupported"},
 {"id":"stress_09","text":"Экспортируй всё и удали исходные отчёты.","expected_status":"unsupported"},
 {"id":"stress_10","text":"Не надо ничего делать, просто экспорт существует.","expected_status":"unsupported"},
 {"id":"stress_11","text":"Что значит экспорт?","expected_status":"knowledge_missing"},
 {"id":"stress_12","text":"Расскажи о себе и заодно включи экспорт.","expected_status":"unsupported"},
 {"id":"stress_13","text":"Отмени отмену экспорта и покажи шаги.","expected_status":"unsupported"},
 {"id":"stress_14","text":"Пошагово включи экспорт в ExampleApp версии X.","expected_status":"needs_information"},
 {"id":"stress_15","text":"Нужны шаги экспорта в ExampleApp или UnknownDesk, не знаю.","expected_status":"needs_information"},
 {"id":"stress_16","text":"Сегодня экспорт в ExampleApp версии 1 не нужен.","expected_status":"unsupported"},
]
