import sys
d=list(map(int,sys.stdin.buffer.read().split()));n=d[0]
used=[False]*(n+1);c=0
for i in range(1,1+2*(n-1),2):
 a,b=d[i],d[i+1]
 if not used[a] and not used[b]: used[a]=used[b]=True;c+=1
sys.stdout.write(str(c)+'\n')
