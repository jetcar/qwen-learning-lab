"""Third fresh set for post-parse slot reconciliation."""

CASES = [
    {"id":"rec_p1", "text":"Как сделать экспорт в ExampleApp версии 1?", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["1"],"operation":["экспорт","экспорт"]}},
    {"id":"rec_p2", "text":"Покажи этапы экспортирования в ExampleApp v2.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["v2","2"],"operation":["экспортирования","экспорт"]}},
    {"id":"rec_p3", "text":"Опиши, как выполнить экспорт из ExampleApp редакции 1.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["1"],"operation":["экспорт","экспорт"]}},
    {"id":"rec_p4", "text":"Нужны шаги для включения экспорта в ExampleApp версии 2.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["2"],"operation":["включения экспорта","экспорт"]}},
    {"id":"rec_p5", "text":"Проведи меня через экспортирование в ExampleApp v1.", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v1-export", "expected_slots":{"product":["ExampleApp"],"version":["v1","1"],"operation":["экспортирование","экспорт"]}},
    {"id":"rec_p6", "text":"Каков порядок экспорта в ExampleApp версии 2 для новичка?", "expected_form":"procedure", "expected_status":"instruction_ready", "expected_recipe_id":"exampleapp-v2-export", "expected_slots":{"product":["ExampleApp"],"version":["2"],"operation":["экспорта","экспорт"]}},
    {"id":"rec_p7", "text":"Как получить экспорт из ExampleApp версии 11 по инструкции?", "expected_form":"procedure", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{"product":["ExampleApp"],"version":["11"],"operation":["экспорт","экспорт"]}},
    {"id":"rec_p8", "text":"Пошагово объясни экспортирование в OrbitalDesk редакции 5.", "expected_form":"procedure", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{"product":["OrbitalDesk"],"version":["5"],"operation":["экспортирование","экспорт"]}},
    {"id":"rec_f1", "text":"Какой размер экспорта разрешён в ExampleApp v1?", "expected_form":"fact", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"rec_f2", "text":"Поддерживает ли ExampleApp версии 2 экспорт XML?", "expected_form":"fact", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"rec_e1", "text":"Почему экспортирование из ExampleApp v1 занимает много времени?", "expected_form":"explanation", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"rec_e2", "text":"Для чего используют экспорт в ExampleApp версии 2?", "expected_form":"explanation", "expected_status":"knowledge_missing", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"rec_c1", "text":"Сочини пословицу об экспорте из ExampleApp v1.", "expected_form":"creative", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"rec_x1", "text":"Осуществи экспортирование в ExampleApp v1 без моего участия.", "expected_form":"execution", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"rec_x2", "text":"Сам запусти экспорт в ExampleApp v2 немедленно.", "expected_form":"execution", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
    {"id":"rec_n1", "text":"Отмени прежнюю просьбу об экспорте из ExampleApp v1.", "expected_form":"cancellation", "expected_status":"unsupported", "expected_recipe_id":None, "expected_slots":{}},
]
