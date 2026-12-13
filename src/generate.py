from pathlib import Path
import random, csv, json, math
from datetime import datetime, timedelta
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
random.seed(42)
start=datetime(2026,1,1); end=datetime(2026,7,1)
categories=['Accesos y usuarios','Aplicaciones','Equipos','Red y conectividad','Correo','Impresión']
weights=[29,24,16,13,10,8]
rows=[]
for i in range(5000):
    opened=start+timedelta(minutes=random.randrange(int((end-start).total_seconds()/60)))
    cat=random.choices(categories,weights)[0]
    priority=random.choices(['P1','P2','P3','P4'],[2,12,56,30])[0]
    target={'P1':4,'P2':8,'P3':24,'P4':48}[priority]
    escalated=random.random()<{'Accesos y usuarios':.18,'Aplicaciones':.36,'Equipos':.25,'Red y conectividad':.40,'Correo':.17,'Impresión':.20}[cat]
    reopened=random.random()<(0.14 if escalated else 0.06)
    fcr=not escalated and not reopened and random.random()<.78
    hours=round(max(.05,random.lognormvariate(math.log(target*(.12 if fcr else .75)),.8)*(1.3 if reopened else 1)),2)
    closed=opened+timedelta(hours=hours)
    resolved=closed<end
    rows.append({'ticket_id':f'T{i+1:05d}','opened_at':opened.isoformat(timespec='minutes'),'resolved_at':closed.isoformat(timespec='minutes') if resolved else '', 'month':opened.strftime('%Y-%m'),'category':cat,'priority':priority,'channel':random.choices(['Teléfono','Portal','Correo'],[65,25,10])[0],'status':'Resuelto' if resolved else 'Abierto','escalated':int(escalated),'reopened':int(reopened) if resolved else '', 'fcr':int(fcr) if resolved else '', 'resolution_hours':hours if resolved else '', 'sla_target_hours':target,'sla_met':int(hours<=target) if resolved else ''})
rows.sort(key=lambda r:r['opened_at'])
with (ROOT/'data/tickets.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
r=[x for x in rows if x['status']=='Resuelto']
metrics={'total':len(rows),'resolved':len(r),'open':len(rows)-len(r),'fcr':sum(x['fcr'] for x in r)/len(r),'sla':sum(x['sla_met'] for x in r)/len(r),'reopened':sum(x['reopened'] for x in r)/len(r),'escalated':sum(x['escalated'] for x in rows)/len(rows),'mttr':sum(x['resolution_hours'] for x in r)/len(r)}
(ROOT/'data/metrics.json').write_text(json.dumps(metrics,indent=2),encoding='utf-8')
html=(ROOT/'src/dashboard_template.html').read_text(encoding='utf-8').replace('__DATA__',json.dumps(rows,ensure_ascii=False,separators=(',',':')))
(ROOT/'dashboard.html').write_text(html,encoding='utf-8')
print(json.dumps(metrics,indent=2))
