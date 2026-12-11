import sys
d=list(map(int,sys.stdin.buffer.read().split()));n=d[0]
c=[0]*(n+1)
for b in d[1:1+n-1]: c[b]+=1
sys.stdout.write(' '.join(str(c[i]) for i in range(1,n+1))+'\n')
