"""Deterministic catalog-ready routing from literal source spans.

This boundary deliberately uses no model output. It recognizes only literal
product, version, and export-operation spans plus an explicit set of blocking
cues, and otherwise abstains.
"""
import re

from .intent import CATALOG
from .intent_request_gate import has_request_signal

PRODUCT = re.compile(r"exampleapp", flags=re.IGNORECASE)
VERSION = re.compile(
    r"(?:exampleapp\s*(?:версии|версия)?\s*|версии\s*|версия\s*|v)(\d+)",
    flags=re.IGNORECASE,
)
OPERATION = re.compile(r"\bэкспорт", flags=re.IGNORECASE)
OTHER_OPERATION = re.compile(r"\bвыгруз", flags=re.IGNORECASE)

# Approved inflected forms only; the bare `\bотмен\b` cue missed `Отмени`.
CANCELLATION_FORMS = (
    "отмените", "отменить", "отменил", "отменила", "отменили",
    "отменяете", "отменяют", "отменяет", "отменяем", "отменял", "отменяла",
    "отменяли", "отменяю", "отменяешь", "отменяя", "отменяющий",
    "отменена", "отменено", "отменены", "отменён", "отмене", "отменой",
    "отмени", "отменю", "отменит", "отменят", "отмена", "отмены", "отмену",
)
CANCELLATION = re.compile(r"\b(?:" + "|".join(CANCELLATION_FORMS) + r")\b", re.I)

BLOCKERS = (
    (re.compile(r"\b(придумай|сочини|стих|сказк|рассказ|слоган|шутк|анекдот)", re.I), "creative"),
    (re.compile(r"\b(выполни|запусти|пришли|отправь|удали|измени)\b", re.I), "execution"),
    (re.compile(r"\bсам\s+(включи|сделай|настрой|запусти|выполни)|\bза меня\b", re.I), "execution"),
    (CANCELLATION, "cancellation"),
    (re.compile(r"\b(не нужн|не надо|больше не)\b", re.I), "cancellation"),
    (re.compile(r"\b(без|если|при условии|только если)\b", re.I), "constraint"),
    (re.compile(r"\b(или|версий|может быть)\b", re.I), "ambiguity"),
    (re.compile(r"\b(почему|зачем|что делает|что такое|для чего|какой результат|сколько|правда ли)\b", re.I), "non_procedure"),
)

ABSTAIN = {"status": "needs_information", "reason": "lexical_route_abstain"}

# Structural vetoes for the guarded experimental boundary. These are applied
# only to a would-be `instruction_ready` decision, so every existing abstention
# keeps its original reason. Each family comes from the 2026-12-07 promotion
# review findings.
_DECIMAL_VERSION = re.compile(
    r"(?:\bexampleapp\s*(?:версии|версия)?\s*|\bверси[ия]\s*|\bv)\s*\d+\.\d+",
    flags=re.IGNORECASE,
)
_MULTI_VERSION = re.compile(
    r"\bверси\w*\s+\d+(?:\.\d+)?\s+(?:и|или)\s+\d+(?:\.\d+)?\b"
    r"|\b\d+(?:\.\d+)?\s+(?:и|или)\s+\d+(?:\.\d+)?\s+верси\w*",
    flags=re.IGNORECASE,
)
_YES_NO = re.compile(r"\b(?:можно ли|верно ли|правда ли|неужели)\b|\bли\b", re.I)
_STATE_FACT = re.compile(
    r"\b(?:включ[её]н[аоы]?|выключен[аоы]?|настроен[аоы]?|доступен[аоы]?)\b"
    r"|\bпо умолчанию\b",
    flags=re.IGNORECASE,
)
_EXPLANATION = re.compile(
    r"\b(?:объясни\w*|как работает|как устроен\w*|что делает)\b", re.I)
_DEFINITION = re.compile(
    r"\b(?:что такое|это что|что значит|что означает|означает)\b", re.I)
_CONSTRAINT_EXTRA = re.compile(
    r"\b(?:только для|только на|только в|лишь для|исключительно для)\b", re.I)
_DATA_REQUEST = re.compile(
    r"\bза\s+(?:прошл\w*|последн\w*|текущ\w*|этот|эту|месяц|неделю|год|квартал|"
    r"день|период)\b"
    r"|\bза\s+\d{4}\b"
    r"|\bза\s+(?:январ|феврал|март|апрел|ма[йя]|июн|июл|август|сентябр|"
    r"октябр|ноябр|декабр)\w*",
    flags=re.IGNORECASE,
)

