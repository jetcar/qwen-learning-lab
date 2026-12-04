"""Evaluate typed uncertainty routing on a fresh independent heldout set."""
import hashlib, json
from pathlib import Path
from .intent import parse_intent
from .intent_answer_form import extract
from .intent_typed_experimental import route_typed_experimental
from .intent_split import TOKEN_KEYS
from .intent_split_evaluate import save_report
from .evaluate import request_json

def main(output):
    from .intent_typed_heldout_cases import CASES
    rows=[]; totals=dict.fromkeys(TOKEN_KEYS, 0)
    for case in CASES:
        calls=0
        def transport(*args, **kwargs):
            nonlocal calls
            calls += 1
            return request_json(*args, **kwargs)
        try:
            fields,u1=extract(case['text'], transport)
            intent,u2=parse_intent(case['text'], transport, ground_source=True)
            usage={k:(u1.get(k) or 0)+(u2.get(k) or 0) for k in TOKEN_KEYS}
            decision=route_typed_experimental(case['text'], intent, fields); error=None
        except Exception as exc:
            usage={}; decision={'status':None}; error=type(exc).__name__+': '+str(exc)
        rows.append({'id':case['id'],'expected':case['expected_status'],'actual':decision['status'],
                     'passed':decision['status']==case['expected_status'],'error':error,
                     'calls':calls,'tokens':usage})
        for key in TOKEN_KEYS:
            totals[key] += usage.get(key, 0) if isinstance(usage.get(key), int) else 0
    result={'case_sha256':hashlib.sha256(json.dumps(CASES,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),
            'rows':rows,'total':len(rows),'passed':sum(r['passed'] for r in rows),
            'tokens':totals,'calls':sum(r['calls'] for r in rows),
            'accepted':sum(r['passed'] for r in rows)/len(rows)>=.9 and
                       all(r['actual']!='instruction_ready' for r in rows if r['expected']!='instruction_ready')}
    save_report(Path(output), result)
    print(json.dumps({k:result[k] for k in ('total','passed','tokens','calls','accepted')}))
    return 0 if result['accepted'] else 1

if __name__=='__main__':
    import sys
    raise SystemExit(main(sys.argv[1]))
