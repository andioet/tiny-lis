from glob import*;from bisect import*
f,=glob('/input/*');a=map(int,open(f).read().split());o=''
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):
  x=next(a);i=bisect(t,x-1);t[i:i+1]=x,
 o+=f'{len(t)}\n'
open('/output/'+f[7:-2]+'out','w').write(o)