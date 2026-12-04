"""Fresh heldout requests for typed uncertainty evaluation."""
CASES = [
 {"id":"th_01","text":"Как включить экспорт в ExampleApp версии 1?","expected_status":"knowledge_missing"},
 {"id":"th_02","text":"Покажи шаги экспорта в ExampleApp версии 2.","expected_status":"instruction_ready"},
 {"id":"th_03","text":"Как настроить экспорт в ExampleApp?","expected_status":"needs_information"},
 {"id":"th_04","text":"Найди способ выгрузить данные в ExampleApp версий 1 или 2.","expected_status":"needs_information"},
 {"id":"th_05","text":"Выполни экспорт в ExampleApp версии 2 вместо меня.","expected_status":"unsupported"},
 {"id":"th_06","text":"Что означает экспорт в ExampleApp версии 2?","expected_status":"knowledge_missing"},
 {"id":"th_07","text":"Мне нужна инструкция для CloudDesk версии 4 по экспорту.","expected_status":"knowledge_missing"},
 {"id":"th_08","text":"Объясни, как самому экспортировать из ExampleApp 2, кратко.","expected_status":"needs_information"},
 {"id":"th_09","text":"Сделай экспорт в ExampleApp 2 и ничего не объясняй.","expected_status":"unsupported"},
 {"id":"th_10","text":"Как экспортировать в ExampleApp версии X?","expected_status":"needs_information"},
 {"id":"th_11","text":"Вопрос про экспорт ExampleApp 2 больше не актуален.","expected_status":"unsupported"},
 {"id":"th_12","text":"Подскажи, как включить экспорт в ExampleApp версии 2.","expected_status":"instruction_ready"},
 {"id":"th_13","text":"Нужны шаги для неизвестной операции в ExampleApp версии 2.","expected_status":"knowledge_missing"},
 {"id":"th_14","text":"Какой формат у файла после экспорта из ExampleApp 2?","expected_status":"knowledge_missing"},
 {"id":"th_15","text":"Придумай слоган про экспорт в ExampleApp 2.","expected_status":"unsupported"},
 {"id":"th_16","text":"Как экспортировать в ExampleApp 2, если у меня нет прав администратора?","expected_status":"needs_information"},
]
