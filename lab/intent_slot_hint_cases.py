"""Fresh cases for copy-exact pre-extracted slot hints."""

CASES = [
    {"id":"hint_p1", "text":"Как экспортировать данные в ExampleApp версии 1?", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["1"],"operation":["экспортировать","экспорт"]}},
    {"id":"hint_p2", "text":"Покажи шаги экспортирования в ExampleApp v2.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["v2","2"],"operation":["экспортирования","экспорт"]}},
    {"id":"hint_p3", "text":"Каков порядок экспорта из ExampleApp редакции 1?", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["1"],"operation":["экспорта","экспорт"]}},
    {"id":"hint_p4", "text":"Дай инструкцию по экспортированию для ExampleApp версии 2.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["2"],"operation":["экспортированию","экспорт"]}},
    {"id":"hint_p5", "text":"Научи меня делать экспорт в ExampleApp v1 самостоятельно.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["v1","1"],"operation":["экспорт","экспорт"]}},
    {"id":"hint_p6", "text":"Опиши последовательность включения экспорта в ExampleApp версии 2.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["2"],"operation":["включения экспорта","экспорт"]}},
    {"id":"hint_p7", "text":"Какие шаги нужны для экспорта в ExampleApp версии 6?", "expected_form":"procedure", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{"product":["ExampleApp"],"version":["6"],"operation":["экспорта","экспорт"]}},
    {"id":"hint_p8", "text":"Как выполнить экспортирование в NewDesk редакции 4?", "expected_form":"procedure", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{"product":["NewDesk"],"version":["4"],"operation":["экспортирование","экспорт"]}},
    {"id":"hint_f1", "text":"Какой лимит экспорта установлен для ExampleApp v1?", "expected_form":"fact", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"hint_f2", "text":"Возможен ли экспорт CSV из ExampleApp версии 2?", "expected_form":"fact", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"hint_e1", "text":"Почему экспортирование ExampleApp v1 иногда медленное?", "expected_form":"explanation", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"hint_e2", "text":"Зачем нужен экспорт в ExampleApp версии 2?", "expected_form":"explanation", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"hint_c1", "text":"Сочини шутку об экспорте из ExampleApp v1.", "expected_form":"creative", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"hint_x1", "text":"Выполни экспортирование в ExampleApp v1 вместо меня.", "expected_form":"execution", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"hint_x2", "text":"Самостоятельно запусти экспорт в ExampleApp v2.", "expected_form":"execution", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"hint_n1", "text":"Больше не нужна просьба об экспорте из ExampleApp v1.", "expected_form":"cancellation", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
]
