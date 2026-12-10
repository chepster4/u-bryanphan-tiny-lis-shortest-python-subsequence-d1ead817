import os,bisect as b
f=os.listdir('/input')[0]
n=map(int,open('/input/'+f).read().split())
f=open('/output/'+f[:~1]+'out','w')
for _ in[0]*next(n):
 t=[]
 for x in map(next,[n]*next(n)):t[(i:=b.bisect_left(t,x)):i+1]=x,
 print(len(t),file=f)
