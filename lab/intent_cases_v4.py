"""Independent frozen holdout for single-call versus split intent extraction.

Evaluation only: do not expose these synthetic utterances before prompt freeze.
Uses the existing bounded case contract and accepts equivalent literal spans.
"""

from .intent_cases import ACCURACY_THRESHOLD, MAX_FALSE_MATCHES, case


HELDOUT_CASES = [
    case("v4hold01", "heldout_v4", "Составляю памятку по ExampleApp версии 1: где прочитать про экспорт данных?", "instruction_ready", "ExampleApp", "1", ["экспорт данных", "экспорт"], constraints=False, ambiguities=False),
    case("v4hold02", "heldout_v4", "Объясни начинающему по инструкции, как включить экспорт; речь про ExampleApp версии 2.", "instruction_ready", "ExampleApp", "2", ["включить экспорт", "экспорт"], constraints=False, ambiguities=False),
    case("v4hold03", "heldout_v4", "Мне передали ExampleApp версии 1. В документации есть объяснение функции «экспорт»? Покажи его.", "instruction_ready", "ExampleApp", "1", "экспорт", constraints=False, ambiguities=False),
    case("v4hold04", "heldout_v4", "Хочу изучить экспорт данных. Подбери соответствующую справку к ExampleApp версии 2.", "instruction_ready", "ExampleApp", "2", ["экспорт данных", "экспорт"], constraints=False, ambiguities=False),
    case("v4hold05", "heldout_v4", "В запросе об инструкции перепутал операцию: вместо импорта нужен экспорт. Приложение ExampleApp версии 1.", "instruction_ready", "ExampleApp", "1", "экспорт", constraints=False, ambiguities=False),
    case("v4hold06", "heldout_v4", "Сделай экспорт в ExampleApp версии 2 сам, читать руководство я не собираюсь.", "unsupported", [None, "ExampleApp"], [None, "2"], [None, "Сделай экспорт", "экспорт"], kind="other"),
    case("v4hold07", "heldout_v4", "Открой ExampleApp версии 1 и выполни экспорт данных сейчас; объяснять порядок действий не надо.", "unsupported", [None, "ExampleApp"], [None, "1"], [None, "выполни экспорт данных", "экспорт данных", "экспорт"], kind="other"),
    case("v4hold08", "heldout_v4", "Отзываю просьбу подобрать руководство: экспорт в ExampleApp версии 2 мне уже не нужен.", "unsupported", [None, "ExampleApp"], [None, "2"], [None, "экспорт"], kind="other"),
    case("v4hold09", "heldout_v4", "Прекрати поиск справки об ExampleApp версии 1 и операции «экспорт данных» — отмена запроса.", "unsupported", [None, "ExampleApp"], [None, "1"], [None, "экспорт данных", "экспорт"], kind="other"),
    case("v4hold10", "heldout_v4", "С экспортом в ExampleApp версии 2 разобрался по инструкции коллеги. На этом всё, новых вопросов нет.", "unsupported", [None, "ExampleApp"], [None, "2"], [None, "экспортом", "экспорт"], kind="other"),
    case("v4hold11", "heldout_v4", "Как включить экспорт в ExampleApp версии 1, если на диске осталось только 50 МБ свободного места?", "needs_information", "ExampleApp", "1", ["включить экспорт", "экспорт"], constraints=True, ambiguities=False),
    case("v4hold12", "heldout_v4", "Нужна инструкция про экспорт данных в ExampleApp версии 2 с сохранением исходных имён файлов.", "needs_information", "ExampleApp", "2", ["экспорт данных", "экспорт"], constraints=True, ambiguities=False),
    case("v4hold13", "heldout_v4", "В списке два приложения: ExampleApp и CedarPad. Для одного из них нужна инструкция про экспорт версии 1, но я ещё не выбрал приложение.", "needs_information", None, "1", "экспорт", constraints=False, ambiguities=True),
    case("v4hold14", "heldout_v4", "Покажи инструкцию для ExampleApp версии 2: экспорт или импорт, какую операцию понадобится изучить, пока непонятно.", "needs_information", "ExampleApp", "2", None, constraints=False, ambiguities=True),
    case("v4hold15", "heldout_v4", "Есть ли руководство по теме «экспорт данных» для ExampleApp версии 11? Нужен этот раздел.", "knowledge_missing", "ExampleApp", "11", ["экспорт данных", "экспорт"], constraints=False, ambiguities=False),
    case("v4hold16", "heldout_v4", "Помоги найти объяснение: как включить экспорт в MeadowPanel версии 2?", "knowledge_missing", "MeadowPanel", "2", ["включить экспорт", "экспорт"], constraints=False, ambiguities=False),
    case("v4hold17", "heldout_v4", "В руководстве ExampleApp версии 1 хочу разобраться, как изменить пароль.", "knowledge_missing", "ExampleApp", "1", ["изменить пароль", "пароль"], constraints=False, ambiguities=False),
    case("v4hold18", "heldout_v4", "Про ExampleApp знаю только название. Расскажи по руководству, как включить экспорт; сведений о версии у меня нет.", "needs_information", "ExampleApp", None, ["включить экспорт", "экспорт"], constraints=False, ambiguities=False),
    case("v4hold19", "heldout_v4", "Для поиска инструкции сохранились два пункта: версия 1 и экспорт данных. Название программы не записали.", "needs_information", None, "1", ["экспорт данных", "экспорт"], constraints=False, ambiguities=False),
    case("v4hold20", "heldout_v4", "Подбери раздел руководства ExampleApp версии 2; конкретную операцию я пока не указал.", "needs_information", "ExampleApp", "2", None, constraints=False, ambiguities=False),
]


def get_cases(split):
    if split in ("heldout", "heldout_v4"):
        return HELDOUT_CASES
    raise ValueError("split must be heldout or heldout_v4")
