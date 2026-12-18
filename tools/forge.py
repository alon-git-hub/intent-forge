"""Offline routing suggestions. Never launches agents or external actions."""
import json,re,sys
from pathlib import Path
CARDS=json.loads(Path(__file__).with_name('cards.json').read_text(encoding='utf8'))

def route(brief:str,select:str='auto')->dict:
    if not brief.strip() or len(brief)>20000: raise ValueError('Expected 1 to 20000 characters')
    if select=='auto':
        text=re.sub(r'```.*?```|`[^`]*`|"[^"]*"|“[^”]*”',' ',brief.lower(),flags=re.S)
        keys=[]
        for k,v in CARDS.items():
            for term in v['keywords']:
                pattern=(r'(?<![a-z0-9])'+re.escape(term)+r'(?![a-z0-9])' if term.isascii() else re.escape(term))
                if any(not re.search(r'(?:without|not|no|בלי|ללא|לא)\s*$',text[:m.start()]) for m in re.finditer(pattern,text)):
                    keys.append(k);break
    else:
        keys=list(dict.fromkeys(select.split('+')))
        if not all(k in CARDS for k in keys):raise ValueError('Unknown specialist')
    return {'advisory_only':True,'review_negation_and_scope':True,'specialists':keys,'batches':[keys[i:i+4] for i in range(0,len(keys),4)]}

def card(key:str)->dict:
    if key not in CARDS:raise ValueError('Unknown specialist')
    return CARDS[key]

if __name__=='__main__':print(json.dumps(route(*sys.argv[1:]),ensure_ascii=False,indent=2))
