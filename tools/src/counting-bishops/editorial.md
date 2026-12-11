## Approach

Bishops on black squares never attack bishops on white squares, because both diagonal directions preserve the square colour, so the two colours are counted independently and combined by convolution. Within one colour, rotating the board by 45 degrees sends the anti-diagonals to rows whose sets of available main diagonals are nested intervals (all centred at the same point), with lengths equal to the anti-diagonal lengths of that colour. Processing those rows in increasing width, a row of width `a` extends a placement of `t-1` bishops in `a-(t-1)` ways, since the earlier bishops occupy columns inside this row's interval; this DP gives, for each colour, the number of ways to place any number of non-attacking bishops, and the coefficient of `x^k` in the product of the two polynomials is the answer.

## Complexity Analysis

- **Time Complexity:** O(n^2) for the two colour DPs (at most `n` rows and `n` placements each)
- **Space Complexity:** O(n)
