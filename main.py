import glob,re
p,=glob.glob('/input/*')
o=open('/output'+p[6:-2]+'out','w')
for g in re.split(r'.+ .+\n',open(p).read())[1:]:
 w=g.find('\n')+1
 g=w*'#'+g+w*'#'
 d={g.find('S'):0};q=[*d]
 for x in q:
  for y in x+1,x-1,x+w,x-w:
   if g[y]>'#'and y not in d:q+=y,;d[y]=d[x]+1
 print(d.get(g.find('E'),-1),file=o)