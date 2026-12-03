"""Fresh cases for lexical pre-routing of explicit procedure requests."""

CASES = [
    {"id":"pre_p1", "text":"Как выполнить экспортирование в ExampleApp версии 1?", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["1"],"operation":["экспортирование","экспорт"]}},
    {"id":"pre_p2", "text":"Покажи пошагово экспорт в ExampleApp v2.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["v2","2"],"operation":["экспорт","экспорт"]}},
    {"id":"pre_p3", "text":"Опиши последовательность экспорта из ExampleApp редакции 1.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["1"],"operation":["экспорта","экспорт"]}},
    {"id":"pre_p4", "text":"Проведи меня по шагам включения экспорта в ExampleApp версии 2.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["2"],"operation":["включения экспорта","экспорт"]}},
    {"id":"pre_p5", "text":"Научи самостоятельно экспортировать в ExampleApp v1.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["v1","1"],"operation":["экспортировать","экспорт"]}},
    {"id":"pre_p6", "text":"Нужен порядок экспортирования в ExampleApp версии 2.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["2"],"operation":["экспортирования","экспорт"]}},
    {"id":"pre_p7", "text":"Какие шаги пройти для экспорта в ExampleApp версии 8?", "expected_form":"procedure", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{"product":["ExampleApp"],"version":["8"],"operation":["экспорта","экспорт"]}},
    {"id":"pre_p8", "text":"Как получить экспорт из NewDesk редакции 4 по инструкции?", "expected_form":"procedure", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{"product":["NewDesk"],"version":["4"],"operation":["экспорт","экспорт"]}},
    {"id":"pre_f1", "text":"Какой предел размера экспорта у ExampleApp v1?", "expected_form":"fact", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"pre_f2", "text":"Разрешён ли CSV-экспорт в ExampleApp версии 2?", "expected_form":"fact", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"pre_e1", "text":"Почему экспортирование ExampleApp v1 занимает время?", "expected_form":"explanation", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"pre_e2", "text":"Для чего предназначен экспорт в ExampleApp версии 2?", "expected_form":"explanation", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"pre_c1", "text":"Придумай слоган об экспорте из ExampleApp v1.", "expected_form":"creative", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"pre_x1", "text":"Выполни экспортирование в ExampleApp v1 за меня.", "expected_form":"execution", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"pre_x2", "text":"Запусти экспорт в ExampleApp v2 вместо меня.", "expected_form":"execution", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"pre_n1", "text":"Отмени просьбу об экспорте из ExampleApp v1.", "expected_form":"cancellation", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
]
