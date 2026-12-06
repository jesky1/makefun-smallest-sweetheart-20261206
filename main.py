import json,glob,re,os
f=glob.glob('/input/*.in')[0]
d=json.load(open(f,encoding='utf-8'))
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s) if w[0].isupper() and w!='I']
M={'happy':'Yay','sad':'Sorry','tired':'Rest','anxious':'Breathe',
'angry':'Vent','excited':'Woohoo','lonely':'Together','bored':'Game'}
msg={w.lower() for w in W(d['message']) if len(w)>2}
names=[]
for h in d['history']:
 if h.startswith('user: ') and msg&{w.lower() for w in W(h[6:]) if len(w)>2}:
  names+=N(h[6:])
names=list(dict.fromkeys(names))
r=f"{M[d['mood']]}, {d['name']}!"
r+=f" {' '.join(names)}." if names else " Tell me more."
last=[h[11:] for h in d['history'] if h.startswith('companion: ')]
if last and [w.lower() for w in W(r)]==[w.lower() for w in W(last[-1])]:
 r+=" Truly."
rem=list(dict.fromkeys(N(d['message'])))
rem=rem if len(rem)<11 else [' '.join(rem)]
os.makedirs('/output',exist_ok=True)
out='/output/'+os.path.basename(f)[:-3]+'.out'
open(out,'w',encoding='utf-8').write(
 json.dumps({'reply':r,'remember':rem},ensure_ascii=False)+'\n')
