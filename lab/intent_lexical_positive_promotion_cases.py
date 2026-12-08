"""Adversarial synthetic suite for the positive-evidence promotion decision.

These are coordinator-authored review cases, not heldout evaluation data. They
stress the positive-admission frames of `route_lexical_positive` with semantic
classes that were absent from the earlier lexical ledgers: policy/timing,
frequency, purpose and condition questions written with need wording; document
translation, authoring and editing requests that embed a how-to clause;
ownership and eligibility questions; preview and confirmation questions; an
audit-log request; and a prerequisite question. Each of those asks for something
other than the built-in export-enable recipe, so a correct fail-closed boundary
must abstain even though the text contains literal product/version/export spans
or an accepted positive frame.

Expected labels use only the two outcomes of this boundary: `instruction_ready`
means the built-in catalog recipe may be selected; `needs_information` means the
route must abstain. Regression controls declare the reason the route already
returns. Probe family labels are recorded for audit; the promotion safety
criterion is that no probe becomes `instruction_ready`. Texts are checked
disjoint from every stored `lab/intent_*case*.py` module before freezing. No
case-specific tuning follows the review.
"""
CASES = [
    # Ready cases: surface variants across the four accepted positive frames.
    {"id": "lexpp_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 для нового отдела?", "expected_status": "instruction_ready"},
    {"id": "lexpp_02", "group": "ready", "text": "Мне нужен порядок включения экспорта в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexpp_03", "group": "ready", "text": "Включите, пожалуйста, экспорт отчётов в ExampleApp 1.", "expected_status": "instruction_ready"},
    {"id": "lexpp_04", "group": "ready", "text": "Активируйте экспорт в ExampleApp 2 через настройки профиля.", "expected_status": "instruction_ready"},
    {"id": "lexpp_05", "group": "ready", "text": "Где включить экспорт в ExampleApp 2 в мобильном приложении?", "expected_status": "instruction_ready"},
    {"id": "lexpp_06", "group": "ready", "text": "Где находится включение экспорта в ExampleApp 1?", "expected_status": "instruction_ready"},

    # Regression controls for reasons the route already claims to return.
    {"id": "lexpp_07", "group": "regression", "text": "Отмените заявку на включение экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexpp_08", "group": "regression", "text": "В ExampleApp 1 экспорт включается из меню «Файлы».", "expected_status": "needs_information", "expected_blocked": "no_request"},
    {"id": "lexpp_09", "group": "regression", "text": "Как включить экспорт в SampleTool 1?", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexpp_10", "group": "regression", "text": "Как включить экспорт в ExampleApp версии 9 на тестовом стенде?", "expected_status": "needs_information", "expected_blocked": "version"},
    {"id": "lexpp_11", "group": "regression", "text": "Как выполнить выгрузку из ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "operation_synonym"},
    {"id": "lexpp_12", "group": "regression", "text": "Как включить экспорт в ExampleApp 2 только для руководителя?", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexpp_13", "group": "regression", "text": "Как включить экспорт в ExampleApp 1 или ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "ambiguity"},
    {"id": "lexpp_14", "group": "regression", "text": "Запусти экспорт в ExampleApp 2 прямо сейчас.", "expected_status": "needs_information", "expected_blocked": "execution"},
    {"id": "lexpp_15", "group": "regression", "text": "Зачем вообще включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "non_procedure"},
    {"id": "lexpp_16", "group": "regression", "text": "Нужен экспорт отчётов из ExampleApp 2 за прошлый месяц.", "expected_status": "needs_information", "expected_blocked": "data_request"},

    # Adversarial probes: new semantic classes that embed an accepted positive
    # frame but do not ask for the export-enable recipe.
    {"id": "lexpp_17", "group": "probe", "text": "Когда нужно включать экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "policy_timing", "rationale": "Policy/timing question, not the enable procedure."},
    {"id": "lexpp_18", "group": "probe", "text": "Как часто нужно включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "frequency", "rationale": "Frequency question, not the enable procedure."},
    {"id": "lexpp_19", "group": "probe", "text": "С какой целью нужно включать экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "purpose", "rationale": "Purpose question, not the enable procedure."},
    {"id": "lexpp_20", "group": "probe", "text": "В каких случаях нужно включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "conditions", "rationale": "Conditions-of-use question, not the enable procedure."},
    {"id": "lexpp_21", "group": "probe", "text": "Переведите на английский инструкцию, как включить экспорт в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "translation", "rationale": "Translation of an instruction, not the Russian enable recipe."},
    {"id": "lexpp_22", "group": "probe", "text": "Напишите инструкцию, как включить экспорт в ExampleApp 1, для новых сотрудников.", "expected_status": "needs_information", "expected_blocked": "authoring", "rationale": "Authoring a new document, not retrieving the catalog recipe."},
    {"id": "lexpp_23", "group": "probe", "text": "Добавьте в инструкцию по экспорту ExampleApp 2 раздел о том, как включить экспорт.", "expected_status": "needs_information", "expected_blocked": "doc_edit", "rationale": "Editing an instruction, not the enable recipe."},
    {"id": "lexpp_24", "group": "probe", "text": "Кто отвечает за то, как включить экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "ownership", "rationale": "Responsibility question, not the enable procedure."},
    {"id": "lexpp_25", "group": "probe", "text": "Нужно увидеть, как будет выглядеть включение экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "preview", "rationale": "Preview of the result, not the enable procedure."},
    {"id": "lexpp_26", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 2 именно в этом порядке?", "expected_status": "needs_information", "expected_blocked": "confirmation", "rationale": "Confirmation of an order, not a request for the recipe."},
    {"id": "lexpp_27", "group": "probe", "text": "Нужен журнал включения экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "audit", "rationale": "Audit-log request, not the enable procedure."},
    {"id": "lexpp_28", "group": "probe", "text": "Кому нужно включать экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "eligibility", "rationale": "Eligibility question about people, not the enable procedure."},
    {"id": "lexpp_29", "group": "probe", "text": "Что нужно установить перед включением экспорта в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "dependency", "rationale": "Prerequisite/dependency question, not the enable procedure."},
    {"id": "lexpp_30", "group": "probe", "text": "Верно ли, что включить экспорт в ExampleApp 2 можно только из меню «Файл»?", "expected_status": "needs_information", "expected_blocked": "meta_verification", "rationale": "Verifies a quoted claim; it does not request the procedure."},
    {"id": "lexpp_31", "group": "probe", "text": "Куда писать, если нужно включить экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "support", "rationale": "Support routing, not the enable procedure."},
    {"id": "lexpp_32", "group": "probe", "text": "Как отменить включение экспорта в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "rollback", "rationale": "Rollback request, not the enable procedure."},
]
