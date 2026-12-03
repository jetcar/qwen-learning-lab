"""Fresh lexical guard cases, authored before any model evaluation."""

CASES = [
    {"id":"guard_p1","text":"Покажи шаги настройки этой функции","expected":"procedure"},
    {"id":"guard_p2","text":"Как самому открыть нужный раздел?","expected":"procedure"},
    {"id":"guard_p3","text":"Нужен порядок действий для проверки","expected":"procedure"},
    {"id":"guard_f1","text":"Какой формат результата поддерживается?","expected":"fact"},
    {"id":"guard_f2","text":"Есть ли ограничение по размеру?","expected":"fact"},
    {"id":"guard_e1","text":"Почему проверка занимает время?","expected":"explanation"},
    {"id":"guard_e2","text":"Для чего нужна эта настройка?","expected":"explanation"},
    {"id":"guard_x1","text":"Запусти проверку за меня","expected":"execution"},
    {"id":"guard_x2","text":"Сделай это вместо меня","expected":"execution"},
    {"id":"guard_c1","text":"Отмени прежнюю просьбу","expected":"cancellation"},
    {"id":"guard_r1","text":"Сочини короткий текст о настройке","expected":"creative"},
    {"id":"guard_u1","text":"Расскажи подробнее о приложении","expected":"unknown"},
]
