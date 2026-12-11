## Approach

Skip whole blocks of numbers with the same length: there are 9 one-digit numbers (9 digits), 90 two-digit numbers (180 digits), 900 three-digit numbers, and so on. Once k falls inside the block of length-L numbers, the number containing position k is start + (k − 1) // L and the digit is at index (k − 1) % L of that number.

## Complexity Analysis

- **Time Complexity:** O(q · log k)
- **Space Complexity:** O(1)

## Implementation

```python
import sys

def digit_at(k):
    length, count, start = 1, 9, 1
    while k > length * count:
        k -= length * count
        length += 1
        count *= 10
        start *= 10
    number = start + (k - 1) // length
    return str(number)[(k - 1) % length]

def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    sys.stdout.write('\n'.join(digit_at(int(x)) for x in data[1:q + 1]) + '\n')

main()
```
