import sys
# str.count counts NON-overlapping occurrences
d = sys.stdin.read().split(); s = d[0]
print('\n'.join(str(s.count(p)) for p in d[2:2 + int(d[1])]))
