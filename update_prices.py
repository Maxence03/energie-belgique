import os, json, datetime as dt, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path
TOKEN=os.environ.get('ENTSOE_TOKEN')
if not TOKEN: raise SystemExit('Secret ENTSOE_TOKEN manquant')
now=dt.datetime.now(dt.timezone.utc)
start=(now-dt.timedelta(days=1)).strftime('%Y%m%d0000')
end=(now+dt.timedelta(days=3)).strftime('%Y%m%d0000')
params={'securityToken':TOKEN,'documentType':'A44','in_Domain':'10YBE----------2','out_Domain':'10YBE----------2','periodStart':start,'periodEnd':end}
url='https://web-api.tp.entsoe.eu/api?'+urllib.parse.urlencode(params)
req=urllib.request.Request(url,headers={'User-Agent':'personal-energy-dashboard/1.0'})
with urllib.request.urlopen(req,timeout=45) as response: raw=response.read()
root=ET.fromstring(raw)
def tag(e):return e.tag.split('}')[-1]
def child(e,name):return next((x for x in e if tag(x)==name),None)
def text(e,name):
 x=child(e,name);return x.text if x is not None else None
if tag(root)=='Acknowledgement_MarketDocument':raise RuntimeError('ENTSO-E a refusé la requête (vérifier token et zone)')
items={}
for series in root.iter():
 if tag(series)!='TimeSeries':continue
 for period in series:
  if tag(period)!='Period':continue
  interval=child(period,'timeInterval');res=text(period,'resolution')
  if interval is None or res is None:continue
  begin=text(interval,'start');
  if not begin:continue
  base=dt.datetime.fromisoformat(begin.replace('Z','+00:00'))
  if not res.startswith('PT') or not res.endswith('M'):continue
  minutes=int(res[2:-1])
  for point in period:
   if tag(point)!='Point':continue
   try:
    pos=int(text(point,'position'));price=float(text(point,'price.amount'))
    stamp=(base+dt.timedelta(minutes=(pos-1)*minutes)).isoformat()
    items[stamp]=price
   except (ValueError,TypeError):continue
if not items:raise RuntimeError('Aucun point de prix dans la réponse ENTSO-E')
data={'updated':now.isoformat(),'source':'ENTSO-E Day-Ahead Belgium','points':[{'start':k,'price':v} for k,v in sorted(items.items())]}
Path('prices.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
print('Prix récupérés :',len(items))
