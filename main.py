import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
E=os.getenv;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if f[-3:]=='.in':
  c=json.load(open(I+'/'+f));m=c['message'];w={x.lower()for x in W(m)if len(x)>2};r=[];l=None
  for h in c['history']:
   if h[:6]=='user: ':
    t=h[6:]
    if any(len(x)>2 and x.lower()in w for x in W(t)):
     for n in N(t):
      if n not in r:r+=[n]
   else:l=h[11:]
  p='Oh %s, %s!'%(c['name'],M[c['mood']])
  if r:p+=' I remember '+', '.join(r)+'.'
  while l and[w.lower()for w in W(p)]==[w.lower()for w in W(l)]:p+=' Indeed.'
  e=[];s=''
  for n in N(m):
   if len(s+n)>98:e+=[s];s=n
   else:s=s+' '+n if s else n
  if s:e+=[s]
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':e})+'\n')
