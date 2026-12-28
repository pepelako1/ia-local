from pathlib import Path
import json,subprocess,os,uuid
p=Path(__file__).resolve().parent
assert Path(os.environ["OPENCLAW_STATE_DIR"]).resolve()==p/'ai-home/state'
q=(p/'reto.txt').read_text('utf-8').strip()
r=subprocess.run(['node',str(p/'node_modules/openclaw/openclaw.mjs'),'agent','--local','--agent','main','--session-id','lab-'+uuid.uuid4().hex,'--message',q,'--json'],cwd=p,capture_output=True,timeout=240)
if r.returncode:
 print('OpenClaw error',r.returncode,r.stderr.decode('utf8','replace')[-350:])
 raise SystemExit(1)
d=json.loads(r.stdout)
x=d.get('result',d)
print('Respuesta  ',x['payloads'][0]['text'])
print('Modelo     ',x['meta']['agentMeta']['model'])
assert x['meta']['agentMeta']['model']==json.loads((p/'ai-home/openclaw.json').read_text('utf8'))['models']['providers']['strata']['models'][0]['id']
assert x['payloads'][0]['text'].strip()=='LAB-0012-1'
print('PRUEBA SUPERADA')
