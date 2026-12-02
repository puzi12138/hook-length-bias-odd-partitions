"""Verify the finite polynomial certificates in the supplement.

Run with Python 3.9 or later and SymPy: python verify.py
The proof in the supplement explains why these checks cover every size n.
"""
from functools import lru_cache
from math import prod

from sympy import Poly, symbols


x = symbols("q")
q = Poly(x, x, domain="ZZ")
one = q**0


@lru_cache(None)
def gaussian(upper, lower):
    """Gaussian binomial in base q squared."""
    if lower == 0 or lower == upper:
        return one
    return gaussian(upper-1, lower-1) + q**(2*lower)*gaussian(upper-1, lower)


def cleared_hook_series(hook_length, quotients):
    """Common denominator times the normalized marked-cell series R_h."""
    total = 0*one
    for arm in range(hook_length):
        leg = hook_length - 1 - arm
        width = arm // 2
        start = 1 + 2*(arm % 2)
        rectangle = gaussian(leg + width, width)
        for count in range(width + 1):
            index = leg + 1 + count
            exponent = 2*width + start*index + count*(count-1)
            numerator = (-1)**count * q**exponent * rectangle * gaussian(width, count)
            total += numerator * quotients[index]
    return total


def certificate(k, largest_small_part, period):
    factors = [one - q**(2*i) for i in range(1, k+2)]
    common = prod(factors, start=one)
    quotients = [None] + [common.exquo(factor) for factor in factors]
    difference = cleared_hook_series(k, quotients) - cleared_hook_series(k+1, quotients)
    small_parts = prod((one + q**j for j in range(1, largest_small_part+1)), start=one)
    polynomial = ((one - q**period) * small_parts * difference).exquo(common)
    degree = polynomial.degree()
    values = []
    for n in range(degree + period + 1):
        previous = values[n-period] if n >= period else 0
        values.append(int(polynomial.nth(n)) + previous)
    return degree, values


def verify():
    degree, values = certificate(8, 11, 9)
    assert degree == 99
    assert values[:12] == [0]*8 + [4, -3, 4, 0]
    assert min(values[12:100]) == 1
    assert values[99:108] == [13, 14, 14, 13, 15, 15, 14, 15, 15]
    assert min(values[-9:]) == 13
    print("k=8: degree 99, period 9, sole negative coefficient at 9")

    # k, period, polynomial degree, minimum in the final period, negative values
    cases = [
        (10, 55, 323, 9530, [-4, -1, -1]),
        (12, 39, 416, 107524, [-5, -2, -3, -2]),
        (14, 105, 610, 1278224, [-6, -3, -5, -5, -3]),
        (16, 17, 669, 15790320, [-7, -4, -7, -8, -8, -6, -4]),
        (18, 171, 988, 200933914, [-8, -5, -9, -11, -13, -13, -15, -5]),
        (20, 105, 1106, 2617884420, [-9, -6, -11, -14, -18, -20, -26, -20, -19, -7]),
    ]
    for k, period, expected_degree, tail_minimum, negative_values in cases:
        degree, values = certificate(k, 2*k+1, period)
        assert degree == expected_degree and min(values[-period:]) == tail_minimum
        assert values[:k] == [0]*k and 0 not in values[k:]
        expected = [(k+1+2*i, v) for i, v in enumerate(negative_values)]
        actual = [(n, v) for n, v in enumerate(values) if v < 0]
        assert actual == expected
        assert actual[-1][0] <= 2*k+1
        assert min(values[n-1] + v for n, v in actual) == 1
        print(f"k={k}: degree {degree}, period {period}, last negative at {actual[-1][0]}")


if __name__ == "__main__":
    verify()