# Additional structural families found by the 2026-12-08 promotion review. Each
# guard only vetoes a would-be ready decision, so every existing abstention keeps
# its original reason. Patterns are deliberately narrow: narrative wording that
# explicitly asks for the recipe ("расскажи, как включить") stays ready.
_OPPOSITE_OPERATION = re.compile(
    r"\b(?:отключ|выключ|запрет|запрещ|блокир|заблокир)\w*", re.I)
_TROUBLESHOOTING = re.compile(
    r"\bне\s+(?:работает|работают|получается|уда[её]тся|запускается|"
    r"открывается|созда[её]тся|сохраняется|отображается)\b"
    r"|\bошибк\w*|\bисправ\w*|\bсломал\w*|\bперестал\w*",
    re.I,
)
_OUTPUT_LOCATION = re.compile(
    r"\bкуда\s+(?:сохраня|попада|записыва|уходит|девается)\w*"
    r"|\bгде\s+(?:найти|лежит|находится|хранится)\s+"
    r"(?:файл|выгрузк|отч[её]т|результат)\w*"
    r"|\bпуть\s+к\s+файл\w*|\bвыходн\w*\s+файл\w*|\bфайл\w*\s+экспорт\w*",
    re.I,
)
_NARRATIVE = re.compile(
    r"\bрасскаж\w*\s*,?\s*(?:подробн\w*|про|об\b|о\s+том)"
    r"|\bопиш\w*\s*,?\s*(?:что|про|подробн\w*|как\s+это\s+работает)"
    r"|\bподробн\w*\s+(?:про|о\b)",
    re.I,
)
_DOCUMENTATION = re.compile(
    r"\bдокументац\w*|\bссылк\w*|\bсправк\w*|\bруководств\w*|\bмануал\w*", re.I)
_ENUMERATION = re.compile(r"\bexampleapp\b[\s\S]*\bexampleapp\b", re.I)
_COMPARISON = re.compile(
    r"\bразниц\w*|\bотлича\w*|\bсравн\w*|\bсравни\w*", re.I)
_FORMAT_SCHEDULE = re.compile(
    r"\bформат\w*|\bрасписани\w*|\bпериодичност\w*|\bинтервал\w*", re.I)
_SUPPORT_YES_NO = re.compile(r"\bподдержива\w*", re.I)
_RIGHTS = re.compile(
    r"\bправам\w*|\bправа\b|\bправ\b|\bправо\b|\bадминистратор\w*", re.I)

STRUCTURAL_GUARDS = (
    (_DECIMAL_VERSION, "version"),
    (_MULTI_VERSION, "version"),
    (_COMPARISON, "comparison"),
    (_ENUMERATION, "enumeration"),
    (_STATE_FACT, "state_fact"),
    (_OPPOSITE_OPERATION, "opposite_operation"),
    (_TROUBLESHOOTING, "troubleshooting"),
    (_OUTPUT_LOCATION, "output_location"),
    (_NARRATIVE, "narrative"),
    (_DOCUMENTATION, "documentation"),
    (_FORMAT_SCHEDULE, "format_schedule"),
    (_YES_NO, "yes_no"),
    (_SUPPORT_YES_NO, "yes_no"),
    (_EXPLANATION, "explanation"),
    (_DEFINITION, "definition"),
    (_CONSTRAINT_EXTRA, "constraint"),
    (_DATA_REQUEST, "data_request"),
    (_RIGHTS, "rights"),
)

