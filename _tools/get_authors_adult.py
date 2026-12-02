import json,sys,time,urllib.request
sys.path.insert(0,'_tools'); import make_authors as A
Q="query($ids:[CompositeDomainWithIdInput!]!){legacyModsByDomain(ids:$ids){nodes{modId name adultContent game{domainName}}}}"
ids=set(); F='C:/Dev/fl-rc-0126/addons/'
for k,_,_ in A.GAMES:
    ab=json.load(open(F+k+'-about.json',encoding='utf-8'))['mods']
    for m in json.load(open(F+k+'-main.json',encoding='utf-8'))['mods']:
        n=m.get('nexus') or {}; i=ab.get(m['modFolder'],{}).get('nexusModId') or n.get('modId')
        if i and n.get('game'): ids.add((n['game'],int(i)))
ids=sorted(ids); got={}
for i in range(0,len(ids),20):
    b=json.dumps({'query':Q,'variables':{'ids':[{'gameDomain':g,'modId':m} for g,m in ids[i:i+20]]}}).encode()
    r=urllib.request.Request('https://api.nexusmods.com/v2/graphql',b,{'Content-Type':'application/json','User-Agent':'FunkyLauncher-tools'})
    d=json.load(urllib.request.urlopen(r,timeout=60))
    if d.get('errors'): sys.exit(d['errors'])
    for n in d['data']['legacyModsByDomain']['nodes']: got[n['game']['domainName'],n['modId']]=(n['adultContent'],n['name'])
    time.sleep(.5)
adult=sorted(k for k,v in got.items() if v[0]); miss=[k for k in ids if k not in got]
print('модов',len(ids),'получено',len(got),'18+',len(adult),'не нашлось',miss)
for k in adult: print('  ',k,got[k][1])
print('контроль 14896/7822/7833:',[got.get(('cyberpunk2077',x)) for x in (14896,7822,7833)])
json.dump({'checked':'2026-12-02','adult':[f'{g}/{m}' for g,m in adult],'unknown':[f'{g}/{m}' for g,m in miss]},open('_tools/authors_adult.json','w',encoding='utf-8',newline='\n'),indent=1)
