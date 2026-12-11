import sys
d=list(map(int,sys.stdin.buffer.read().split()));n,q=d[0],d[1]
par=[0]*(n+1)
for i in range(2,n+1): par[i]=d[i]
LOG=17
up=[[0]*(n+1) for _ in range(LOG)]
for v in range(1,n+1): up[0][v]=par[v]
for j in range(1,LOG):
 for v in range(1,n+1):
  m=up[j-1][v];up[j][v]=up[j-1][m] if m else 0
o=[];idx=1+n
for _ in range(q):
 node,k=d[idx],d[idx+1];idx+=2;j=0
 while k and node:
  if k&1 and j<LOG: node=up[j][node]
  k>>=1;j+=1
 o.append(str(node if node else -1))
sys.stdout.write('\n'.join(o)+'\n')
