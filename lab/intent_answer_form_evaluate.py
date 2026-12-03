"""Evaluate answer-form extraction and safe catalog gating."""
import hashlib, json
from pathlib import Path
from .intent_answer_form import extract, catalog_kind
from .intent_classification_evaluate import evaluate
from .intent_semantic import classify_kind
from .intent_split_evaluate import save_report

def main(output):
    from .intent_answer_form_cases import CASES
    output=Path(output)
    cases=[dict(case, group=case.get('group','answer_form')) for case in CASES]
    baseline=evaluate(cases,classify_kind)
    captured=[]
    def candidate(text):
        fields,usage=extract(text); captured.append(fields)
        return catalog_kind(fields),usage
    form=evaluate(cases,candidate)
    result={'case_sha256':hashlib.sha256(json.dumps(CASES,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),
            'arms':{'semantic':baseline,'answer_form':form},'extracted_fields':captured,
            'accepted':form['accepted'] and form['passed']>=baseline['passed']}
    save_report(output,result)
    print(json.dumps({'baseline':baseline['passed'],'answer_form':form['passed'],'false_help':form['confusion']['other']['instruction_request'],'tokens':form['tokens'],'accepted':result['accepted']},ensure_ascii=True))
    return 0 if result['accepted'] else 1

if __name__=='__main__':
    import sys
    raise SystemExit(main(sys.argv[1]))
