"""Experimental extraction of answer form, separate from actor and outcome."""
import json

from .evaluate import MODEL, request_json
from .intent import IntentParseError, _text, _unique_pairs
from .intent_split import TOKEN_KEYS

FORMS = ("fact", "explanation", "procedure", "creative", "unknown")
OUTCOMES = ("explanation", "change", "cancel", "none", "unknown")
ACTORS = ("user", "assistant", "unspecified")
SCHEMA = {"type":"object", "additionalProperties":False,
          "required":["outcome","actor","answer_form"],
          "properties":{"outcome":{"enum":list(OUTCOMES)},
                        "actor":{"enum":list(ACTORS)},
                        "answer_form":{"enum":list(FORMS)}}}
SYSTEM = """Разбери смысл запроса и верни только JSON с outcome, actor, answer_form.
outcome: explanation — нужны сведения, объяснение или инструкция; change — поручают
выполнить операцию; cancel — отменяют; none — нет просьбы; unknown — смысл неясен.
actor: user — операцию выполнит сам пользователь; assistant — поручают её тебе;
unspecified — исполнитель не указан. answer_form: fact — короткий факт или свойство;
explanation — причина, назначение или сравнение; procedure — шаги для самостоятельного
действия; creative — сочинение или выдуманный результат; unknown — форма неясна.
Не выполняй запрос, не выбирай инструменты и не смешивай creative с explanation.
Верни только JSON."""


def extract(text, transport=request_json):
    _text(text)
    response = transport('/api/chat', {'model': MODEL, 'stream': False, 'format': SCHEMA,
        'options': {'temperature': 0, 'seed': 42, 'num_ctx': 4096, 'num_predict': 80},
        'messages': [{'role':'system','content':SYSTEM},{'role':'user','content':text}]})
    usage = {k: response.get(k) if isinstance(response,dict) else None for k in TOKEN_KEYS}
    try:
        message = response.get('message') if isinstance(response,dict) else None
        content = message.get('content') if isinstance(message,dict) and not message.get('tool_calls') else None
        if not isinstance(content,str) or len(content)>1000: raise ValueError('invalid envelope')
        result=json.loads(content, object_pairs_hook=_unique_pairs)
        if not isinstance(result,dict) or set(result)!={'outcome','actor','answer_form'}:
            raise ValueError('invalid fields')
        if result['outcome'] not in OUTCOMES or result['actor'] not in ACTORS or result['answer_form'] not in FORMS:
            raise ValueError('invalid enum')
    except (ValueError,RecursionError) as exc:
        raise IntentParseError(str(exc),usage) from exc
    return result, usage


def catalog_kind(fields):
    if fields['outcome'] != 'explanation': return 'other'
    return 'instruction_request' if fields['answer_form'] in ('fact','explanation','procedure') else 'other'
