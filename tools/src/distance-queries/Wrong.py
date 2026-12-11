import sys
d=list(map(int,sys.stdin.buffer.read().split()));n,q=d[0],d[1]
adj=[[] for _ in range(n+1)];idx=2
for _ in range(n-1):
 a,b=d[idx],d[idx+1];idx+=2;adj[a].append(b);adj[b].append(a)
dep=[-1]*(n+1);dep[1]=0;st=[1]
while st:
 u=st.pop()
 for v in adj[u]:
  if dep[v]<0: dep[v]=dep[u]+1;st.append(v)
o=[]
for _ in range(q):
 o.append(str(abs(dep[d[idx]]-dep[d[idx+1]])));idx+=2
sys.stdout.write('\n'.join(o)+'\n')
