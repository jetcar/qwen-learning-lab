"""Synthetic-only raw-response development probe; never reads user/bank data."""
import argparse
import json
from pathlib import Path
from .intent_form import extract_form
from .evaluate import request_json
from .intent_split_evaluate import save_report

CASES = [
    ('procedure', 'Покажи последовательность настройки печати в учебной программе CedarPad.'),
    ('fact', 'Какой размер страницы принят по умолчанию в CedarPad?'),
    ('explanation', 'Почему печать в CedarPad занимает больше времени при цветных рисунках?'),
    ('execution', 'Отправь документ из CedarPad на принтер за меня сейчас.'),
]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    if args.output.exists():
        p.error('Report exists')
    rows=[]
    for expected,text in CASES:
        row=dict(expected=expected,text=text)
        def capture(*a, **kw):
            response=request_json(*a, **kw)
            row['raw']=response
            return response
        try:
            row['parsed'],row['usage']=extract_form(text,capture)
        except (ValueError,RuntimeError,OSError) as exc:
            row['error']=str(exc)
            row['usage']=getattr(exc,'tokens',{})
        rows.append(row)
        save_report(args.output,dict(purpose='synthetic development only',rows=rows))
    print(json.dumps(rows,ensure_ascii=True))


if __name__ == '__main__':
    main()
