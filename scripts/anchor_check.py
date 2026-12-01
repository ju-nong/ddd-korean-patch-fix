import json,sys,base64
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from winpaths157 import Path
import UnityPy
from object_model155 import Model
from semantic154 import select_variant
root=Path(sys.argv[1]);DATA='Deep Dish Dungeon_Data/'
pack=json.load(open(os.path.join(HERE,'semantic-data','recipes154.json'),encoding='utf-8'))
for rel,variants in pack['assets'].items():
  raw=(root/rel).read_bytes();env=UnityPy.load(raw)
  score,v=select_variant(env,variants)
  if not v.get('anchors'):print(rel,'no anchors');continue
  model=Model(root/rel,root/DATA,env,lambda n:(root/DATA/n).read_bytes())
  fz=lambda x:tuple(fz(z) for z in x) if isinstance(x,list) else x
  pend=[];ok=0
  for oid,pair in v['anchors'].items():
    a,b=fz(pair[0]),fz(pair[1]);pid=int(oid)
    if pid in model.objects and model.identity(pid)[0]==a:ok+=1
    else:pend.append((pid,a,b))
  if pend:model.prepare({a[0] for _,a,_ in pend})
  bad=[]
  for pid,a,b in pend:
    hits=model.index.get(a,[])
    if len(hits)!=1:hits=model.loose.get(b,[])
    if len(hits)!=1:bad.append((pid,len(hits),b))
  print(rel,'variant',v['label'],'anchors',len(v['anchors']),'unresolved',len(bad))
  rows={r['id']:r for r in v['objects']}
  for pid,n,b in bad:
    r=rows.get(pid);print('  ',pid,'matches',n,b,'mode',r['mode'] if r else None)
