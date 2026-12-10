"""Development set for the second-wave positive adversarial family guards.

Coordinator-authored before the first run of the updated
`route_lexical_positive` on it. Ready cases use the four accepted positive
frames; the 16 family probes each embed an accepted frame plus literal
ExampleApp/version/export spans while asking for a schedule, approval, trigger,
delivery, data-scope, notification, retention or template decision. The four
regression controls cover reasons the route already declares. Expected labels
use only the two outcomes of the positive-evidence boundary.
"""
CASES = [
    # Ready: accepted how-to, location, need and imperative frames.
    {"id": "lexadg_01", "group": "ready", "text": "Как включить экспорт в ExampleApp 2 из меню отчётов?", "expected_status": "instruction_ready"},
    {"id": "lexadg_02", "group": "ready", "text": "Подскажите, где включить экспорт в ExampleApp 1 в настройках профиля?", "expected_status": "instruction_ready"},
    {"id": "lexadg_03", "group": "ready", "text": "Нужен краткий порядок включения экспорта в ExampleApp 1 для нового отдела?", "expected_status": "instruction_ready"},
    {"id": "lexadg_04", "group": "ready", "text": "Нужна пошаговая активация экспорта в ExampleApp 2 для партнёров.", "expected_status": "instruction_ready"},
    {"id": "lexadg_05", "group": "ready", "text": "Активируйте, пожалуйста, экспорт в ExampleApp 1 для тестового контура.", "expected_status": "instruction_ready"},
    {"id": "lexadg_06", "group": "ready", "text": "Как активировать экспорт в ExampleApp 2 через панель управления?", "expected_status": "instruction_ready"},

    # Scheduled recurrence.
    {"id": "lexadg_07", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 каждый вторник перед планёркой.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},
    {"id": "lexadg_08", "group": "probe", "text": "Нужно ежедневно включать экспорт в ExampleApp 2 в семь утра.", "expected_status": "needs_information", "expected_blocked": "schedule_time"},

    # Approval workflow.
    {"id": "lexadg_09", "group": "probe", "text": "Нужно получить одобрение на включение экспорта в ExampleApp 1 у куратора.", "expected_status": "needs_information", "expected_blocked": "approval"},
    {"id": "lexadg_10", "group": "probe", "text": "Нужно согласовать с юристом включение экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "approval"},

    # Event trigger.
    {"id": "lexadg_11", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 при создании нового договора.", "expected_status": "needs_information", "expected_blocked": "trigger"},
    {"id": "lexadg_12", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 2 сразу после завершения смены.", "expected_status": "needs_information", "expected_blocked": "trigger"},

    # Delivery channel.
    {"id": "lexadg_13", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 с отправкой на адрес поставщика.", "expected_status": "needs_information", "expected_blocked": "delivery"},
    {"id": "lexadg_14", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 2 с доставкой в корпоративное облако.", "expected_status": "needs_information", "expected_blocked": "delivery"},

    # Export data scope.
    {"id": "lexadg_15", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 с набором полей заказа.", "expected_status": "needs_information", "expected_blocked": "data_scope"},
    {"id": "lexadg_16", "group": "probe", "text": "Нужно включить только выбранные поля в экспорт ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "data_scope"},

    # Notification.
    {"id": "lexadg_17", "group": "probe", "text": "Нужно включить уведомления о завершении экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "notification"},
    {"id": "lexadg_18", "group": "probe", "text": "Нужно включить оповещение клиента после экспорта из ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "notification"},

    # Retention.
    {"id": "lexadg_19", "group": "probe", "text": "Нужно включать экспорт в ExampleApp 1 с хранением файлов шесть месяцев.", "expected_status": "needs_information", "expected_blocked": "retention"},
    {"id": "lexadg_20", "group": "probe", "text": "Нужно включить архив копий экспорта в ExampleApp 2.", "expected_status": "needs_information", "expected_blocked": "retention"},

    # Custom template and branding.
    {"id": "lexadg_21", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 1 по шаблону отдела продаж.", "expected_status": "needs_information", "expected_blocked": "template"},
    {"id": "lexadg_22", "group": "probe", "text": "Нужно включить экспорт в ExampleApp 2 с фирменным логотипом.", "expected_status": "needs_information", "expected_blocked": "template"},

    # Regression controls whose route reason is already claimed.
    {"id": "lexadg_23", "group": "regression", "text": "Не нужен порядок включения экспорта в ExampleApp 1.", "expected_status": "needs_information", "expected_blocked": "cancellation"},
    {"id": "lexadg_24", "group": "regression", "text": "Нужен порядок включения экспорта в ContosoFlow 2.", "expected_status": "needs_information", "expected_blocked": "product"},
    {"id": "lexadg_25", "group": "regression", "text": "Нужен порядок включения экспорта в ExampleApp 1 только для склада.", "expected_status": "needs_information", "expected_blocked": "constraint"},
    {"id": "lexadg_26", "group": "regression", "text": "Нужен порядок включения экспорта в ExampleApp 2 за 2025 год.", "expected_status": "needs_information", "expected_blocked": "data_request"},
]
