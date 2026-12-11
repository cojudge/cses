import sys
d=list(map(int,sys.stdin.buffer.read().split()));n=d[0]
adj=[[] for _ in range(n+1)]
for i in range(1,1+2*(n-1),2):
 a,b=d[i],d[i+1];adj[a].append(b);adj[b].append(a)
par=[0]*(n+1);par[1]=-1;order=[];st=[1]
while st:
 u=st.pop();order.append(u)
 for v in adj[u]:
  if v!=par[u]: par[v]=u;st.append(v)
h=[0]*(n+1)
for u in reversed(order):
 for v in adj[u]:
  if v!=par[u]: h[u]=max(h[u],h[v]+1)
sys.stdout.write(' '.join(str(h[i]) for i in range(1,n+1))+'\n')
