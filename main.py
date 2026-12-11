import os,bisect
n,=os.listdir('/input')
a=map(int,open('/input/'+n).read().split())
for _ in range(next(a)):
 m=next(a);d=[]
 for _ in range(m):x=next(a);j=bisect.bisect_left(d,x);d[j:j+1]=x,
 print(len(d),file=open('/output/'+n[:-2]+'out','a'))