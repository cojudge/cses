import sys
d=list(map(int,sys.stdin.buffer.read().split()));n,q=d[0],d[1];a=d[2:2+n]
st=[a];s=1
while 2*s<=n:
 p=st[-1];st.append(list(map(min,p,p[s:])));s*=2
lg=[0]*(n+1)
for i in range(2,n+1): lg[i]=lg[i//2]+1
o=[];i=2+n
for _ in range(q):
 t=d[i]
 if t==1: i+=3
 else:
  x,y=d[i+1]-1,d[i+2]-1;i+=3;k=lg[y-x+1];o.append(str(min(st[k][x],st[k][y-(1<<k)+1])))
sys.stdout.write('\n'.join(o)+'\n')
