import sys
d=list(map(int,sys.stdin.buffer.read().split()));n,q=d[0],d[1];x=d[2:2+n]
o=[];i=2+n
for _ in range(q):
 t=d[i]
 if t==1: i+=4
 else: o.append(str(x[d[i+1]-1]));i+=2
sys.stdout.write('\n'.join(o)+'\n')
