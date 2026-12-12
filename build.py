"""Rebuild index.html from orders.json. Run: python3 build.py"""
import json, html
S=json.load(open('states.json')); orders=json.load(open('orders.json'))
counts={}
for o in orders: counts[o['state']]=counts.get(o['state'],0)+1
paths=''.join('<path d="%s"%s data-n="%s" data-c="%d" tabindex="0" role="button" aria-label="%s"></path>'%(v['d'],' class="on"' if k in counts else '',html.escape(v['n']),counts.get(k,0),html.escape('%s, %d orders'%(v['n'],counts.get(k,0)))) for k,v in S.items())
t=open('template.html').read()
out=t.replace('{{N}}',str(len(counts))).replace('{{O}}',str(len(orders))).replace('{{PATHS}}',paths)
open('index.html','w').write(out); print(len(counts),'states',len(orders),'orders')
