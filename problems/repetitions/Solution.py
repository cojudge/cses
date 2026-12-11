import sys
from itertools import groupby

def main():
    s = sys.stdin.readline().strip()
    print(max(sum(1 for _ in g) for _, g in groupby(s)))

main()