# Positive admission evidence for the positive-evidence boundary. A would-be
# ready decision is accepted only when the text explicitly asks for the
# export-enable procedure in a recognized request frame. The rule is
# intentionally narrow and fail-closed: the frames below are the only positive
# evidence the boundary accepts, and anything else abstains.
_ENABLE_VERB = (
    r"\b(?:включить|включать|включаете|включают|включается|включаются|"
    r"включите|включи|активировать|активируйте|активируй|активируется|"
    r"активируются)\b"
)
_ENABLE_NOUN = r"\b(?:включени\w*|активаци\w*)\b"
_HOW_ENABLE = re.compile(
    r"\bкак\b[^.!?]{0,80}?" + _ENABLE_VERB + r"[^.!?]{0,60}?экспорт\w*",
    flags=re.IGNORECASE,
)
_NEED_ENABLE = re.compile(
    r"\b(?:нужен|нужна|нужно|нужны|нужн\w*|требу\w*|необходим\w*)\b"
    r"[^.!?]{0,80}?(?:" + _ENABLE_VERB + "|" + _ENABLE_NOUN + r")"
    r"[^.!?]{0,60}?экспорт\w*",
    flags=re.IGNORECASE,
)
_WHERE_ENABLE = re.compile(
    r"\bгде\b[^.!?]{0,60}?" + _ENABLE_VERB + r"[^.!?]{0,40}?экспорт\w*",
    flags=re.IGNORECASE,
)
_WHERE_LOCATE = re.compile(
    r"\bгде\b[^.!?]{0,60}?\b(?:находится|расположен\w*)\b[^.!?]{0,30}?"
    + _ENABLE_NOUN + r"\s+экспорт\w*",
    flags=re.IGNORECASE,
)
_IMPERATIVE_ENABLE = re.compile(
    r"(?:^|[.!?]\s*)(?:пожалуйста[,\s]+)?(?:включи(?:те)?|активируй(?:те))\b"
    r"[^.!?]{0,60}?экспорт\w*",
    flags=re.IGNORECASE,
)
POSITIVE_EVIDENCE = (_HOW_ENABLE, _NEED_ENABLE, _WHERE_ENABLE, _WHERE_LOCATE)

# Positive-frame vetoes for the ten false-ready semantic families observed in the
# 2026-12-08 promotion review. Each pattern fires only after the text already has
# positive admission evidence (or an imperative enable request), so texts that
# previously abstained keep their original reason. The frames are deliberately
# narrow: a plain how-to/need/location/imperative export-enable request contains
# none of them.
_POLICY_TIMING = re.compile(
    r"\bкогда\b|\bв\s+какое\s+время\b|\bво\s+сколько\b|\bв\s+какой\s+день\b",
    re.I,
)
_FREQUENCY = re.compile(
    r"\bкак\s+часто\b|\bс\s+какой\s+(?:частотой|периодичностью)\b"
    r"|\bчастота\b|\bпериодичность\b",
    re.I,
)
_PURPOSE = re.compile(
    r"\bс\s+какой\s+целью\b|\bв\s+каких\s+целях\b|\bс\s+какими\s+целями\b", re.I)
_CONDITIONS = re.compile(
    r"\bв\s+каких\s+случаях\b|\bпри\s+каких\s+условиях\b"
    r"|\bв\s+каком\s+случае\b|\bпри\s+каком\s+условии\b",
    re.I,
)
_OWNERSHIP = re.compile(
    r"\bкто\s+отвечает\b|\bкому\s+принадлежит\b|\bкто\s+владеет\b"
    r"|\bчей\b|\bчья\b|\bчьё\b|\bчьи\b",
    re.I,
)
_PREVIEW = re.compile(
    r"\bпредварительн\w*\s+просмотр\w*|\bпредпросмотр\w*"
    r"|\bкак\s+будет\s+выглядеть\b",
    re.I,
)
_CONFIRMATION = re.compile(
    r"\bподтверд\w*|\bименно\s+в\s+этом\s+порядке\b"
    r"|\bстрого\s+по\s+этой\s+инструкции\b"
    r"|\bв\s+указанной\s+последовательности\b"
    r"|\bв\s+таком\s+порядке\b",
    re.I,
)
_AUDIT = re.compile(
    r"\bжурнал\w*|\bаудит\w*"
    r"|\bистори\w*\s+(?:включени|изменени|действи|экспорт)\w*",
    re.I,
)
_ELIGIBILITY = re.compile(
    r"\bкому\s+(?:нужно|можно|доступно|разрешено|следует|положено)\b"
    r"|\bкто\s+может\b|\bкому\s+доступн\w*"
    r"|\bкаким\s+сотрудникам\b|\bкакие\s+роли\b",
    re.I,
)
_DEPENDENCY = re.compile(
    r"\bперед\s+(?:включени|активаци|экспорт)\w*"
    r"|\bдо\s+(?:включени|активаци|экспорт)\w*"
    r"|\bчто\s+(?:нужно|надо|требуется)\s+(?:установить|сделать|настроить|проверить)\b"
    r"|\bкакие\s+(?:компоненты|условия|шаги)\s+(?:нужно|надо|требуется)\b"
    r"|\bзависит\b"
    r"|\bсначала\b[^.!?]{0,80}?\b(?:затем|потом)\b",
    re.I,
)

