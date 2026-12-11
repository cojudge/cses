import sys

def main():
    n = int(input())
    total = n * (n + 1) // 2
    if total % 2:
        print("NO")
        return
    target = total // 2
    first, second = [], []
    for x in range(n, 0, -1):
        if x <= target:
            first.append(x)
            target -= x
        else:
            second.append(x)
    sys.stdout.write("YES\n%d\n%s\n%d\n%s\n" % (
        len(first), ' '.join(map(str, first)), len(second), ' '.join(map(str, second))))

main()
