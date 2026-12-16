from glob import*
f,=glob('/input/*');o=open('/output/'+f[7:-2]+'out','w');i=iter(open(f).read().split()[1:])
for r in i:
 c=int(next(i))+1;*s,='#'.join(next(i)for _ in ' '*int(r))+'#'*c
 q=[(s.index('S'),0)]
 for p,d in q:
  if s[p]=='E':break
  if s[p]>'#':s[p]='#';q+=[(p+x,d+1)for x in(1,-1,c,-c)]
 else:d=-1
 print(d,file=o)