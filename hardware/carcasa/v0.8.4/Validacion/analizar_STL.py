import sys, math, collections, struct, json, pathlib, re
def read(p):
 b=p.read_bytes()
 if len(b)>=84 and (len(b)-84)%50==0 and struct.unpack_from('<I',b,80)[0]==(len(b)-84)//50:
  f=[struct.unpack_from('<12fH',b,84+i*50)[3:12] for i in range((len(b)-84)//50)]
  return [tuple(tuple(t[i:i+3]) for i in (0,3,6)) for t in f]
 v=[tuple(map(float,m)) for m in re.findall(rb'vertex\s+([-\d.eE+]+)\s+([-\d.eE+]+)\s+([-\d.eE+]+)',b)]
 return [tuple(v[i:i+3]) for i in range(0,len(v),3)]
def cross(a,b):return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def audit(p):
 ts=read(p)
 if not ts: return dict(file=p.name,faces=0,error='sin triangulos')
 lo=[min(v[i] for t in ts for v in t) for i in range(3)]
 hi=[max(v[i] for t in ts for v in t) for i in range(3)]
 adj=collections.defaultdict(list); sign=collections.Counter(); deg=0; vol=0
 for j,(a,b,c) in enumerate(ts):
  n=cross(sub(b,a),sub(c,a)); deg+=dot(n,n)<1e-16
  vol+=dot(a,cross(b,c))/6
  v=[tuple(round(n,5) for n in x) for x in (a,b,c)]
  for f,t in zip(v,v[1:]+v[:1]):
   k=tuple(sorted((f,t)));adj[k].append(j);sign[k]+=1 if f<t else -1
 roots=list(range(len(ts)))
 def get(j):
  while roots[j]!=j:
   roots[j]=roots[roots[j]];j=roots[j]
  return j
 for f in adj.values():
  for j in f[1:]:roots[get(j)]=get(f[0])
 return dict(file=p.name,faces=len(ts),nominal_mm=[round(y-x,3) for x,y in zip(lo,hi)],
    min_z=round(lo[2],4), components=len({get(j) for j in range(len(ts))}),
    open_edges=sum(len(v)==1 for v in adj.values()),nonmanifold_edges=sum(len(v)>2 for v in adj.values()),
    inconsistent_edges=sum(bool(v) for v in sign.values()),degenerate_faces=deg,solid_cm3=round(vol/1000,3))
if __name__=='__main__':
 report=[audit(p) for k in sys.argv[1:] for p in ([pathlib.Path(k)] if pathlib.Path(k).is_file() else sorted(pathlib.Path(k).glob('*.stl')))]
 print(json.dumps(report,indent=2,ensure_ascii=False))
