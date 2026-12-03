import json,re,sys,os
W=re.compile(r'[^\W_]+')
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def w(s):
 return W.findall(s)
def n(s):
 return[x for x in w(s)if x!='I'and x[0].isupper()]
def go(i,o):
 d=json.load(open(i,encoding='utf-8'))
 m={x.lower()for x in w(d['message'])if len(x)>2}
 r=[]
 for h in d['history']:
  if h.startswith('user: '):
   t=h[6:]
   if any(len(x)>2 and x.lower()in m for x in w(t)):r+=n(t)
 k=list(dict.fromkeys(x for x in r if x not in w(d['name'])))
 s=' '.join(k)
 p=d['name']+', '+M[d['mood']]+' or not, i am right here with you'+(' '+s if s else '')+', tell me more whenever you like'
 l=[h[11:]for h in d['history']if h.startswith('companion: ')]
 if l and[x.lower()for x in w(p)]==[x.lower()for x in w(l[-1])]and len(p)<395:p+=' again'
 e=[]
 for x in dict.fromkeys(n(d['message'])):
  if e and len(e[-1])+1+len(x)<=100:e[-1]+=' '+x
  else:e.append(x)
 f=open(o,'w',encoding='utf-8')
 json.dump({'reply':p,'remember':e},f,ensure_ascii=False)
 f.write('\n')
a=sys.argv[1:]
i=a[0]if a else '/input'
o=a[1]if len(a)>1 else '/output'
if os.path.isdir(i):
 os.makedirs(o,exist_ok=True)
 for f in sorted(os.listdir(i)):
  if f.endswith('.in'):go(os.path.join(i,f),os.path.join(o,f[:-3]+'.out'))
else:
 if not os.path.isfile(i):i='/input/'+i+'.in'
 if not o.endswith('.out'):o=os.path.join(o,os.path.basename(i)[:-3]+'.out')
 go(i,o)
