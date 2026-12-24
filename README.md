# chinese-remainder-theorem

The Chinese Remainder Theorem - built entirely from scratch -
solving a system of modular congruences `x = r_1 (mod m_1)`,
`x = r_2 (mod m_2)`, ... for the unique `x` modulo
`lcm(m_1, m_2, ...)` that satisfies every one of them at once.

## Decisions worth knowing

- **Congruences are merged pairwise**, rather than requiring
  every modulus to be pairwise coprime (the textbook statement of
  CRT) - this handles the fully general case, including moduli
  that share common factors.
- **The extended Euclidean algorithm finds `gcd(m1, m2)` as a
  Bezout combination** `g = p*m1 + q*m2`; a solution to the merged
  pair exists exactly when `g` divides the difference of the two
  remainders (otherwise the congruences disagree on their shared
  factor). When it does, the merged remainder and modulus
  (`lcm(m1, m2)`) are built directly from that Bezout identity.
- **Folding every congruence into one running merged congruence**,
  left to right, solves the whole system - or discovers partway
  through that no solution exists.

## Usage

```python
from chinese_remainder_theorem import solve_crt

solve_crt([(2, 3), (3, 5), (2, 7)])   # (23, 105)
solve_crt([(0, 4), (1, 6)])           # None - inconsistent
```

## Tests

`pytest` (9 tests) plus an end-to-end demo: the classic "count of
eggs" puzzle, a non-coprime-but-consistent case, a non-coprime-
and-inconsistent case, and 300 random systems (both coprime and
non-coprime moduli) matched against exhaustive search over the
full modulus range.

- `test_many_random_systems_match_brute_force_search` is the
  strongest available correctness check - confirming the solution
  found (or correctly reported absence of one) matches an
  exhaustive search, across many random systems, which is exactly
  what would catch a bug in the pairwise-merge consistency check
  or the Bezout-identity reconstruction.

## Known limitations

- Brute-force verification in tests is exponential in the lcm of
  the moduli, so it is only used on small moduli (up to 12) - it
  is not itself part of the production algorithm, which runs in
  O(n log(max modulus)) via repeated extended Euclidean merges.
- Only integer congruences with positive moduli are supported.
