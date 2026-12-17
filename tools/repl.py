import sys
p=sys.argv[1]; pairs=open(sys.argv[2]).read().strip().split('\n')
s=open(p).read()
for line in pairs:
    if not line.strip(): continue
    a,b=line.split(' => ')
    c=s.count(a)
    if c!=1: print('!!',c,a); continue
    s=s.replace(a,b)
open(p,'w').write(s)
