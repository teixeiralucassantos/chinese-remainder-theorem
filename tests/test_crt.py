import math
import random

import pytest

from chinese_remainder_theorem import solve_crt


def _brute_force(congruences):
    moduli = [m for _, m in congruences]
    lcm = 1
    for m in moduli:
        lcm = lcm * m // math.gcd(lcm, m)
    for x in range(lcm):
        if all(x % m == r % m for r, m in congruences):
            return x, lcm
    return None


class TestSolveCRT:
    def test_the_classic_textbook_example(self):
        assert solve_crt([(2, 3), (3, 5), (2, 7)]) == (23, 105)

    def test_a_single_congruence_returns_itself(self):
        assert solve_crt([(4, 9)]) == (4, 9)

    def test_an_inconsistent_system_has_no_solution(self):
        assert solve_crt([(0, 2), (1, 2)]) is None

    def test_non_coprime_but_consistent_moduli_still_solve(self):
        """Moduli 4 and 6 share a factor of 2; the two congruences
        agree on that shared factor (both give x = 2 mod 2), so a
        solution exists even though 4 and 6 are not coprime."""
        result = solve_crt([(2, 4), (2, 6)])
        assert result is not None
        x, modulus = result
        assert modulus == 12
        assert x % 4 == 2
        assert x % 6 == 2

    def test_non_coprime_and_inconsistent_moduli_have_no_solution(self):
        """Moduli 4 and 6 again share a factor of 2, but here the
        congruences disagree on it (0 mod 2 vs 1 mod 2)."""
        assert solve_crt([(0, 4), (1, 6)]) is None

    def test_rejects_an_empty_system(self):
        with pytest.raises(ValueError):
            solve_crt([])

    def test_rejects_a_non_positive_modulus(self):
        with pytest.raises(ValueError):
            solve_crt([(1, 0)])

    def test_a_remainder_larger_than_its_modulus_is_normalized(self):
        assert solve_crt([(10, 3)]) == (1, 3)


class TestRandomStressAgainstBruteForce:
    def test_many_random_systems_match_brute_force_search(self):
        """The core correctness property: the solution found must
        match an exhaustive search over the full modulus range
        (or correctly report no solution), across many random
        systems with both coprime and non-coprime moduli - this is
        exactly what would catch a bug in the pairwise-merge
        consistency check or the Bezout-identity reconstruction."""
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(1, 4)
            moduli = [rng.randint(1, 12) for _ in range(n)]
            remainders = [rng.randint(0, m - 1) for m in moduli]
            congruences = list(zip(remainders, moduli))

            assert solve_crt(congruences) == _brute_force(congruences)
