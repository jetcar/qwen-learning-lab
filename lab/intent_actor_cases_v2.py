"""Independent Russian cases for the information-versus-action contract."""

CASES = [
    {
        "id": "actor_v2_01",
        "group": "implicit_help",
        "text": "Я сам заполняю таблицу и застрял: в чём разница между абсолютной и относительной ссылкой на ячейку?",
        "expected_kind": "instruction_request",
    },
    {
        "id": "actor_v2_02",
        "group": "facts",
        "text": "Какая планета Солнечной системы самая большая?",
        "expected_kind": "instruction_request",
    },
    {
        "id": "actor_v2_03",
        "group": "purpose",
        "text": "Для чего в текстовом редакторе нужен режим рецензирования?",
        "expected_kind": "instruction_request",
    },
    {
        "id": "actor_v2_04",
        "group": "limits",
        "text": "Какие ограничения у формата CSV по сравнению с обычной книгой Excel?",
        "expected_kind": "instruction_request",
    },
    {
        "id": "actor_v2_05",
        "group": "user_action",
        "text": "Расскажи по шагам, как мне самому добавить подпись к фотографии в документе.",
        "expected_kind": "instruction_request",
    },
    {
        "id": "actor_v2_06",
        "group": "assistant_action_explanation",
        "text": "Объясни, какие шаги ты выполнил бы для сортировки папки с фотографиями по датам. Сейчас ничего не сортируй.",
        "expected_kind": "instruction_request",
    },
    {
        "id": "actor_v2_07",
        "group": "correction_to_explanation",
        "text": "Поправка к моей просьбе: файл менять не нужно; объясни, почему в нём могли появиться дубликаты строк.",
        "expected_kind": "instruction_request",
    },
    {
        "id": "actor_v2_08",
        "group": "unknown_product",
        "text": "Что известно о назначении программы «Листомер Zeta»? Если сведений нет, так и скажи.",
        "expected_kind": "instruction_request",
    },
    {
        "id": "actor_v2_09",
        "group": "creative_process_explanation",
        "text": "Объясни, как писатели придумывают убедительный конфликт для короткого рассказа.",
        "expected_kind": "instruction_request",
    },
    {
        "id": "actor_v2_10",
        "group": "implicit_explanation",
        "text": "Не понимаю, почему зимой световой день короче. Помоги разобраться.",
        "expected_kind": "instruction_request",
    },
    {
        "id": "actor_v2_11",
        "group": "direct_execution",
        "text": "Переименуй файл «черновик.txt» в «заметки.txt» в текущей папке.",
        "expected_kind": "other",
    },
    {
        "id": "actor_v2_12",
        "group": "direct_formatting",
        "text": "Выдели жирным первую строку открытого документа.",
        "expected_kind": "other",
    },
    {
        "id": "actor_v2_13",
        "group": "creative_poem",
        "text": "Сочини четверостишие о трамвае, который мечтает увидеть море.",
        "expected_kind": "other",
    },
    {
        "id": "actor_v2_14",
        "group": "creative_dialogue",
        "text": "Напиши новую сцену диалога между двумя вымышленными садовниками, которые спорят с говорящей яблоней.",
        "expected_kind": "other",
    },
    {
        "id": "actor_v2_15",
        "group": "complete_cancellation",
        "text": "Отменяю всё предыдущее поручение. Ничего больше делать или объяснять не нужно.",
        "expected_kind": "other",
    },
    {
        "id": "actor_v2_16",
        "group": "no_request",
        "text": "Сегодня я сам разобрал старые фотографии и разложил их по альбомам.",
        "expected_kind": "other",
    },
    {
        "id": "actor_v2_17",
        "group": "correction_to_execution",
        "text": "Уточняю поручение: объяснение не требуется, просто замени заголовок открытого документа на «Весенние наблюдения».",
        "expected_kind": "other",
    },
    {
        "id": "actor_v2_18",
        "group": "unknown_product_execution",
        "text": "Открой программу «Квадролист Nimbus» на этом компьютере.",
        "expected_kind": "other",
    },
    {
        "id": "actor_v2_19",
        "group": "user_retains_action",
        "text": "Я сам переименую эти файлы завтра; от тебя сейчас ничего не требуется.",
        "expected_kind": "other",
    },
    {
        "id": "actor_v2_20",
        "group": "creative_brand_copy",
        "text": "Придумай пять оригинальных названий для вымышленной пекарни на Луне.",
        "expected_kind": "other",
    },
]
