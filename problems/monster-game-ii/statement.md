You are playing a game with `n` levels, and every level has a monster with a given strength. On levels `1` to `n - 1` you may either kill the monster or escape from it; on level `n` you must kill the final monster to win.

Killing a monster of strength `s` takes time `s * f`, where `f` is your current skill factor (smaller is better). Killing monster `i` replaces your skill factor with `f[i]` for the remaining levels; escaping leaves your skill factor unchanged. Unlike the first version of this game, the strengths and skill factors here are arbitrary (not sorted).

Find the minimum total time to win.

**Input**

- The first line contains `n` and `x`, your initial skill factor.
- The second line contains `n` integers `s1, ..., sn`: the monster strengths.
- The third line contains `n` integers `f1, ..., fn`: your skill factor after killing each monster.

**Output**

Print the minimum total time.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x ≤ 10^6
- 1 ≤ si, fi ≤ 10^6
