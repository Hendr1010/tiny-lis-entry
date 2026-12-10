import os
from bisect import*
i=os.listdir('/input')[0]
n=map(int,open('/input/'+i).read().split())
f=open('/output/'+i[:-2]+'out','w')
for _ in[0]*next(n):
 a=[]
 for _ in[0]*next(n):
  x=next(n);j=bisect_left(a,x);a[j:j+1]=x,
 print(len(a),file=f)
