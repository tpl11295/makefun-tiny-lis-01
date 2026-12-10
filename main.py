import os,bisect
i=os.listdir('/input')[0]
a=map(int,open('/input/'+i).read().split())
for _ in[1]*next(a):
 d=[]
 for _ in[0]*next(a):j=bisect.bisect_left(d,x:=next(a));d[j:j+1]=x,
 print(len(d),file=open('/output/'+i[:-3]+'.out','a'))