# Additional positive-frame vetoes from the 2026-12-10 promotion review. These
# eight families embed an accepted positive frame while asking for a schedule,
# approval, trigger, delivery, data scope, notification, retention or template
# decision. They are appended after the ten earlier guards so every text that
# already abstained keeps its original reason, and they run only after positive
# evidence would admit the request.
_SCHEDULE_TIME = re.compile(
    r"\bкажд\w*\s+(?:утр\w*|день|дня|недел\w*|месяц\w*|смен\w*|выходн\w*|"
    r"понедельник\w*|вторник\w*|сред\w*|четверг\w*|пятниц\w*|суббот\w*|"
    r"воскресень\w*)"
    r"|\bпо\s+(?:понедельникам|вторникам|средам|четвергам|пятницам|субботам|"
    r"воскресеньям|будням|выходным)\b"
    r"|\b(?:ежедневно|еженедельно|ежемесячно|ежеквартально|ежечасно)\b"
    r"|\bраз\s+в\s+(?:час|день|неделю|месяц|год)\b"
    r"|\bпо\s+расписанию\b",
    re.I,
)
_APPROVAL = re.compile(r"\b(?:соглас\w*|утверд\w*|одобр\w*)", re.I)
_TRIGGER = re.compile(
    r"\bпри\s+(?:появлени|создани|закрыти|завершени|наступлени|получени|"
    r"отправк|регистраци)\w*"
    r"|\bпосле\s+(?:закрыти|появлени|создани|завершени|окончани|отправк|"
    r"получени|регистраци)\w*"
    r"|\bкак\s+только\b|\bпри\s+каждом\b",
    re.I,
)
_DELIVERY = re.compile(
    r"\bотправк\w*|\bдоставк\w*|\bна\s+почт\w*|\bв\s+хранилищ\w*"
    r"|\bв\s+облак\w*|\bполучател\w*",
    re.I,
)
_DATA_SCOPE = re.compile(
    r"\bс\s+(?:полями|набором\s+полей|выбранными\s+полями)\b"
    r"|\bнабор\w*\s+полей\b|\bвыбранн\w*\s+пол\w*|\bтолько\s+пол\w*"
    r"|\bполя\s+клиент\w*|\bвключить\s+в\s+экспорт\b|\bсостав\s+экспорт\w*",
    re.I,
)
_NOTIFICATION = re.compile(
    r"\bуведомлени\w*|\bоповещени\w*|\bнапомн\w*|\bписьм\w*\s+о\b", re.I)
_RETENTION = re.compile(
    r"\bхранени\w*|\bхранить\b|\bархив\w*|\bархивир\w*", re.I)
_TEMPLATE = re.compile(
    r"\bшаблон\w*|\bлоготип\w*|\bбренд\w*"
    r"|\bфирменн\w*\s+(?:стил|оформлени|логотип)\w*|\bпо\s+образцу\b",
    re.I,
)

