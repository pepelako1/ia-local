import os,json,sys,urllib.request
from pathlib import Path
base=Path(__file__).resolve().parent
lab=base/'lab'
state=base/'ai-home'
lab.mkdir(exist_ok=True)
state.mkdir(exist_ok=True)
api='http://127.0.0.1:18352/v1'
req=urllib.request.Request(api+'/models',headers={'Authorization':'Bearer '+os.environ['LAB_KEY']})
with urllib.request.urlopen(req,timeout=10) as r:
 models=json.load(r)['data']
model=next(m['id'] for m in models if m['id'].startswith('qwen4') and m.get('status',{}).get('value','loaded')=='loaded')
print('API    ',api)
print('Modelo ',model)
config=dict(gateway=dict(mode='local',bind='loopback',port=19463),
 models=dict(providers=dict(strata=dict(baseUrl=api,api='openai-completions',apiKey='${LAB_KEY}',models=[dict(id=model,name='Qwen4',contextWindow=32768,maxTokens=4096)]))),
 agents=dict(defaults=dict(model=dict(primary='strata/'+model),workspace=str(lab),skipBootstrap=True,thinkingDefault='off')),
 tools=dict(allow=['read'],fs=dict(workspaceOnly=True)))
(state/'openclaw.json').write_text(json.dumps(config,indent=2),encoding='utf8')
if not (lab/'stock.csv').exists():
 (lab/'stock.csv').write_text('referencia;tienda;almacen;minimo\n0012;1;3;5\n')
