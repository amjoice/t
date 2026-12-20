import re,glob
f=glob.glob('/i*/*')[0]
open(f.replace('in','out'),'w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(f).read())))))