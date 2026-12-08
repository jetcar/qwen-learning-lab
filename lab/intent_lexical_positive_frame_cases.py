"""Development contracts for positive-frame guards.

These are coordinator-authored development cases, not heldout evaluation data.
They verify the 2026-12-08 second development step after the positive-evidence
promotion denial: the ten false-ready families (policy/timing, frequency,
purpose, conditions, ownership, preview, confirmation, audit, eligibility,
dependency) must be vetoed inside `route_lexical_positive` while the accepted
how-to, need, imperative and location frames stay `instruction_ready`.

Every probe embeds an accepted positive frame plus literal
ExampleApp/version/export spans but asks for something other than the built-in
export-enable recipe, so a correct fail-closed boundary must abstain with the
declared family reason. Labels use only the two route outcomes; texts are checked
disjoint from every stored `lab/intent_*case*.py` module before freezing. The
32-case positive promotion suite is a regression ledger and is not retuned here.
"""
CASES = [
    # Ready cases: surface variants across the four accepted positive frames.
    {"id": "lexpf_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 1 из нового рабочего пространства?", "expected_status": "instruction_ready"},
    {"id": "lexpf_02", "group": "ready", "text": "Мне нужен порядок включения экспорта в ExampleApp 2 для отдела продаж.", "expected_status": "instruction_ready"},
    {"id": "lexpf_03", "group": "ready", "text": "Включите экспорт данных в ExampleApp 1, пожалуйста.", "expected_status": "instruction_ready"},
    {"id": "lexpf_04", "group": "ready", "text": "Активируйте экспорт отчётов в ExampleApp 2.", "expected_status": "instruction_ready"},
    {"id": "lexpf_05", "group": "ready", "text": "Где включить экспорт в ExampleApp 1 на планшете?", "expected_status": "instruction_ready"},
    {"id": "lexpf_06", "group": "ready", "text": "ExampleApp 2: где находится включение экспорта отчётов?", "expected_status": "instruction_ready"},

    # Probes: two per false-ready family from the 2026-12-08 promotion review.
    {"id": "lexpf_07", "group": "probe", "text": "Когда нужно включать экспорт в ExampleApp 2 по новому регламенту?", "expected_status": "needs_information", "expected_blocked": "policy_timing"},
    {"id": "lexpf_08", "group": "probe", "text": "В какое время нужно включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "policy_timing"},
    {"id": "lexpf_09", "group": "probe", "text": "Как часто следует включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "frequency"},
    {"id": "lexpf_10", "group": "probe", "text": "С какой частотой нужно включать экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "frequency"},
    {"id": "lexpf_11", "group": "probe", "text": "С какой целью нужно включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "purpose"},
    {"id": "lexpf_12", "group": "probe", "text": "В каких целях нужно включать экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "purpose"},
    {"id": "lexpf_13", "group": "probe", "text": "В каких случаях требуется включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "conditions"},
    {"id": "lexpf_14", "group": "probe", "text": "При каких условиях нужно включать экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "conditions"},
    {"id": "lexpf_15", "group": "probe", "text": "Кто отвечает за инструкцию, как включить экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "ownership"},
    {"id": "lexpf_16", "group": "probe", "text": "Кому принадлежит настройка, где включить экспорт в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "ownership"},
    {"id": "lexpf_17", "group": "probe", "text": "Нужно понять, как будет выглядеть включение экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "preview"},
    {"id": "lexpf_18", "group": "probe", "text": "Мне нужно увидеть предварительный просмотр включения экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "preview"},
    {"id": "lexpf_19", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 строго по этой инструкции?", "expected_status": "needs_information", "expected_blocked": "confirmation"},
    {"id": "lexpf_20", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 2 в таком порядке — подтвердите.", "expected_status": "needs_information", "expected_blocked": "confirmation"},
    {"id": "lexpf_21", "group": "probe", "text": "Мне нужна история включения экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "audit"},
    {"id": "lexpf_22", "group": "probe", "text": "Нужно посмотреть аудит включения экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "audit"},
    {"id": "lexpf_23", "group": "probe", "text": "Кому нужно включать экспорт в ExampleApp 2 по должности?", "expected_status": "needs_information", "expected_blocked": "eligibility"},
    {"id": "lexpf_24", "group": "probe", "text": "Каким сотрудникам нужно включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "eligibility"},
    {"id": "lexpf_25", "group": "probe", "text": "Какие компоненты нужно установить до включения экспорта в ExampleApp 2?", "expected_status": "needs_information", "expected_blocked": "dependency"},
    {"id": "lexpf_26", "group": "probe", "text": "Нужно сначала настроить профиль, а затем включать экспорт в ExampleApp 1?", "expected_status": "needs_information", "expected_blocked": "dependency"},
]
