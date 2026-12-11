# usage: python3 addq.py file.txt  — blocks: "## NN" then questions: "Q: ..." "A: correct" "B:..." x4 "E: ..."
import sys,json,re,os
cur=None; data={}
q=None
for ln in open(sys.argv[1],encoding='utf-8').read().split('\n'):
    ln=ln.strip()
    if not ln: continue
    m=re.match(r'^## (\d+)$',ln)
    if m: cur=int(m.group(1)); data.setdefault(cur,[]); continue
    k,_,v=ln.partition(': ')
    if k=='Q': q={'q':v,'o':[],'e':''}; data[cur].append(q)
    elif k in ('A','B'): q['o'].append(v)
    elif k=='E': q['e']=v
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','quiz')
for n,qs in data.items():
    for i,x in enumerate(qs): assert len(x['o'])==5 and len(set(x['o']))==5 and x['e'], (n,i,x['q'])
    json.dump(qs,open(f'{D}/q{n:02d}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(n,len(qs))