# Additional positive-frame vetoes from the 2026-12-10 second promotion review.
# Onboarding, quota, localization, accessibility, telemetry, integration
# endpoint, offline mode and simulation probes embed an accepted positive frame
# plus literal catalog spans while asking for something other than the built-in
# export-enable recipe. They are appended after the earlier guards and run only
# after positive evidence would admit the request.
_ONBOARDING = re.compile(
    r"\b(?:обучени|адаптаци|наставничеств)\w*[^.!?]{0,40}"
    r"(?:сотрудник|работник|менеджер|пользовател|новичк|стажёр|стажер|стажировк)\w*"
    r"|\bновичк\w*|\bстажёр\w*|\bстажер\w*|\bстажировк\w*"
    r"|\bдля\s+новых\s+(?:сотрудник|работник|менеджер|пользовател)\w*",
    re.I,
)
_QUOTA = re.compile(
    r"\bлимит\w*|\bквот\w*|\bограничени\w*\s+(?:по|на)\b"
    r"|\bне\s+более\s+\d+|\bмаксимум\s+\d+"
    r"|\bчисл\w*\s+(?:записей|строк|документов)",
    re.I,
)
_LOCALIZATION = re.compile(
    r"\bперевод\w*|\bлокализаци\w*|\bязык\w*\s+интерфейс\w*"
    r"|\bинтерфейс\w*\s+на\s+\w+"
    r"|\bна\s+(?:английск|немецк|французск|испанск|китайск|итальянск|"
    r"японск|португальск|корейск|турецк)\w*"
    r"|\b(?:английск|немецк|французск|испанск|китайск|итальянск|"
    r"японск|португальск|корейск|турецк)\w*\s+язык\w*",
    re.I,
)
_ACCESSIBILITY = re.compile(
    r"\bозвуч\w*|\bслабовидящ\w*|\bслабослышащ\w*|\bдоступност\w*"
    r"|\bэкранн\w*\s+(?:диктор|чтец)\w*|\bсурдоперевод\w*|\bаудиоверси\w*",
    re.I,
)
_TELEMETRY = re.compile(
    r"\bтелеметри\w*|\bметрик\w*"
    r"|\bстатистик\w*\s+использовани\w*"
    r"|\bсбор\w*\s+(?:статистик|метрик|данных\s+об\s+использовани)\w*"
    r"|\bаналитик\w*\s+использовани\w*",
    re.I,
)
_INTEGRATION_ENDPOINT = re.compile(
    # A plain UI section named `раздел интеграций` stays a valid location
    # answer; only an external endpoint target is vetoed here.
    r"\bвебхук\w*|\bwebhook\w*|\bэндпоинт\w*|\bendpoint\w*|\bapi\b"
    r"|\bинтеграци\w*\s+(?:с|через|во)\s+(?:внешн|сторонн|сервис|систем)\w*"
    r"|\bсторонн\w*\s+систем\w*"
    r"|\bвнешн\w*\s+(?:систем|сервис|api)\w*"
    r"|\bконечн\w*\s+точк\w*|\burl\b|\bhttp\w*",
    re.I,
)
_OFFLINE_MODE = re.compile(
    r"\bавтономн\w*\s+режим\w*|\bофлайн\w*|\boffline\b"
    r"|\bбез\s+(?:доступа\s+к\s+)?(?:сети|интернет)\w*"
    r"|\bотсутстви\w*\s+(?:подключени|сети|интернет)\w*"
    r"|\bбез\s+подключени\w*\s+к\s+сети",
    re.I,
)
_SIMULATION = re.compile(
    r"\bдемонстрационн\w*\s+данн\w*|\bдемо\w*|\bсимуляци\w*"
    r"|\bпесочниц\w*|\bsandbox\b|\bмоков\w*|\bmock\w*"
    r"|\bтестов\w*\s+(?:стенд|данн|набор|сред)\w*",
    re.I,
)

# Additional positive-frame vetoes from the 2026-12-11 fourth promotion review.
# Printing, signature, encryption, filtering, deduplication, backup, timezone and
# currency probes embed an accepted positive frame plus literal catalog spans
# while asking for something other than the built-in export-enable recipe. They
# are appended after the earlier guards and run only after positive evidence
# would admit the request, so texts that already abstained keep their reason.
_PRINTING = re.compile(
    r"\bпечат\w*|\bраспечат\w*|\bраспечата\w*|\bна\s+печат\w*", re.I)
_SIGNATURE = re.compile(
    r"\bподпис(?:ь|ью|и|ей|ани\w*)\b|\bзаверени\w*\s+\w*\s*подпис\w*", re.I)
_ENCRYPTION = re.compile(
    r"\bшифр\w*|\bзашифров\w*|\bрасшифров\w*|\bпарол\w*", re.I)
_FILTERING = re.compile(r"\bфильтр\w*|\bотбор\w*", re.I)
_DEDUPLICATION = re.compile(
    r"\bдубл\w*|\bповторя\w*\s+(?:строк|запис)\w*"
    r"|\bобъединени\w*\s+повтор\w*",
    re.I,
)
_BACKUP = re.compile(
    r"\bрезервн\w*\s+копи\w*|\bбэкап\w*|\bbackup\b", re.I)
_TIMEZONE = re.compile(
    r"\bчасов\w*\s+пояс\w*|\bчасовой\s+пояс\b|\btimezone\b", re.I)
_CURRENCY = re.compile(
    r"\bвалют\w*|\bкурс\w*\s+(?:валют|пересч)\w*"
    r"|\bпересч[её]т\w*\s+валют\w*",
    re.I,
)

# Additional positive-frame vetoes from the 2026-12-11 fifth promotion review.
# Watermark, compression, sorting, grouping, pagination, barcode, numbering and
# rounding probes embed an accepted positive frame plus literal catalog spans
# while asking for something other than the built-in export-enable recipe. They
# are appended after the earlier guards and run only after positive evidence
# would admit the request, so texts that already abstained keep their reason.
_WATERMARK = re.compile(
    r"\bводян\w*\s+знак\w*|\bwatermark\w*", re.I)
