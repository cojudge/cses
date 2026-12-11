import sys
d=list(map(int,sys.stdin.buffer.read().split()));n=d[0];x=d[1:1+n];p=d[1+n:1+2*n]
sys.stdout.write(' '.join(str(x[q-1]) for q in p)+'\n')
