import glob,json,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda s:re.findall(r'\w+',s)
N=lambda w:w!='I' and w[0].isupper()
f=glob.glob('/input/*.in')[0]
c=json.load(open(f,encoding='utf-8'))
n,m,h,s=c['name'],c['mood'],c['history'],c['message']
mw={w.lower() for w in W(s) if len(w)>2}
b=[x[6:] for x in h if x.startswith('user: ') and any(len(w)>2 and w.lower() in mw for w in W(x[6:]))]
r=list(dict.fromkeys(w for x in b for w in W(x) if N(w)))
p=f"Oh {n}, {M[m]}!"
if r:p+=f" I remember {' and '.join(r)}."
q=[x[11:] for x in h if x.startswith('companion: ')]
if q and [w.lower() for w in W(p)]==[w.lower() for w in W(q[-1])]:p+=' again.'
t=list(dict.fromkeys(w for w in W(s) if N(w)))
e=[]
for w in t:
 if e and len(e[-1])+len(w)<94:e[-1]+=' '+w
 else:e.append('noted '+w)
open('/output/'+f[7:-3]+'.out','w').write(json.dumps({'reply':p,'remember':e})+'\n')
