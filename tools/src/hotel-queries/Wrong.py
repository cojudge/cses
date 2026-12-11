import sys,bisect
d=list(map(int,sys.stdin.buffer.read().split()));n,m=d[0],d[1];h=d[2:2+n]
rp=[];rv=[];c=-1
for i,v in enumerate(h,1):
 if v>c: c=v;rp.append(i);rv.append(v)
o=[]
for r in d[2+n:2+n+m]:
 j=bisect.bisect_left(rv,r);o.append(str(rp[j]) if j<len(rp) else '0')
sys.stdout.write(' '.join(o)+'\n')
