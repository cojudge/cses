def main():
    n = int(input())
    if n in (2, 3):
        print("NO SOLUTION")
        return
    print(' '.join(map(str, list(range(2, n + 1, 2)) + list(range(1, n + 1, 2)))))

main()
