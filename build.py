"""Rebuild index.html from orders.json. Run: python3 build.py"""
import json, html
S=json.load(open('states.json')); orders=json.load(open('orders.json'))
counts={}
for o in orders: counts[o['state']]=counts.get(o['state'],0)+1
paths=''.join('<path d="%s"%s><title>%s</title></path>'%(v['d'],' class="on"' if k in counts else '',html.escape(v['n']+(': %d order%s'%(counts[k],'s' if counts[k]>1 else '') if k in counts else ''))) for k,v in S.items())
t=open('template.html').read()
out=t.replace('{{N}}',str(len(counts))).replace('{{O}}',str(len(orders))).replace('{{PATHS}}',paths)
open('index.html','w').write(out); print(len(counts),'states',len(orders),'orders')
