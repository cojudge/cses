import sys
d=list(map(int,sys.stdin.buffer.read().split()));n,q=d[0],d[1]
p=[0]
for v in d[2:2+n]: p.append(p[-1]+v)
o=[];i=2+n
for _ in range(q):
 t=d[i]
 if t==1: i+=3
 else:
  a,b=d[i+1],d[i+2];i+=3;o.append(str(p[b]-p[a-1]))
sys.stdout.write('\n'.join(o)+'\n')
