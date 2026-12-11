import sys
d=list(map(int,sys.stdin.buffer.read().split()));n=d[0]
adj=[[] for _ in range(n+1)]
for i in range(1,1+2*(n-1),2):
 a,b=d[i],d[i+1];adj[a].append(b);adj[b].append(a)
dep=[-1]*(n+1);dep[1]=0;st=[1]
while st:
 u=st.pop()
 for v in adj[u]:
  if dep[v]<0: dep[v]=dep[u]+1;st.append(v)
total=sum(dep[1:])
sys.stdout.write(' '.join(str(total) for _ in range(1,n+1))+'\n')
