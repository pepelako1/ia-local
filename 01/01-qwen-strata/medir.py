"""Mide tres respuestas locales. No guarda la clave ni el texto generado."""
import os, argparse, csv, getpass, http.client, json, statistics, time
from pathlib import Path
from datetime import datetime
PROMPT="Escribe solo los números del 1 al 30 separados por espacios, sin puntos ni comentarios."
def pedir(port,key,body=None):
    con=http.client.HTTPConnection('127.0.0.1',port,timeout=240)
    h={'Content-Type':'application/json'}
    if key:h['Authorization']='Bearer '+key
    try:
        con.request('GET' if body is None else 'POST','/v1/models' if body is None else '/v1/chat/completions',
            None if body is None else json.dumps(body).encode(),headers=h)
        res=con.getresponse()
        if res.status!=200:raise RuntimeError('HTTP '+str(res.status)+' · comprueba puerto y clave')
        if body is None:
            yield json.load(res)
            return
        for line in res:
            if not line.startswith(b'data:'): continue
            data=line[5:].strip()
            if data==b'[DONE]':break
            if data:yield json.loads(data)
    finally:con.close()
def medir(port,key,model):
    inicio=time.perf_counter()
    texto=''; primero=None; uso={}; fin=None
    for e in pedir(port,key,dict(model=model,messages=[dict(role='user',content=PROMPT)],temperature=0,reasoning_effort="none",chat_template_kwargs={"enable_thinking":False},max_tokens=256,stream=True,stream_options={'include_usage':True})):
        if e.get('error'):raise RuntimeError('Error del motor en la transmisión')
        if e.get('usage'):uso=e['usage']
        for c in e.get('choices',[]):
            texto+=c.get('delta',{}).get('content') or ''
            if primero is None and texto.strip():primero=time.perf_counter()-inicio
            if c.get('finish_reason'):fin=c['finish_reason']
    total=time.perf_counter()-inicio
    if primero is None:raise RuntimeError('Sin texto visible. Comprueba el límite de salida y el modo de razonamiento.')
    n=uso.get('completion_tokens')
    return dict(modelo=model,primera_visible_s=round(primero,4),total_s=round(total,4),salida_tokens=n,
        tokens_por_s_total=round(n/total,2) if n else None,correcta=texto.split()==list(map(str,range(1,31))),fin=fin or 'sin confirmar')
def main():
    a=argparse.ArgumentParser()
    a.add_argument('--puerto',type=int,default=18352)
    a.add_argument('--sin-clave',action='store_true',help='Solo para un servidor local ya configurado sin clave')
    a.add_argument('--clave-entorno',action='store_true',help='Leer LAB_KEY de esta misma sesión')
    args=a.parse_args()
    if args.clave_entorno and (args.sin_clave or not os.getenv('LAB_KEY')):a.error('Comprueba LAB_KEY y no combines los modos')
    key='' if args.sin_clave else os.environ['LAB_KEY'] if args.clave_entorno else getpass.getpass('Clave local de Strata (entrada oculta): ')
    data=list(pedir(args.puerto,key))[0]['data']
    if len(data)!=1 or 'qwen4' not in data[0]['id'].lower():raise RuntimeError('Se esperaba un único Qwen4. Revisa /v1/models.')
    model=data[0]['id']
    print(model,'Contexto declarado:',data[0].get('context_length','no informado'))
    rows=[]
    for i in range(3):
        row=medir(args.puerto,key,model)
        print(i+1,row,flush=True)
        rows.append(row)
    p=Path(datetime.now().strftime('medicion-%Y%m%d-%H%M%S.csv'))
    with p.open('x',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';')
        w.writeheader();w.writerows(rows)
    for k in ['primera_visible_s','total_s','tokens_por_s_total']:
        if all(r[k] is not None for r in rows):print('Mediana',k,statistics.median(r[k] for r in rows))
    print('Guardado',p)
if __name__=='__main__':main()


