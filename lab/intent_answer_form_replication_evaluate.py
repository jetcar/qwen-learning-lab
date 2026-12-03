"""Evaluate the frozen answer-form replication set."""
import hashlib,json
from pathlib import Path
from .intent_answer_form import extract,catalog_kind
from .intent_classification_evaluate import evaluate
from .intent_semantic import classify_kind
from .intent_split_evaluate import save_report

def main(output):
    from .intent_answer_form_cases_replication import CASES
    cases=[dict(c,group='answer_form_replication') for c in CASES]
    base=evaluate(cases,classify_kind)
    def candidate(text):
        fields,usage=extract(text)
        return catalog_kind(fields),usage
    cand=evaluate(cases,candidate)
    result={'case_sha256':hashlib.sha256(json.dumps(CASES,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'arms':{'semantic':base,'answer_form':cand},'accepted':cand['accepted'] and cand['passed']>=base['passed']}
    save_report(Path(output),result)
    print(json.dumps({'baseline':base['passed'],'answer_form':cand['passed'],'false_help':cand['confusion']['other']['instruction_request'],'tokens':cand['tokens'],'accepted':result['accepted']}))
    return 0 if result['accepted'] else 1

if __name__=='__main__':
 import sys; raise SystemExit(main(sys.argv[1]))
