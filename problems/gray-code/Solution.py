import sys

def main():
    n = int(input())
    fmt = '0%db' % n
    sys.stdout.write('\n'.join(format(i ^ (i >> 1), fmt) for i in range(1 << n)) + '\n')

main()
