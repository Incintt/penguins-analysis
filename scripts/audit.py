"""Read-only stdio MCP server. Only fixed project files are accessible."""
import csv
import json
import sys
from math import sqrt
from source import ROOT, RAW


def read(path):
    with path.open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))


def check():
    source = read(RAW)
    folder = ROOT/'data/processed'
    summary = read(folder/'summary.csv')
    clean = read(folder/'clean.csv')
    def triples(rows):
        return [(r['species'],float(r['flipper_length_mm']),float(r['body_mass_g']))
                for r in rows if r['species'] and r['flipper_length_mm'] and r['body_mass_g']]
    points = triples(source)
    if len(source)!=344 or len(clean)!=342 or triples(clean)!=points:
        raise ValueError('Row balance')
    if [s['group'] for s in summary]!=['All','Adelie','Chinstrap','Gentoo']:
        raise ValueError('Group labels')
    for s in summary:
        pairs = [(x,y) for k,x,y in points if s['group'] in (k,'All')]
        n=len(pairs)
        x,y=zip(*pairs)
        def spread(v):
            return n*sum(t*t for t in v)-sum(v)**2
        r=(n*sum(a*b for a,b in pairs)-sum(x)*sum(y))/sqrt(spread(x)*spread(y))
        mass=(sorted(y)[n//2]+sorted(y)[(n-1)//2])/2
        if n!=int(s['n']) or mass!=float(s['mass']) or not abs(r-float(s['r']))<=0.00000051:
            raise ValueError(s['group'])
    return 'PASS: 344 raw, 342 complete, 2 excluded, 4 groups verified'


def handle(req):
    method=req['method']
    if method=='initialize':
        v=req['params']['protocolVersion']
        return dict(protocolVersion=v if v in ['2024-11-05','2025-03-26','2025-06-18','2025-11-25'] else '2025-06-18',
                    capabilities={'tools':{}},serverInfo={'name':'penguin-audit','version':'1.0.0'})
    if method=='ping':
        return {}
    if method=='tools/list':
        return {'tools':[dict(name='check_summary',description='Verify Penguin CSV statistics',
            inputSchema={'type':'object','properties':{},'additionalProperties':False})]}
    if method=='tools/call' and req['params']['name']=='check_summary':
        return {'content':[{'type':'text','text':check()}]}
    raise KeyError(method)


if __name__=='__main__':
    for line in sys.stdin:
        req=json.loads(line)
        if 'id' not in req:
            continue
        reply=dict(jsonrpc='2.0',id=req['id'])
        try:
            reply['result']=handle(req)
        except Exception as exc:
            reply['error']=dict(code=-32603,message=str(exc))
        print(json.dumps(reply),flush=True)
