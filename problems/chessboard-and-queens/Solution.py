import sys

def main():
    board = sys.stdin.read().split()
    cols = [False] * 8
    d1 = [False] * 15
    d2 = [False] * 15
    count = 0

    def place(r):
        nonlocal count
        if r == 8:
            count += 1
            return
        row = board[r]
        for c in range(8):
            if row[c] == '.' and not cols[c] and not d1[r + c] and not d2[r - c + 7]:
                cols[c] = d1[r + c] = d2[r - c + 7] = True
                place(r + 1)
                cols[c] = d1[r + c] = d2[r - c + 7] = False

    place(0)
    print(count)

main()
