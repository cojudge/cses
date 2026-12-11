import sys


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    s = tokens[0].decode()

    # Greedy rounds: scan the sequence until all four letters have
    # appeared in the current round. The letter completing the round
    # is the farthest of the four first occurrences, so taking it
    # after the round advances the current position as far as
    # possible, which can only shorten (never lengthen) the shortest
    # absent subsequence of the remaining suffix. Finally, in the
    # last partial round append a letter that never appeared.
    answer = []
    seen = set()
    for ch in s:
        if ch not in seen:
            seen.add(ch)
            if len(seen) == 4:
                answer.append(ch)
                seen = set()
    for ch in "ACGT":
        if ch not in seen:
            answer.append(ch)
            break

    sys.stdout.write(''.join(answer) + "\n")


main()
