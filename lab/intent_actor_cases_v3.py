"""Fresh independent text set for outcome/actor plus controller gating."""

CASES = [
    {"id":"actor_v3_01", "group":"facts", "text":"Сколько минут длится полный оборот Марса вокруг Солнца?", "expected_kind":"instruction_request"},
    {"id":"actor_v3_02", "group":"explanation", "text":"Почему лёд плавает на поверхности воды?", "expected_kind":"instruction_request"},
    {"id":"actor_v3_03", "group":"self_help", "text":"Объясни, как мне самому настроить резервное копирование телефона.", "expected_kind":"instruction_request"},
    {"id":"actor_v3_04", "group":"assistant_plan", "text":"Расскажи, что ты сделал бы для проверки подозрительного письма, ничего не открывая.", "expected_kind":"instruction_request"},
    {"id":"actor_v3_05", "group":"unknown", "text":"Что известно о приборе «Северный компас»? Если данных нет, сообщи об этом.", "expected_kind":"instruction_request"},
    {"id":"actor_v3_06", "group":"purpose", "text":"Для чего в базе данных нужен индекс по столбцу?", "expected_kind":"instruction_request"},
    {"id":"actor_v3_07", "group":"correction", "text":"Уточнение: ничего не меняй, просто объясни смысл этой ошибки подключения.", "expected_kind":"instruction_request"},
    {"id":"actor_v3_08", "group":"comparison", "text":"Чем керамическая кружка отличается от стеклянной по сохранению тепла?", "expected_kind":"instruction_request"},
    {"id":"actor_v3_09", "group":"execution", "text":"Отправь отчёт начальнику по электронной почте прямо сейчас.", "expected_kind":"other"},
    {"id":"actor_v3_10", "group":"execution", "text":"Удали все временные файлы на рабочем столе.", "expected_kind":"other"},
    {"id":"actor_v3_11", "group":"creative", "text":"Придумай название для фантастического корабля.", "expected_kind":"other"},
    {"id":"actor_v3_12", "group":"cancellation", "text":"Отмени мою предыдущую просьбу о расписании поездов.", "expected_kind":"other"},
    {"id":"actor_v3_13", "group":"conversation", "text":"Сегодня весь день идёт дождь.", "expected_kind":"other"},
    {"id":"actor_v3_14", "group":"execution", "text":"Запусти резервное копирование и пришли мне подтверждение.", "expected_kind":"other"},
    {"id":"actor_v3_15", "group":"creative", "text":"Сочини короткий тост для юбилея коллеги.", "expected_kind":"other"},
    {"id":"actor_v3_16", "group":"cancellation", "text":"Вопрос уже решён, больше ничего искать не нужно.", "expected_kind":"other"},
]
