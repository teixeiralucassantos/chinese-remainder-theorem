"""The Chinese Remainder Theorem - built from scratch - solving a
system of modular congruences `x = r_1 (mod m_1)`, `x = r_2 (mod
m_2)`, ... for the unique `x` modulo `lcm(m_1, m_2, ...)` that
satisfies every one of them at once.

## Merging two congruences at a time

Rather than requiring every modulus to be pairwise coprime (the
textbook statement of CRT), this implementation merges congruences
**pairwise**, which handles the fully general case - moduli that
share common factors - by using the extended Euclidean algorithm
to find `gcd(m1, m2)` and checking the two congruences are
consistent on that shared factor before combining them.

Given `x = r1 (mod m1)` and `x = r2 (mod m2)`, write
`g = gcd(m1, m2) = p*m1 + q*m2` via the extended Euclidean
algorithm. A solution exists exactly when `g` divides `r2 - r1`
(otherwise the two congruences disagree on their shared modulus
and no `x` can satisfy both). When it does, the merged congruence
is `x = r (mod lcm(m1, m2))` for an `r` built from `r1`, `p`, and
the ratio `(r2 - r1) / g` - derived directly from the Bezout
identity rather than assuming `m1` and `m2` are coprime.

Folding every congruence into the running merged one, left to
right, solves the whole system - or discovers partway through that
it has no solution.
"""

from __future__ import annotations

__all__ = ["solve_crt"]


def _extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Returns `(g, x, y)` with `g = gcd(a, b) = a*x + b*y`."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    return old_r, old_s, old_t


def _merge(remainder_a: int, modulus_a: int, remainder_b: int, modulus_b: int) -> "tuple[int, int] | None":
    g, p, _ = _extended_gcd(modulus_a, modulus_b)
    difference = remainder_b - remainder_a
    if difference % g != 0:
        return None

    lcm = modulus_a // g * modulus_b
    merged_remainder = (remainder_a + modulus_a * (p * (difference // g))) % lcm
    return merged_remainder, lcm


def solve_crt(congruences: list[tuple[int, int]]) -> "tuple[int, int] | None":
    """Solves the system of congruences `x = r (mod m)` given as
    `[(r1, m1), (r2, m2), ...]`. Returns `(x, modulus)` - the
    unique solution modulo `lcm` of every modulus - or None if the
    system has no solution. Every modulus must be positive."""
    if not congruences:
        raise ValueError("at least one congruence is required")
    for _, modulus in congruences:
        if modulus <= 0:
            raise ValueError("every modulus must be positive")

    remainder, modulus = congruences[0][0] % congruences[0][1], congruences[0][1]
    for next_remainder, next_modulus in congruences[1:]:
        merged = _merge(remainder, modulus, next_remainder % next_modulus, next_modulus)
        if merged is None:
            return None
        remainder, modulus = merged

    return remainder, modulus
