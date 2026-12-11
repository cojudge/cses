import sys,bisect
t=sys.stdin.buffer.read().split();n,q=int(t[0]),int(t[1]);s=sorted(map(int,t[2:2+n]))
o=[];i=2+n
for _ in range(q):
 if t[i]==b'!': i+=3
 else:
  a,b=int(t[i+1]),int(t[i+2]);i+=3;o.append(str(bisect.bisect_right(s,b)-bisect.bisect_left(s,a)))
sys.stdout.write('\n'.join(o)+'\n')
