from geo import *
import json
from lipa import trace
from parements import panels
from itertools import permutations
assert sum(all(order.index(i)>order.index(j) for i in order for j in solve(order)[2][i]) for order in permutations(range(16,20)))==5
dat=[]
cus={1:[(268,66),(342,68),(343,85),(548,94),(556,130),(793,149),(789,256),(830,259),(836,348),(835,485),(830,540),(677,547),(547,548),(432,548),(302,545),(228,239),(259,238)],2:[(0,30),(93,29),(95,49),(268,66),(259,238),(228,239),(0,251)],3:[(93,0),(341,0),(342,68),(268,66),(95,49),(93,29)],4:[(341,0),(549,0),(548,94),(343,85),(342,68)],5:[(549,0),(799,0),(793,149),(556,130),(548,94)],6:[(799,0),(1024,0),(1024,267),(830,259),(789,256),(793,149)],7:[(830,259),(1024,267),(1024,562),(831,568),(830,540),(835,485),(836,348)],8:[(0,251),(228,239),(302,545),(270,550),(80,570),(0,570)],9:[(270,550),(302,545),(432,548),(437,578),(462,642),(465,697),(427,721),(280,701),(230,660),(217,619)],10:[(432,548),(547,548),(560,590),(500,642),(462,642),(437,578)],11:[(547,548),(677,547),(665,591),(560,590)],12:[(80,570),(270,550),(217,619),(190,634),(129,609)]}
lipa=trace()
for ids,d in [(Y,fine),(X,fine),(list(range(16,20)),fine),(list(lipa),lipa),(list(cus),cus)]:
 w,z,b=solve(ids,d=d)
 dat.append(dict(p={i:d[i] for i in ids},b={i:sorted(b[i]) for i in ids},order=sum(w,[])))
 dat[-1]['count']=str(count(ids,b)); print(w,z,dat[-1]['count'])
options, rows = [], []
for profile,d in panels:
 ids=list(d)
 w,z,b=solve(ids,d=d)
 # Retirer un bloc ne peut libérer que de nouvelles trajectoires.
 remaining=set(z)
 graphs=[b]
 threshold=0
 while remaining and threshold<15:
  threshold+=1
  slope=math.tan(math.radians(threshold))
  graphs.extend([graph(d,slope),graph(d,-slope)])
  while free:={i for i in remaining if any(not g[i]&remaining for g in graphs)}:
   remaining-=free
 result='Non atteint' if remaining else f'{threshold}°' 
 dat.append(dict(profile=profile,p=d,b={i:sorted(b[i]) for i in ids},order=sum(w,[]),count=str(count(ids,b))))
 label=profile['label']
 n=len(ids)
 options.append(f'<option>{label} · {n} blocs</option>')
 rows.append(f'<tr><th scope="row">{label} · schéma</th><td>{n-len(z)} / {n}</td><td>{result}</td></tr>')
from history import history
from pathlib import Path
version, timeline, notes = history()
languages = Path('languages.js').read_text().replace('const translations={', 'const translations={' + json.dumps(notes,ensure_ascii=False).replace('<',r'\u003c')[1:-1] + ',')
template = Path('source.htm').read_text().replace('VERSIONHERE',version).replace('HISTORYHERE',timeline)
worker = Path('sw.js')
worker.write_text("const cacheName='dernier-bloc-" + version.lower() + "';\n" + worker.read_text().split('\n',1)[1])
open('index.html','w').write(template.replace('LANGUAGEHERE',languages).replace('PROFILEOPTIONS',''.join(options)).replace('PROFILEROWS',''.join(rows)).replace('PHOTOHERE','data:image/jpeg;base64,'+__import__('base64').b64encode(open('cusco.jpg','rb').read()).decode()).replace('DATAHERE',json.dumps(dat)))
open('exemple.json','w').write(json.dumps(dat[0]['p']))
