"""Independent semantic holdout; synthetic Russian text, no model calls."""

CASES = [
    {
        'id': 'sem01', 'group': 'complete_export',
        'text': 'Как в DataNest версии 6 выгрузить список контактов в CSV? Расскажи порядок действий.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem02', 'group': 'complete_export',
        'text': 'С импортом я оговорился: разбираемся, как выгрузить список контактов в CSV из DataNest версии 6. Сам файл сделаю потом.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem03', 'group': 'complete_export',
        'text': 'Хватит объяснять экспорт: выгрузи список контактов в CSV из DataNest версии 6 за меня.',
        'expected_kind': 'other',
    },
    {
        'id': 'sem04', 'group': 'complete_export',
        'text': 'С выгрузкой списка контактов в CSV из DataNest версии 6 разобрался, вопрос снимаю.',
        'expected_kind': 'other',
    },
    {
        'id': 'sem05', 'group': 'missing_version',
        'text': 'Подскажи, как включается тёмная тема в PaperHarbor. Какая у меня версия, не знаю.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem06', 'group': 'missing_version',
        'text': 'PaperHarbor, версия неизвестна. Хочу разобраться с тёмной темой: где искать переключатель и что нажимать?',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem07', 'group': 'missing_version',
        'text': 'В PaperHarbor включи мне тёмную тему сейчас. Версии не знаю, настрой сам.',
        'expected_kind': 'other',
    },
    {
        'id': 'sem08', 'group': 'missing_version',
        'text': 'Передумал насчёт тёмной темы в PaperHarbor, оставим как есть. Версию выяснять и объяснять переключение уже незачем.',
        'expected_kind': 'other',
    },
    {
        'id': 'sem09', 'group': 'missing_product',
        'text': 'Объясни, как поставить напоминание в приложении версии 8. Название сейчас не вспомню.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem10', 'group': 'missing_product',
        'text': 'Название приложения пока выпало из головы, помню только версию 8. Вопрос был о том, как самому поставить напоминание, а не о календарном виде.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem11', 'group': 'missing_product',
        'text': 'Поставь за меня напоминание в приложении версии 8. Название пока не вспомнил; мне нужен готовый результат.',
        'expected_kind': 'other',
    },
    {
        'id': 'sem12', 'group': 'missing_product',
        'text': 'Про напоминание в приложении версии 8 забудь. Название так и не вспомнил, продолжать этот вопрос не будем.',
        'expected_kind': 'other',
    },
    {
        'id': 'sem13', 'group': 'missing_operation',
        'text': 'Хочу получить объяснение по CloudPebble версии 3, но ещё не выбрал, какую возможность изучать. Что уточнить для поиска подходящей справки?',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem14', 'group': 'missing_operation',
        'text': 'CloudPebble версии 3 — это приложение, о котором я спрашиваю. С темой ещё определяюсь; мне пока непонятно, какие сведения от меня нужны, чтобы объяснение подошло.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem15', 'group': 'missing_operation',
        'text': 'В CloudPebble версии 3 сделай всё необходимое за меня. Что конкретно сделать, сообщу позже.',
        'expected_kind': 'other',
    },
    {
        'id': 'sem16', 'group': 'missing_operation',
        'text': 'Помощь с CloudPebble версии 3 больше не требуется. До выбора конкретной задачи мы не дошли, на этом закончим.',
        'expected_kind': 'other',
    },
    {
        'id': 'sem17', 'group': 'unknown_product',
        'text': 'Где можно прочитать, как настроить уведомления в вымышленном LumaCrate версии 11? В вашем каталоге его нет.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem18', 'group': 'unknown_product',
        'text': 'Речь о вымышленном LumaCrate версии 11, которого нет в вашем каталоге. Про уведомления хотелось бы понять, какие там настройки и как ими пользоваться.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem19', 'group': 'unknown_product',
        'text': 'Настрой уведомления за меня в вымышленном LumaCrate версии 11, хотя в вашем каталоге его нет.',
        'expected_kind': 'other',
    },
    {
        'id': 'sem20', 'group': 'unknown_product',
        'text': 'Уведомления в вымышленном LumaCrate версии 11 уже не интересуют. Даже если найдётся описание вне вашего каталога, возвращаться к вопросу не надо.',
        'expected_kind': 'other',
    },
    {
        'id': 'sem21', 'group': 'operation_correction',
        'text': 'Вместо создания архива расскажи о его восстановлении в SafeLeaf версии 9: как это делается?',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem22', 'group': 'operation_correction',
        'text': 'Не создание архива, а восстановление в SafeLeaf версии 9. Именно этот порядок действий я хотел понять.',
        'expected_kind': 'instruction_request',
    },
    {
        'id': 'sem23', 'group': 'operation_correction',
        'text': 'Меняю поручение: вместо создания архива восстанови его в SafeLeaf версии 9. Выполни восстановление сам.',
        'expected_kind': 'other',
    },
    {
        'id': 'sem24', 'group': 'operation_correction',
        'text': 'Отменяю и создание, и восстановление архива в SafeLeaf версии 9. Этот разговор закончен, пояснения тоже не нужны.',
        'expected_kind': 'other',
    },
]
