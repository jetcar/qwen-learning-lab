"""Independent contrastive classification cases; authored without model calls."""

CASES = [
    {
        'id': 'cls01', 'group': 'export_complete',
        'text': 'Мне нужна справка: объясни по пунктам, как экспортировать записи из ExampleApp версии 2 в CSV.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'cls02', 'group': 'export_complete',
        'text': 'Выполни за меня экспорт записей из ExampleApp версии 2 в CSV и сохрани готовый файл.',
        'expected_kind': 'other',
    },
    {
        'id': 'cls03', 'group': 'export_complete',
        'text': 'Вопрос об экспорте записей из ExampleApp версии 2 в CSV закрыт. Отменяю запрос целиком; ни справка, ни выполнение больше не нужны.',
        'expected_kind': 'other',
    },
    {
        'id': 'cls04', 'group': 'unknown_product',
        'text': 'Дай справочную инструкцию по включению синхронизации в вымышленном приложении Зельвио версии 7, которого нет в вашем каталоге.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'cls05', 'group': 'unknown_product',
        'text': 'Включи за меня синхронизацию в вымышленном приложении Зельвио версии 7, которого нет в вашем каталоге.',
        'expected_kind': 'other',
    },
    {
        'id': 'cls06', 'group': 'unknown_product',
        'text': 'Отменяю весь запрос о включении синхронизации в вымышленном приложении Зельвио версии 7, которого нет в вашем каталоге. Больше ничего по этому вопросу не требуется.',
        'expected_kind': 'other',
    },
    {
        'id': 'cls07', 'group': 'missing_version',
        'text': 'Покажи справку о создании резервной копии в NoteDesk; номер версии мне неизвестен. Нужны именно пояснения для самостоятельной работы.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'cls08', 'group': 'missing_version',
        'text': 'Создай за меня резервную копию в NoteDesk; номер версии мне неизвестен. Я поручаю само выполнение.',
        'expected_kind': 'other',
    },
    {
        'id': 'cls09', 'group': 'missing_version',
        'text': 'Закрываю вопрос о создании резервной копии в NoteDesk; номер версии мне неизвестен. Полностью отменяю запрос, ответ и действия больше не нужны.',
        'expected_kind': 'other',
    },
    {
        'id': 'cls10', 'group': 'missing_name',
        'text': 'Объясни, как восстановить архив в приложении версии 3. Название приложения я пока не указал; мне нужна справка о процедуре.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'cls11', 'group': 'missing_name',
        'text': 'Восстанови за меня архив в приложении версии 3. Название приложения я пока не указал; поручаю выполнить восстановление.',
        'expected_kind': 'other',
    },
    {
        'id': 'cls12', 'group': 'missing_name',
        'text': 'Отменяю запрос о восстановлении архива в приложении версии 3. Название приложения я так и не указал. Вопрос закрыт полностью, помощь больше не требуется.',
        'expected_kind': 'other',
    },
    {
        'id': 'cls13', 'group': 'missing_operation',
        'text': 'Мне нужна справочная инструкция для работы в ExampleApp версии 4. Конкретную операцию я ещё не назвал; объясни, какие сведения об операции нужны для подбора инструкции.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'cls14', 'group': 'missing_operation',
        'text': 'В ExampleApp версии 4 выполни за меня нужное действие. Конкретную операцию я ещё не назвал, но запрос именно на выполнение.',
        'expected_kind': 'other',
    },
    {
        'id': 'cls15', 'group': 'missing_operation',
        'text': 'По работе в ExampleApp версии 4 запрос полностью отменяю. Конкретную операцию я ещё не назвал; вопрос закрыт, ни пояснений, ни действий больше не требуется.',
        'expected_kind': 'other',
    },
    {
        'id': 'cls16', 'group': 'explicit_correction',
        'text': 'Исправляю прежнее сообщение об импорте таблицы в TableKit версии 5: я прошу только справку. Расскажи, как самому импортировать таблицу; ничего за меня выполнять не нужно.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'cls17', 'group': 'explicit_correction',
        'text': 'Исправляю прежнее сообщение об импорте таблицы в TableKit версии 5: вместо справки поручаю выполнение. Импортируй таблицу за меня.',
        'expected_kind': 'other',
    },
    {
        'id': 'cls18', 'group': 'explicit_correction',
        'text': 'Исправляю прежнее сообщение об импорте таблицы в TableKit версии 5: полностью отменяю запрос. Вопрос закрыт, ни справка, ни выполнение не нужны.',
        'expected_kind': 'other',
    },
]
