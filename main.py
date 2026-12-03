import json,os,re
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay sorry rest breathe vent woohoo company game'.split()))
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
d=os.environ.get
i=d('I','/input');o=d('O','/output')
a=sorted(x for x in os.listdir(i)if x.endswith('.in'))[0]
c=json.load(open(i+'/'+a,encoding='utf-8'))
m={w.lower()for w in W(c['message'])if len(w)>2}
u=[h[6:]for h in c['history']if h[:6]=='user: ']
r=[]
for l in u:
 if any(len(w)>2 and w.lower()in m for w in W(l)):
  for n in N(l):
   if n not in r:r.append(n)
p=f"{c['name']}, {M[c['mood']]}!"
if r:p+=f" I remember {' and '.join(r)}."
if len(p)>400:p=f"{c['name']} {M[c['mood']]} {' '.join(r)}"
q=[h[11:]for h in c['history']if h[:11]=='companion: ']
if q and[w.lower()for w in W(p)]==[w.lower()for w in W(q[-1])]:p+=' Again!'
s=set();b=[]
for n in N(c['message']):
 if n not in s:s.add(n);b.append(n)
os.makedirs(o,exist_ok=True)
open(o+'/'+a[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':p,'remember':b},ensure_ascii=False)+'\n')
