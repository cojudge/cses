import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    position = [0] * (n + 2)
    for index in range(n):
        position[int(data[1 + index])] = index

    rounds = 1
    for value in range(1, n):
        if position[value + 1] < position[value]:
            rounds += 1           # value + 1 lies to the left, so it needs a new pass
    print(rounds)


main()
