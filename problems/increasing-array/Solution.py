import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    cur = int(data[1])
    moves = 0
    for t in data[2:n + 1]:
        x = int(t)
        if x < cur:
            moves += cur - x
        else:
            cur = x
    print(moves)

main()
