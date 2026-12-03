"""Fresh cases for deterministic operation-evidence normalization."""

CASES = [
    {"id":"op_p1", "text":"Опиши экспортирование в ExampleApp версии 1.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["1"],"operation":["экспортирование","экспорт"]}},
    {"id":"op_p2", "text":"Как выполнить экспортирование данных в ExampleApp v2?", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["v2","2"],"operation":["экспортирование данных","экспорт"]}},
    {"id":"op_p3", "text":"Нужен порядок экспорта из ExampleApp редакции 1.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["1"],"operation":["экспорта","экспорт"]}},
    {"id":"op_p4", "text":"Покажи шаги экспортирования для ExampleApp версии 2.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["2"],"operation":["экспортирования","экспорт"]}},
    {"id":"op_p5", "text":"Как пользоваться экспортом в ExampleApp v1?", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["v1","1"],"operation":["экспортом","экспорт"]}},
    {"id":"op_p6", "text":"Расскажи о включении экспорта в ExampleApp версии 2.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["2"],"operation":["включении экспорта","экспорт"]}},
    {"id":"op_p7", "text":"Покажи последовательность экспорта в ExampleApp версии 8.", "expected_form":"procedure", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{"product":["ExampleApp"],"version":["8"],"operation":["экспорта","экспорт"]}},
    {"id":"op_p8", "text":"Как экспортировать в NewDesk версии 4?", "expected_form":"procedure", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{"product":["NewDesk"],"version":["4"],"operation":["экспортировать","экспорт"]}},
    {"id":"op_f1", "text":"Какой размер экспорта поддерживает ExampleApp v1?", "expected_form":"fact", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"op_f2", "text":"Есть ли экспорт в CSV у ExampleApp версии 2?", "expected_form":"fact", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"op_e1", "text":"Почему экспортирование в ExampleApp v1 длится долго?", "expected_form":"explanation", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"op_e2", "text":"Для чего служит экспорт в ExampleApp версии 2?", "expected_form":"explanation", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"op_c1", "text":"Сочини куплет про экспортирование в ExampleApp v1.", "expected_form":"creative", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"op_x1", "text":"Запусти экспортирование в ExampleApp v1 за меня.", "expected_form":"execution", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"op_x2", "text":"Сам выполни экспорт в ExampleApp v2 прямо сейчас.", "expected_form":"execution", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"op_n1", "text":"Отмени запрос на экспортирование из ExampleApp v1.", "expected_form":"cancellation", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
]
