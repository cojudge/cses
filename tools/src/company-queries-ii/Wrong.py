import sys
d=list(map(int,sys.stdin.buffer.read().split()));n,q=d[0],d[1]
ch=[[] for _ in range(n+1)]
for i in range(2,n+1): ch[d[i]].append(i)
dep=[0]*(n+1);st=[1]
while st:
 u=st.pop()
 for v in ch[u]: dep[v]=dep[u]+1;st.append(v)
o=[];idx=1+n
for _ in range(q):
 a,b=d[idx],d[idx+1];idx+=2
 o.append(str(a if dep[a]>=dep[b] else b))
sys.stdout.write('\n'.join(o)+'\n')
