import sys

# Plausible wrong solution: it first hires the a best programmers
# and then the b best remaining artists, ignoring that the greedy
# programmer picks may waste strong artists.
data = sys.stdin.buffer.read().split()
if data:
    a, b, n = int(data[0]), int(data[1]), int(data[2])
    people = []
    idx = 3
    for _ in range(n):
        people.append((int(data[idx]), int(data[idx + 1])))
        idx += 2
    by_x = sorted(range(n), key=lambda i: people[i][0], reverse=True)
    chosen = set(by_x[:a])
    total = sum(people[i][0] for i in chosen)
    rest = [i for i in range(n) if i not in chosen]
    rest.sort(key=lambda i: people[i][1], reverse=True)
    total += sum(people[i][1] for i in rest[:b])
    sys.stdout.write(str(total) + "\n")
