from glob import*
f,=glob('/input/*');a=open(f).read().split()[1:];o=open('/output/'+f[7:-2]+'out','w')
while a:
 r,c=map(int,a[:2]);w=c+1;g='#'+'#'.join(a[2:2+r])+'#'*w;a=a[2+r:];q=g.find;e=q('E');s={q('S')};p=s;d=0
 while s and e not in s:d+=1;s,p={x+d for x in s for d in(1,-1,w,-w)if g[x+d]>'#'}-p,s
 print(d if s else-1,file=o)