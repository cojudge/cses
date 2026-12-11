import sys
t=sys.stdin.buffer.read().split();n,q=int(t[0]),int(t[1]);g=t[2:2+n]
p=[[0]*(n+1) for _ in range(n+1)]
for i,row in enumerate(g,1):
 for j,ch in enumerate(row,1):
  p[i][j]=(ch==42)+p[i-1][j]+p[i][j-1]-p[i-1][j-1]
o=[];k=2+n
for _ in range(q):
 y1,x1,y2,x2=map(int,t[k:k+4]);k+=4;o.append(str(p[y2][x2]-p[y1-1][x1-1]))
sys.stdout.write('\n'.join(o)+'\n')
