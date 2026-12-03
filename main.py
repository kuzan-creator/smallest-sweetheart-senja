import json,os,re
W=re.findall
P=r'\w+'
A=lambda w:w!='I'and w[0].isupper()
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
c=json.load(open(I+'/'+f,'rb'))
g=c['message']
m={w.lower()for w in W(P,g)if len(w)>2}
r=[]
for h in c['history']:
 if h[:6]=='user: ':
  u=W(P,h[6:])
  v={w.lower()for w in u if len(w)>2}
  if v&m:r+=[w for w in u if A(w)and w not in r]
s=','.join([M[c['mood']],c['name']]+r+['sounds lovely, always.'])
n=[w for w in W(P,g)if A(w)]
json.dump({'reply':s,'remember':n},open(O+'/'+f[:-3]+'.out','w'))