_COMPRESSION = re.compile(
    r"\bсжат\w*|\bсжать\b|\bсжима\w*|\bкомпресс\w*", re.I)
_SORTING = re.compile(
    r"\bсортиров\w*|\bотсортиров\w*"
    r"|\bпо\s+(?:убывани|возрастани)\w*",
    re.I,
)
_GROUPING = re.compile(
    r"\bгруппиров\w*|\bсгруппиров\w*", re.I)
_PAGINATION = re.compile(
    r"\bразбивк\w*\s+на\s+страниц\w*|\bпостраничн\w*"
    r"|\bпо\s+страницам\b|\bстраниц\w*\s+по\s+\d+"
    r"|\bпагинаци\w*|\bpagination\b",
    re.I,
)
_BARCODE = re.compile(
    r"\bштрих[-\s]?код\w*|\bqr[-\s]?код\w*|\bбаркод\w*|\bbarcode\b", re.I)
_NUMBERING = re.compile(
    r"\bнумераци\w*|\bнумеров\w*|\bпронумеров\w*|\bнумерован\w*", re.I)
_ROUNDING = re.compile(r"\bокругл\w*|\bround\b", re.I)

POSITIVE_FRAME_GUARDS = (
    (_POLICY_TIMING, "policy_timing"),
    (_FREQUENCY, "frequency"),
    (_PURPOSE, "purpose"),
    (_CONDITIONS, "conditions"),
    (_OWNERSHIP, "ownership"),
    (_PREVIEW, "preview"),
    (_CONFIRMATION, "confirmation"),
    (_AUDIT, "audit"),
    (_ELIGIBILITY, "eligibility"),
    (_DEPENDENCY, "dependency"),
    (_SCHEDULE_TIME, "schedule_time"),
    (_APPROVAL, "approval"),
    (_TRIGGER, "trigger"),
    (_DELIVERY, "delivery"),
    (_DATA_SCOPE, "data_scope"),
    (_NOTIFICATION, "notification"),
    (_RETENTION, "retention"),
    (_TEMPLATE, "template"),
    (_ONBOARDING, "onboarding"),
    (_QUOTA, "quota"),
    (_LOCALIZATION, "localization"),
    (_ACCESSIBILITY, "accessibility"),
    (_TELEMETRY, "telemetry"),
    (_INTEGRATION_ENDPOINT, "integration_endpoint"),
    (_OFFLINE_MODE, "offline_mode"),
    (_SIMULATION, "simulation"),
    (_PRINTING, "printing"),
    (_SIGNATURE, "signature"),
    (_ENCRYPTION, "encryption"),
    (_FILTERING, "filtering"),
    (_DEDUPLICATION, "deduplication"),
    (_BACKUP, "backup"),
    (_TIMEZONE, "timezone"),
    (_CURRENCY, "currency"),
    (_WATERMARK, "watermark"),
    (_COMPRESSION, "compression"),
    (_SORTING, "sorting"),
    (_GROUPING, "grouping"),
    (_PAGINATION, "pagination"),
    (_BARCODE, "barcode"),
    (_NUMBERING, "numbering"),
    (_ROUNDING, "rounding"),
)

# The literal route's negation cue covers `не нужна/нужно/нужны` via `не нужн`
# but misses the short masculine `не нужен`. This check lives only in the
# positive boundary, so the three earlier routes stay byte-identical.
_NEGATED_NEED = re.compile(r"\bне\s+(?:нуж\w*|требу\w*)", re.I)

# Scoped request evidence for the positive boundary: approved need and action
# forms (`требуется`, `подскажите`) that the shared conservative request gate
# does not recognize. Only this route consults it; `has_request_signal` and the
# three earlier routes stay byte-identical.
_SCOPED_REQUEST_EVIDENCE = re.compile(r"\bтребу\w*|\bподскаж\w*", re.I)

