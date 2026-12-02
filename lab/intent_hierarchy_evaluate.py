"""One paired bounded evaluation of hierarchical versus source-form routing."""
import argparse
import hashlib
import json
from pathlib import Path
from .intent_hierarchy import route
from .intent_form_evaluate import evaluate
from .intent_split_evaluate import save_report
from .evaluate import MODEL, request_json


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,required=True)
    args=p.parse_args()
    if args.output.exists():
        p.error('Report exists')
    tags=request_json('/api/tags',timeout=10)
    if not any(m.get('name')==MODEL for m in tags.get('models',[])):
        raise RuntimeError('Local model missing')
    from .intent_hierarchy_cases import CASES
    files=('intent_hierarchy.py','intent_actor.py','intent_form.py','intent.py','intent_prompts.py')
    result={'model':MODEL,'case_sha256':hashlib.sha256(json.dumps(CASES,sort_keys=True).encode()).hexdigest(),
            'code_hashes':{f:hashlib.sha256(Path(__file__).with_name(f).read_bytes()).hexdigest() for f in files},'arms':{}}
    for name in ('source','hierarchy'):
        report=evaluate(CASES,True,'source',route_function=route if name=='hierarchy' else None)
        result['arms'][name]=report
        save_report(args.output,result)
        print(json.dumps({name:{k:v for k,v in report.items() if k!='attempts'}}),flush=True)
    result['accepted']=result['arms']['hierarchy']['accepted'] and result['arms']['hierarchy']['passed']>=result['arms']['source']['passed']
    save_report(args.output,result)
    return 0 if result['accepted'] else 1


if __name__=='__main__':
    raise SystemExit(main())
