from itertools import permutations

def main():
    s = input().strip()
    res = sorted(set(''.join(p) for p in permutations(s)))
    print(len(res))
    print('\n'.join(res))

main()
