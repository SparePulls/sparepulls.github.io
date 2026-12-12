"""Rebuild index.html from orders.json. Run: python3 build.py"""
import json, html
S=json.load(open('states.json')); orders=json.load(open('orders.json'))
counts={}
for o in orders: counts[o['state']]=counts.get(o['state'],0)+1
paths=''.join('<path d="%s"%s data-n="%s" data-c="%d" tabindex="0" role="button" aria-label="%s"></path>'%(v['d'],' class="on"' if k in counts else '',html.escape(v['n']),counts.get(k,0),html.escape('%s, %d orders'%(v['n'],counts.get(k,0)))) for k,v in S.items())
mx=max(counts.values()) if counts else 0
lead=sorted([k for k,v in counts.items() if v==mx],key=lambda k:S[k]['n'])
names=[S[k]['n'] for k in lead]
who=names[0] if len(names)==1 else ', '.join(names[:-1])+' and '+names[-1]
top=('<i class="fa-solid fa-trophy" aria-hidden="true"></i> Top state: ' if len(names)==1 else '<i class="fa-solid fa-trophy" aria-hidden="true"></i> Top states: ')+html.escape(who)+' with %d order%s'%(mx,'s' if mx!=1 else '')+(' each' if len(names)>1 else '') if counts else ''
paths=paths
for k in lead: paths=paths.replace('<path d="%s" class="on"'%S[k]['d'],'<path d="%s" class="on lead"'%S[k]['d'],1)
t=open('template.html').read()
out=t.replace('{{N}}',str(len(counts))).replace('{{O}}',str(len(orders))).replace('{{PATHS}}',paths).replace('{{TOP}}',top)
open('index.html','w').write(out); print(len(counts),'states',len(orders),'orders')
