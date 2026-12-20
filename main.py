import re,sys
t=sum(map(float,re.findall(r'took= ?([\d.]+) ?ms',sys.stdin.read())))
print(f'{t:.12g}')
