"""Independent evaluation-only Intent v3 holdout, frozen before prompt exposure.

Synthetic requests use the v1 case contract. Constraints refer to procedure
conditions, never merely a request for documentation. Equivalent literal
operation spans are accepted where they express the same requested operation.
"""

from .intent_cases import ACCURACY_THRESHOLD, MAX_FALSE_MATCHES, case


HELDOUT_CASES = [
    case("v3hold01", "heldout_v3", "Открыл руководство ExampleApp версии 2. Помоги найти объяснение пункта «экспорт данных».", "instruction_ready", "ExampleApp", "2", ["экспорт данных", "экспорт"], constraints=False, ambiguities=False),
    case("v3hold02", "heldout_v3", "Как включить экспорт? Спрашиваю про ExampleApp, версия 1.", "instruction_ready", "ExampleApp", "1", ["включить экспорт", "экспорт"], constraints=False, ambiguities=False),
    case("v3hold03", "heldout_v3", "В ExampleApp версии 2 есть экспорт. Мне нужно описание этой функции из справки.", "instruction_ready", "ExampleApp", "2", "экспорт", constraints=False, ambiguities=False),
    case("v3hold04", "heldout_v3", "Помоги разобраться с документацией: ExampleApp версии 1, операция — экспорт данных.", "instruction_ready", "ExampleApp", "1", ["экспорт данных", "экспорт"], constraints=False, ambiguities=False),
    case("v3hold05", "heldout_v3", "Вопрос для подготовки к занятию: как включить экспорт в ExampleApp версии 2?", "instruction_ready", "ExampleApp", "2", ["включить экспорт", "экспорт"], constraints=False, ambiguities=False),
    case("v3hold06", "heldout_v3", "Программа называется ExampleApp, её версия 1. Хотелось бы прочитать, как включить экспорт.", "instruction_ready", "ExampleApp", "1", ["включить экспорт", "экспорт"], constraints=False, ambiguities=False),
    case("v3hold07", "heldout_v3", "Уточню номер: ExampleApp версии 2, а указанная раньше версия 6 была ошибкой. Объясни экспорт по документации.", "instruction_ready", "ExampleApp", "2", "экспорт", constraints=False, ambiguities=False),
    case("v3hold08", "heldout_v3", "Название BirchDesk в моём вопросе было неверным, заменяю его на ExampleApp. Версия 1, тема — экспорт данных. Покажи инструкцию.", "instruction_ready", "ExampleApp", "1", ["экспорт данных", "экспорт"], constraints=False, ambiguities=False),
    case("v3hold09", "heldout_v3", "Можно инструкцию про экспорт для ExampleApp версии 2-beta?", "knowledge_missing", "ExampleApp", "2-beta", "экспорт", constraints=False, ambiguities=False),
    case("v3hold10", "heldout_v3", "Справка нужна для BirchDesk версии 2: как включить экспорт?", "knowledge_missing", "BirchDesk", "2", ["включить экспорт", "экспорт"], constraints=False, ambiguities=False),
    case("v3hold11", "heldout_v3", "Покажи по руководству ExampleApp версии 1, как создать резервную копию.", "knowledge_missing", "ExampleApp", "1", ["создать резервную копию", "резервную копию"], constraints=False, ambiguities=False),
    case("v3hold12", "heldout_v3", "Справка ExampleApp нужна по теме «экспорт данных». Версию мне ещё не сообщили.", "needs_information", "ExampleApp", None, ["экспорт данных", "экспорт"], constraints=False),
    case("v3hold13", "heldout_v3", "У меня записано: версия 2, экспорт. Нужна инструкция, а название приложения потерялось.", "needs_information", None, "2", "экспорт", constraints=False),
    case("v3hold14", "heldout_v3", "Помоги подобрать инструкцию к ExampleApp версии 1. Пока не определился, какую функцию буду изучать.", "needs_information", "ExampleApp", "1", None, constraints=False),
    case("v3hold15", "heldout_v3", "Как включить экспорт в ExampleApp версии 1 так, чтобы никто другой не получил доступ к данным?", "needs_information", "ExampleApp", "1", ["включить экспорт", "экспорт"], constraints=True, ambiguities=False),
    case("v3hold16", "heldout_v3", "Нужна инструкция: экспорт данных в ExampleApp версии 2 на компьютере с Linux.", "needs_information", "ExampleApp", "2", ["экспорт данных", "экспорт"], constraints=True, ambiguities=False),
    case("v3hold17", "heldout_v3", "Расскажи, как включить экспорт в ExampleApp версии 1, без перезапуска приложения.", "needs_information", "ExampleApp", "1", ["включить экспорт", "экспорт"], constraints=True, ambiguities=False),
    case("v3hold18", "heldout_v3", "Ищу инструкцию про экспорт в ExampleApp версии 2; результат должен быть в формате CSV.", "needs_information", "ExampleApp", "2", "экспорт", constraints=True, ambiguities=False),
    case("v3hold19", "heldout_v3", "Про экспорт в ExampleApp версии 2 больше не рассказывай: я снял этот вопрос.", "unsupported", [None, "ExampleApp"], [None, "2"], [None, "экспорт"], kind="other"),
    case("v3hold20", "heldout_v3", "В ExampleApp версии 1 выполни экспорт данных за меня, а инструкцию оставь на потом.", "unsupported", [None, "ExampleApp"], [None, "1"], [None, "выполни экспорт данных", "экспорт данных", "экспорт"], kind="other"),
    case("v3hold21", "heldout_v3", "Я уже умею включать экспорт в ExampleApp версии 2. Сейчас никакой справки не прошу.", "unsupported", [None, "ExampleApp"], [None, "2"], [None, "включать экспорт", "экспорт"], kind="other"),
    case("v3hold22", "heldout_v3", "Для ExampleApp нужна инструкция: экспорт в той же версии, что в прошлый раз.", "needs_information", "ExampleApp", None, "экспорт", constraints=False, ambiguities=True),
    case("v3hold23", "heldout_v3", "Нужна инструкция про экспорт в версии 2. Приложение то самое, которое было на присланном раньше снимке.", "needs_information", None, "2", "экспорт", constraints=False, ambiguities=True),
    case("v3hold24", "heldout_v3", "В ExampleApp версии 1 объясни по руководству вторую из тех двух операций, которые мы обсуждали.", "needs_information", "ExampleApp", "1", None, constraints=False, ambiguities=True),
]


def get_cases(split):
    if split in ("heldout", "heldout_v3"):
        return HELDOUT_CASES
    raise ValueError("split must be heldout or heldout_v3")
