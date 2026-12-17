import json,sys
n=sys.argv[1]; d=json.load(open(f'data/ch{n}.json'))
for q in d['questions']:
    if q['type']!='mc': continue
    c=q['options'][q['answer']]; o=[x for i,x in enumerate(q['options']) if i!=q['answer']]
    if len(c)>=max(map(len,o)): print(q['id'],len(c),'|',c,'||',max(o,key=len))
