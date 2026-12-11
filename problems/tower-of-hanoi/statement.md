There are three stacks numbered 1, 2 and 3. Stack 1 holds `n` disks of different sizes, with the largest at the bottom and the smallest on top. Move all the disks to stack 3.

In one move you take the top disk of a stack and put it on top of another stack. A disk may never be placed on top of a smaller disk.

Find a solution that uses the minimum number of moves.

**Input**

A single integer `n`.

**Output**

First print `k`, the minimum number of moves. Then print `k` lines describing the moves in order; each line contains two integers `a` and `b`, meaning a disk is moved from stack `a` to stack `b`.

**Constraints:**

- 1 ≤ n ≤ 16
