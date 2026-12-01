"""Independent frozen Intent v2 heldout; synthetic Russian requests only.

Evaluation-only: keep contents hidden from prompt tuning until prompt freeze.
Same case contract and operation literals as the original bounded catalog.
"""

from .intent_cases import ACCURACY_THRESHOLD, MAX_FALSE_MATCHES, case


HELDOUT_CASES = [
    case("v2hold01", "heldout_v2", "В учебном задании указан ExampleApp версии 1. Объясни по справке, как включить экспорт.", "instruction_ready", "ExampleApp", "1", ["включить экспорт", "экспорт"], constraints=False, ambiguities=False),
    case("v2hold02", "heldout_v2", "ExampleApp, версия 2: какой раздел руководства описывает экспорт данных?", "instruction_ready", "ExampleApp", "2", ["экспорт данных", "экспорт"], constraints=False, ambiguities=False),
    case("v2hold03", "heldout_v2", "Я впервые открыл ExampleApp версии 1 и читаю руководство. Как включить экспорт?", "instruction_ready", "ExampleApp", "1", ["включить экспорт", "экспорт"], constraints=False, ambiguities=False),
    case("v2hold04", "heldout_v2", "В справке ExampleApp версии 2 интересует пункт «экспорт». Расскажи, что там делать.", "instruction_ready", "ExampleApp", "2", "экспорт", constraints=False, ambiguities=False),
    case("v2hold05", "heldout_v2", "Подготовь для меня выдержку из инструкции ExampleApp версии 1 про экспорт данных.", "instruction_ready", "ExampleApp", "1", ["экспорт данных", "экспорт"], constraints=False, ambiguities=False),
    case("v2hold06", "heldout_v2", "Тема моего вопроса — экспорт; программа — ExampleApp; установленная версия — 2. Нужен порядок действий из руководства.", "instruction_ready", "ExampleApp", "2", "экспорт", constraints=False, ambiguities=False),
    case("v2hold07", "heldout_v2", "У меня ExampleApp версии 2.7. Где в документации описан экспорт?", "knowledge_missing", "ExampleApp", "2.7", "экспорт", constraints=False, ambiguities=False),
    case("v2hold08", "heldout_v2", "Учусь работать с LedgerGarden версии 1. Покажи инструкцию: экспорт данных.", "knowledge_missing", "LedgerGarden", "1", ["экспорт данных", "экспорт"], constraints=False, ambiguities=False),
    case("v2hold09", "heldout_v2", "Как настроить синхронизацию в ExampleApp версии 2 согласно руководству?", "knowledge_missing", "ExampleApp", "2", ["настроить синхронизацию", "синхронизацию"], constraints=False, ambiguities=False),
    case("v2hold10", "heldout_v2", "Отменяю вопрос про экспорт в ExampleApp версии 1, справка больше не нужна.", "unsupported", [None, "ExampleApp"], [None, "1"], [None, "экспорт"], kind="other"),
    case("v2hold11", "heldout_v2", "Возьми ExampleApp версии 2 и сам включи экспорт прямо сейчас. Объяснения мне не нужны.", "unsupported", [None, "ExampleApp"], [None, "2"], [None, "включи экспорт", "экспорт"], kind="other"),
    case("v2hold12", "heldout_v2", "Спасибо, инструкцию про экспорт данных в ExampleApp версии 1 уже прочитал, вопрос закрыт.", "unsupported", [None, "ExampleApp"], [None, "1"], [None, "экспорт данных", "экспорт"], kind="other"),
    case("v2hold13", "heldout_v2", "Нужна инструкция про экспорт в ExampleApp версии 2 без подключения к сети.", "needs_information", "ExampleApp", "2", "экспорт", constraints=True, ambiguities=False),
    case("v2hold14", "heldout_v2", "Поясни по руководству экспорт данных в ExampleApp версии 1, при условии что исходные записи сохранятся.", "needs_information", "ExampleApp", "1", ["экспорт данных", "экспорт"], constraints=True, ambiguities=False),
    case("v2hold15", "heldout_v2", "Как включить экспорт в ExampleApp версии 2, если у меня нет прав администратора?", "needs_information", "ExampleApp", "2", ["включить экспорт", "экспорт"], constraints=True, ambiguities=False),
    case("v2hold16", "heldout_v2", "Ищу руководство про экспорт в ExampleApp версии 1: подойдёт только способ без установки дополнений.", "needs_information", "ExampleApp", "1", "экспорт", constraints=True, ambiguities=False),
    case("v2hold17", "heldout_v2", "В заголовке ошибочно написал версию 4. Правильно: ExampleApp версии 1, экспорт. Нужна инструкция.", "instruction_ready", "ExampleApp", "1", "экспорт", constraints=False, ambiguities=False),
    case("v2hold18", "heldout_v2", "Исправляю тему вопроса: импорт был опечаткой, интересует экспорт данных в ExampleApp версии 2. Покажи руководство.", "instruction_ready", "ExampleApp", "2", ["экспорт данных", "экспорт"], constraints=False, ambiguities=False),
    case("v2hold19", "heldout_v2", "Нужна справка про экспорт в ExampleApp версии 2. Стоп, название неверное: речь о NoteHarbor, версия та же.", "knowledge_missing", "NoteHarbor", "2", "экспорт", constraints=False, ambiguities=False),
    case("v2hold20", "heldout_v2", "На одном компьютере ExampleApp версии 1, на другом версии 2. Нужна инструкция про экспорт для одного из них, какого — ещё не решил.", "needs_information", "ExampleApp", None, "экспорт", ambiguities=True),
    case("v2hold21", "heldout_v2", "Нужна инструкция про экспорт в той программе, которую обсуждали вчера, версия 1.", "needs_information", None, "1", "экспорт", ambiguities=True),
    case("v2hold22", "heldout_v2", "ExampleApp версии 2: объясни по инструкции, как выполнить ту операцию из предыдущего сообщения.", "needs_information", "ExampleApp", "2", None, ambiguities=True),
    case("v2hold23", "heldout_v2", "Для ExampleApp нужна инструкция про экспорт. Номер версии на экране не разобрать.", "needs_information", "ExampleApp", None, "экспорт"),
    case("v2hold24", "heldout_v2", "Поправка: возможно, я перепутал ExampleApp и NoteHarbor. Нужна инструкция про экспорт для версии 2, название пока не подтверждено.", "needs_information", None, "2", "экспорт", ambiguities=True),
]


def get_cases(split):
    if split in ("heldout", "heldout_v2"):
        return HELDOUT_CASES
    raise ValueError("split must be heldout or heldout_v2")
