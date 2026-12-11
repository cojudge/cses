import sys
d=list(map(int,sys.stdin.buffer.read().split()));n,q=d[0],d[1];x=d[2:2+n]
o=[str(x[d[2+n+2*i]-1]) for i in range(q)]
sys.stdout.write('\n'.join(o)+'\n')
