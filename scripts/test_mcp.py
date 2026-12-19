import subprocess, sys, json
from source import ROOT

config=json.loads((ROOT/'opencode.json').read_text(encoding='utf8'))
cmd=config['mcp']['penguin-audit']['command']
p=subprocess.Popen([sys.executable,*cmd[1:]],cwd=ROOT,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def send(method,params,i=None):
    msg=dict(jsonrpc='2.0',method=method,params=params)
    if i:
        msg['id']=i
    print(json.dumps(msg),file=p.stdin,flush=True)
    if i:
        return json.loads(p.stdout.readline())['result']

send('initialize',dict(protocolVersion='2025-06-18',capabilities={},clientInfo=dict(name='test',version='1')),1)
send('notifications/initialized',{})
tool=send('tools/list',{},2)['tools'][0]
print(send('tools/call',dict(name=tool['name'],arguments={}),3)['content'][0]['text'])
p.stdin.close()
p.wait(timeout=5)
