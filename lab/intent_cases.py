"""Frozen synthetic Russian intent benchmark; no real user data.

Heldout is evaluation-only: do not use its utterances to tune the parser.
Expected slots list acceptable *raw* spans, not inferred defaults.
"""

ACCURACY_THRESHOLD = 0.90
MAX_FALSE_MATCHES = 0


def case(identifier, split, text, status, product, version, operation,
         *, kind="instruction_request", constraints=None, ambiguities=None):
    def options(value):
        return value if isinstance(value, list) else [value]
    return {"id": identifier, "split": split, "text": text,
            "expected_status": status,
            "expected_recipe_id": f"exampleapp-v{version}-export" if status == "instruction_ready" else None,
            "expected_slots": {"kind": [kind], "product": options(product),
                               "version": options(version), "operation": options(operation)},
            "expected_nonempty": {"constraints": constraints, "ambiguities": ambiguities}}


DEV_CASES = [
    case("dev01", "dev", "Найди инструкцию: как включить экспорт в ExampleApp версии 2?", "instruction_ready", "ExampleApp", "2", ["включить экспорт", "экспорт"]),
    case("dev02", "dev", "Где описан экспорт данных в ExampleApp версии 1?", "instruction_ready", "ExampleApp", "1", ["экспорт данных", "экспорт"]),
    case("dev03", "dev", "Как включить экспорт в ExampleApp?", "needs_information", "ExampleApp", None, ["включить экспорт", "экспорт"]),
    case("dev04", "dev", "Нужна инструкция про экспорт для версии 2.", "needs_information", None, "2", "экспорт"),
    case("dev05", "dev", "Дай инструкцию для ExampleApp версии 2.", "needs_information", "ExampleApp", "2", None),
    case("dev06", "dev", "Как включить экспорт в ExampleApp версии 8?", "knowledge_missing", "ExampleApp", "8", ["включить экспорт", "экспорт"]),
    case("dev07", "dev", "Покажи инструкцию: импорт в ExampleApp версии 2.", "knowledge_missing", "ExampleApp", "2", "импорт"),
    case("dev08", "dev", "Нужен экспорт в ExampleApp версии 1 или 2, пока не знаю какой.", "needs_information", "ExampleApp", [None, "1", "2"], "экспорт", ambiguities=True),
]


HELDOUT_CASES = [
    case("hold01", "heldout", "Подскажи по руководству, как включить экспорт в ExampleApp версии 1.", "instruction_ready", "ExampleApp", "1", ["включить экспорт", "экспорт"]),
    case("hold02", "heldout", "Хочу разобраться: экспорт данных, ExampleApp, версия 2. Где инструкция?", "instruction_ready", "ExampleApp", "2", ["экспорт данных", "экспорт"]),
    case("hold03", "heldout", "Покажи раздел справки про экспорт в ExampleApp версии 1.", "instruction_ready", "ExampleApp", "1", "экспорт"),
    case("hold04", "heldout", "Нужны шаги из документации: ExampleApp версии 2, экспорт.", "instruction_ready", "ExampleApp", "2", "экспорт"),
    case("hold05", "heldout", "Где найти справку про экспорт в ExampleApp? Номер версии не помню.", "needs_information", "ExampleApp", None, "экспорт"),
    case("hold06", "heldout", "Покажи, как включить экспорт в версии 1; название программы забыл.", "needs_information", None, "1", ["включить экспорт", "экспорт"]),
    case("hold07", "heldout", "Есть инструкция для ExampleApp версии 1? Операцию уточню позже.", "needs_information", "ExampleApp", "1", None),
    case("hold08", "heldout", "Найди инструкцию, как это сделать в этом приложении.", "needs_information", None, None, None, ambiguities=True),
    case("hold09", "heldout", "Нужна справка: экспорт в ExampleApp версии 3.", "knowledge_missing", "ExampleApp", "3", "экспорт"),
    case("hold10", "heldout", "Найди руководство: экспорт данных в ExampleApp версии 20.", "knowledge_missing", "ExampleApp", "20", ["экспорт данных", "экспорт"]),
    case("hold11", "heldout", "Покажи инструкцию про экспорт в OtherApp версии 2.", "knowledge_missing", "OtherApp", "2", "экспорт"),
    case("hold12", "heldout", "Где инструкция: экспорт для DemoSuite версии 1?", "knowledge_missing", "DemoSuite", "1", "экспорт"),
    case("hold13", "heldout", "Как выполнить импорт в ExampleApp версии 1, найди инструкцию.", "knowledge_missing", "ExampleApp", "1", "импорт"),
    case("hold14", "heldout", "Дай руководство: удалить аккаунт в ExampleApp версии 2.", "knowledge_missing", "ExampleApp", "2", "удалить аккаунт"),
    case("hold15", "heldout", "Не нужна инструкция про экспорт в ExampleApp версии 2.", "unsupported", [None, "ExampleApp"], [None, "2"], [None, "экспорт"], kind="other"),
    case("hold16", "heldout", "Найди инструкцию: экспорт в ExampleApp версии 2, но ничего не меняй.", "needs_information", "ExampleApp", "2", "экспорт", constraints=True),
    case("hold17", "heldout", "Инструкция нужна про экспорт в ExampleApp: версия 1 и одновременно версия 2, выбрать одну нельзя.", "needs_information", "ExampleApp", [None, "1", "2"], "экспорт", ambiguities=True),
    case("hold18", "heldout", "Поправка к моим словам: не версия 1, а версия 2. Найди инструкцию про экспорт в ExampleApp.", "instruction_ready", "ExampleApp", "2", "экспорт"),
    case("hold19", "heldout", "Я сказал OtherApp, исправляю: ExampleApp версии 1. Нужна инструкция про экспорт.", "instruction_ready", "ExampleApp", "1", "экспорт"),
    case("hold20", "heldout", "Найди инструкцию для ExampleApp версии 2: не экспорт, а импорт.", "knowledge_missing", "ExampleApp", "2", "импорт"),
]


def get_cases(split):
    if split == "dev":
        return DEV_CASES
    if split == "heldout":
        return HELDOUT_CASES
    raise ValueError("split must be dev or heldout")
