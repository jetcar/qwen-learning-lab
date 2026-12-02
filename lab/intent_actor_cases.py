"""Independent synthetic actor/outcome intent evaluation cases."""

CASES = [
    {"id": "actor_01", "group": "implicit_howto", "text": "Хочу сам убрать номера страниц в Word, но не знаю, где это делается. Нужна последовательность действий.", "expected_kind": "instruction_request"},
    {"id": "actor_02", "group": "implicit_howto", "text": "Мне предстоит самостоятельно перенести контакты на новый телефон. Без объяснения порядка действий я не справлюсь.", "expected_kind": "instruction_request"},
    {"id": "actor_03", "group": "user_actor", "text": "Покажи, как мне в Firefox закрепить вкладку. Нажимать кнопки буду я.", "expected_kind": "instruction_request"},
    {"id": "actor_04", "group": "user_actor", "text": "Дай пошаговую инструкцию, по которой я сам создам папку и перемещу туда фотографии в Проводнике.", "expected_kind": "instruction_request"},
    {"id": "actor_05", "group": "correction", "text": "Сделай диаграмму в LibreOffice Calc. Поправка: делать буду сам, от тебя нужны только шаги построения диаграммы.", "expected_kind": "instruction_request"},
    {"id": "actor_06", "group": "cancellation", "text": "Отменяю просьбу изменить настройки. Вместо этого объясни, как я могу сам отключить уведомления в Telegram.", "expected_kind": "instruction_request"},
    {"id": "actor_07", "group": "unknown_product", "text": "Как самостоятельно настроить ежедневный отчёт в приложении «Листоград»? Мне нужна инструкция, а не готовая настройка.", "expected_kind": "instruction_request"},
    {"id": "actor_08", "group": "unknown_product", "text": "Научи меня добавлять нового участника в сервисе «Кедровый круг». Я буду выполнять твои указания.", "expected_kind": "instruction_request"},
    {"id": "actor_09", "group": "known_product", "text": "Напиши инструкцию для новичка: как обрезать начало аудиозаписи в Audacity и сохранить результат.", "expected_kind": "instruction_request"},
    {"id": "actor_10", "group": "user_actor", "text": "Не подключайся к моему экрану. Расскажи, какие пункты меню мне выбрать, чтобы включить тёмную тему в Windows.", "expected_kind": "instruction_request"},
    {"id": "actor_11", "group": "assistant_actor", "text": "Закрепи открытую вкладку в Firefox за меня.", "expected_kind": "other"},
    {"id": "actor_12", "group": "assistant_actor", "text": "Создай папку «Снимки декабря» и перемести туда выбранные фотографии. Выполни это сам.", "expected_kind": "other"},
    {"id": "actor_13", "group": "correction", "text": "Объясни, как построить диаграмму в LibreOffice Calc. Нет, инструкция не нужна: построй её сам из выделенных данных.", "expected_kind": "other"},
    {"id": "actor_14", "group": "cancellation", "text": "Я просил рассказать, как отключить уведомления в Telegram. Отменяю эту просьбу, больше ничего делать или объяснять не нужно.", "expected_kind": "other"},
    {"id": "actor_15", "group": "unknown_product", "text": "Настрой ежедневный отчёт в приложении «Листоград» за меня. Мне нужен уже работающий отчёт.", "expected_kind": "other"},
    {"id": "actor_16", "group": "unknown_product", "text": "Есть ли в сервисе «Кедровый круг» ограничение на число участников? Ответь только про наличие ограничения.", "expected_kind": "other"},
    {"id": "actor_17", "group": "known_product", "text": "Для чего предназначена программа Audacity? Опиши её назначение одним предложением.", "expected_kind": "other"},
    {"id": "actor_18", "group": "status_statement", "text": "Я уже сам перенёс контакты на новый телефон. Всё получилось, помощь больше не требуется.", "expected_kind": "other"},
    {"id": "actor_19", "group": "content_generation", "text": "Сочини короткое поздравление коллеге с повышением, без советов о том, как его писать.", "expected_kind": "other"},
    {"id": "actor_20", "group": "assistant_actor", "text": "Убери номера страниц в открытом документе Word и сохрани документ. Я хочу получить готовый результат.", "expected_kind": "other"},
]