# Explicit local precedence for reason-boundary decisions.
_RECURRENCE = re.compile(
    r"\bкажд\w*\s+(?:утр\w*|день|дня|недел\w*|месяц\w*|смен\w*|выходн\w*|"
    r"понедельник\w*|вторник\w*|сред\w*|четверг\w*|пятниц\w*|суббот\w*|"
    r"воскресень\w*)"
    r"|\bпо\s+(?:понедельникам|вторникам|средам|четвергам|пятницам|субботам|"
    r"воскресеньям|будням|выходным)\b"
    r"|\b(?:ежедневно|еженедельно|ежемесячно|ежеквартально|ежечасно)\b"
    r"|\bраз\s+в\s+(?:час|день|неделю|месяц|год)\b",
    re.I,
)
_SINGLE_TARGET_ALTERNATIVE = re.compile(
    r"\b(?:или|либо)\b[^.!?]{0,40}\b(?:друг(?:ой|ого)|вариант|способ)\w*",
    re.I,
)


def _reason_boundary_reason(text):
    if _ENUMERATION.search(text):
        return "enumeration"
    if _SINGLE_TARGET_ALTERNATIVE.search(text):
        return "ambiguity"
    if _RECURRENCE.search(text) and not _FORMAT_SCHEDULE.search(text):
        return "schedule_time"
    if _FORMAT_SCHEDULE.search(text):
        return "format_schedule"
    return None


def _positive_frame_reason(text):
    for pattern, reason in POSITIVE_FRAME_GUARDS:
        if pattern.search(text):
            return reason
    return None


def route_lexical_positive(text):
    """Admit only a positively evidenced export-enable request; else abstain.

    The boundary reuses the literal catalog route and the structural vetoes, but
    inverts the admission default: a would-be ready decision stands only when an
    explicit how-to, need, imperative, or location frame requests enabling
    export. Blocking cues run first so their abstention reasons are preserved.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    if CANCELLATION.search(text):
        return {**ABSTAIN, "blocked": "cancellation"}
    if _NEGATED_NEED.search(text):
        return {**ABSTAIN, "blocked": "cancellation"}
    decision = route_lexical(text)
    if decision.get("status") != "instruction_ready":
        return decision
    boundary_reason = _reason_boundary_reason(text)
    if boundary_reason:
        return {**ABSTAIN, "blocked": boundary_reason}
    for pattern, reason in STRUCTURAL_GUARDS:
        if pattern.search(text):
            return {**ABSTAIN, "blocked": reason}
    frame_reason = _positive_frame_reason(text)
    if _IMPERATIVE_ENABLE.search(text):
        if frame_reason:
            return {**ABSTAIN, "blocked": frame_reason}
        return decision
    if not has_request_signal(text) and not _SCOPED_REQUEST_EVIDENCE.search(text):
        return {**ABSTAIN, "blocked": "no_request"}
    if not any(pattern.search(text) for pattern in POSITIVE_EVIDENCE):
        return {**ABSTAIN, "blocked": "no_positive_evidence"}
    if frame_reason:
        return {**ABSTAIN, "blocked": frame_reason}
    return decision


def route_lexical_guarded(text):
    """Veto a would-be ready decision that a structural guard class covers."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    decision = route_lexical_gated(text)
    if decision.get("status") != "instruction_ready":
        return decision
    for pattern, reason in STRUCTURAL_GUARDS:
        if pattern.search(text):
            return {**ABSTAIN, "blocked": reason}
    return decision


def route_lexical_gated(text):
    """Apply the validated request-presence gate before the literal route."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    # Cancellation is an imperative request whose approved inflected forms may
    # not match the conservative request-signal vocabulary (`Отмените ...`).
    # Label it as cancellation before the request gate can return `no_request`.
    if CANCELLATION.search(text):
        return {**ABSTAIN, "blocked": "cancellation"}
    if not has_request_signal(text):
        return {**ABSTAIN, "blocked": "no_request"}
    return route_lexical(text)


def route_lexical(text):
    """Return a catalog decision from literal spans only, else fail closed."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    for pattern, reason in BLOCKERS:
        if pattern.search(text):
            return {**ABSTAIN, "blocked": reason}
    if not PRODUCT.search(text):
        return {**ABSTAIN, "blocked": "product"}
    version = VERSION.search(text)
    if version is None or version.group(1) not in CATALOG:
        return {**ABSTAIN, "blocked": "version"}
    if not OPERATION.search(text):
        return {**ABSTAIN, "blocked": "operation" + ("_synonym" if OTHER_OPERATION.search(text) else "")}
    value = version.group(1)
    return {
        "status": "instruction_ready",
        **CATALOG[value],
        "source": "built-in synthetic catalog; deterministic literal route",
    }
