import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    coins = sorted(map(int, data[1:1 + n]))

    reachable_up_to = 0           # every sum in 1..reachable_up_to can be formed
    for coin in coins:
        if coin > reachable_up_to + 1:
            break                 # the sum reachable_up_to + 1 is impossible
        reachable_up_to += coin
    print(reachable_up_to + 1)


main()
