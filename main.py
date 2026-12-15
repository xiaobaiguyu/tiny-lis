import os,bisect as b
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())][1:];o=''
while a:
 d=[]
 for x in a[1:a[0]+1]:j=b.bisect_left(d,x);d[j:j+1]=x,
 o+=f'{len(d)}\n';a=a[a[0]+1:]
open('/output/'+f[:-2]+'out','w').write(o)
