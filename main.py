import bisect,os
f=os.listdir('/input')[0]
n=map(int,open('/input/'+f).read().split())
f=open('/output/'+f[:-2]+'out','w')
for i in range(next(n)):
 t=[]
 for i in range(next(n)):i=next(n);t[(i:=bisect.bisect_left(t,i)):i+1]=i,
 print(len(t),file=f)
