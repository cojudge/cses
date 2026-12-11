An integer is given through its prime factorization: `n` distinct primes `x[1], ..., x[n]`, where prime `x[i]` appears with exponent `k[i]`. Find the number of divisors, the sum of the divisors, and the product of the divisors of this integer. Print each of the three values modulo `1\,000\,000\,007`.

**Input**

- The first line contains `n`, the number of parts in the factorization.
- After that, there are `n` lines. Each line contains integers `x` and `k`: a prime `x` and its exponent `k`.

**Output**

Print three integers modulo `1\,000\,000\,007`: the number of divisors, their sum, and their product.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 2 ≤ x ≤ 10^6
- each `x` is a distinct prime
- 1 ≤ k ≤ 10^9
