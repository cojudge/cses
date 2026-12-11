import sys
d=list(map(int,sys.stdin.buffer.read().split()));n=d[0]
adj=[[] for _ in range(n+1)]
for i in range(1,1+2*(n-1),2):
 a,b=d[i],d[i+1];adj[a].append(b);adj[b].append(a)
dist=[-1]*(n+1);dist[1]=0;st=[1]
while st:
 u=st.pop()
 for v in adj[u]:
  if dist[v]<0: dist[v]=dist[u]+1;st.append(v)
sys.stdout.write(str(max(dist[1:]))+'\n')
