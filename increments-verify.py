"""Verify the all-n odd-part hook-difference classifications for even 10 <= k <= 384.

Requires only the Python 3 standard library and the accompanying increments-signs.tsv.
Run with no arguments for all rows, or with --through 22 for a short check.
For a direct evaluation of each marked-arm summand, add --direct.
"""
import argparse
import csv
from pathlib import Path


PART_LIMIT = 385
FIELDS = ("k", "first_negative", "last_negative", "number_negative",
          "D_at_last", "D_at_next_odd", "zeros_at_or_above_k")


def require(condition, message):
    if not condition:
        raise ValueError(message)


class PackedSeries:
    """Evaluate truncated integer power series at 2**bits modulo that base to N+1."""

    def __init__(self, degree, width):
        self.degree = degree
        self.width = width
        self.bits = 8 * width
        self.half = 1 << (self.bits - 1)
        self.mask = (1 << (self.bits * (degree + 1))) - 1
        self.bias = int.from_bytes(self.half.to_bytes(width, "little") * (degree + 1), "little")

    def shift(self, value, amount):
        if amount > self.degree:
            return 0
        return (value << (amount * self.bits)) & self.mask

    def subtract_shift(self, value, amount):
        return (value - self.shift(value, amount)) & self.mask

    def geometric(self, value, amount):
        # (1-q**amount)^(-1) = product_j (1+q**(2**j * amount)).
        value &= self.mask
        while amount <= self.degree:
            value = (value + (value << (amount * self.bits))) & self.mask
            amount *= 2
        return value

    def digits(self, value):
        length = self.width * (self.degree + 1)
        return ((value + self.bias) & self.mask).to_bytes(length, "little")

    def coefficient(self, digits, index):
        start = index * self.width
        return int.from_bytes(digits[start:start + self.width], "little") - self.half


class QuadraticFamily:
    """Coefficients of f(z,z^2), f(q^2 z,q^2 z^2) and (1-q)g(z,z^2), scaled by base."""

    def __init__(self, ring, base):
        self.ring = ring
        self.base = base
        self.a = (0, 0, 0)
        self.j = (0, 0, 0)
        self.p = 0

    def step(self, index):
        ring = self.ring
        a1, a2, a3 = self.a
        j1, j2, j3 = self.j
        if index == 0:
            a = j = self.base
        else:
            a = (a1 + a2 - a3 + ring.shift(j3, 2) - ring.shift(j2, 1)) & ring.mask
            j = (ring.shift(j2, 2) + ring.shift(a1, 2 * index)
                 - ring.shift(a2, 2 * index - 1)) & ring.mask
        self.p = (self.p + ring.subtract_shift(a - a1 + ring.shift(j, 2), 1)) & ring.mask
        self.a = a, a1, a2
        self.j = j, j1, j2
        return a, ring.geometric(self.p, 2 * (index + 2))


class LinearFamily:
    """Coefficients of f(z,qz) and (1-q)g(z,qz), scaled by base."""

    def __init__(self, ring, base):
        self.ring = ring
        self.base = base
        self.a = (0, 0)
        self.p = 0

    def step(self, index):
        ring = self.ring
        a1, a2 = self.a
        if index == 0:
            a = self.base
        else:
            a = (a1 + ring.shift(a1, 1) - ring.shift(a1, 2 * index)
                 - ring.shift(a2, 1) + ring.shift(a2, 2 * index - 1)) & ring.mask
        increment = ring.subtract_shift(a - a1 + ring.shift(a1, 2 * index), 1)
        self.p = (self.p + increment) & ring.mask
        self.a = a, a1
        return ring.geometric(self.p, 2 * (index + 1))


def differences(ring, base, first, last):
    """Yield base * R_k. The recurrences implement the Gaussian sum in the note.

    Put x=q^2, c_i=(q;x)_i/(z;x)_{i+1}, f=sum c_i y^i and
    g=sum c_i y^i/(1-x^(i+1)). The two substitutions y=z^2,qz give
    the three column families. Multiplying these series by the same base
    gives either the finite core or the genuine hook counts.
    """
    quadratic = QuadraticFamily(ring, base)
    linear = LinearFamily(ring, base)

    def pole(m):
        return ring.geometric(ring.shift(base, m), 2 * m)

    for r in range(1, last // 2 + 1):
        k = 2 * r
        previous_a, previous_b = quadratic.step(k - 2)
        a, b = quadratic.step(k - 1)
        c = linear.step(r - 1)
        if k >= first:
            value = (pole(r) - pole(k) - pole(k + 1) + ring.shift(a + b, k)
                     + ring.shift(previous_b - previous_a, k - 1) - ring.shift(c, r))
            yield k, ring.digits(value)


def direct_differences(ring, base, first, last):
    """Evaluate X_i, Y_i, Z_i of the displayed marked-arm sum separately for each k."""
    for k in range(first, last + 1, 2):
        r = k // 2
        def pole(a):
            return ring.geometric(ring.shift(base, a), 2 * a)

        total = pole(r) - pole(k) - pole(k + 1)
        x = ring.shift(base, k)
        y = ring.shift(base, k - 1)
        z = ring.shift(base, r)
        for i in range(r):
            step = 2 * (i + 1)
            x_div = ring.geometric(x, step)
            y_div = ring.geometric(y, step)
            z_div = ring.geometric(z, step)
            total = (total + x - y + ring.subtract_shift(x_div + y_div - z_div, 1)) & ring.mask
            if i == r - 1:
                break
            # Ratios of the consecutive Gaussian binomials, with their odd product.
            middle = ring.subtract_shift(ring.subtract_shift(y_div, 2*i + 1), 2*(k - 2*i - 2))
            x = ring.shift(middle, 1)
            y = ring.geometric(ring.subtract_shift(middle, 2*(k - 2*i - 3)), 2*(k - i - 2))
            z = ring.shift(ring.subtract_shift(ring.subtract_shift(z_div, 2*i + 1),
                                               2*(r - i - 1)), 1)
        yield k, ring.digits(total)


def period_minimum(k):
    """Compute the exact minimum using the two residue tables and their shared parity."""
    def subsets(modulus):
        counts = [1] + [0] * (modulus - 1)
        for part in range(1, PART_LIMIT + 1):
            shift = part % modulus
            rotated = counts[-shift:] + counts[:-shift] if shift else counts
            counts = [a + b for a, b in zip(counts, rotated)]
        return counts

    first = subsets(2 * k)
    second = subsets(2 * k + 2)
    return min(min(first[p::2]) - max(second[1-p::2]) for p in (0, 1))


def polynomial_bound(k):
    return PART_LIMIT * (PART_LIMIT + 1) // 2 + (k * (k + 1) + 2) // 3


def core_bounds(first, last, series):
    ring = PackedSeries(polynomial_bound(last), (last + PART_LIMIT + 5 + 7) // 8)
    base = 1
    for part in range(1, PART_LIMIT + 1):
        base += base << (part * ring.bits)
    bounds = {}
    for k, digits in series(ring, base, first, last):
        require(period_minimum(k) > 0, f"nonpositive periodic tail at k={k}")
        require(all(ring.coefficient(digits, n) == 0 for n in range(k)), f"core before k={k}")
        require(ring.coefficient(digits, k) == k // 2, f"boundary value at k={k}")
        total = 0
        minimum = None
        bound = k
        for n in range(k, polynomial_bound(k) + 1):
            coefficient = ring.coefficient(digits, n)
            total += coefficient
            minimum = total if minimum is None else min(minimum, total)
            if coefficient <= 0:
                bound = n
        require(minimum >= 0, f"negative prefix at k={k}")
        bounds[k] = bound
        if k % 32 == 0 or k == last:
            print(f"Positive tails and matched prefixes through k={k}", flush=True)
    return bounds


def odd_partition_counts(degree):
    """Euler's pentagonal recurrence from (q;q)_infinity O(q)=(q^2;q^2)_infinity."""
    terms = []
    a = 1
    while a * (3 * a - 1) // 2 <= degree:
        sign = 1 if a % 2 else -1
        for j in (a * (3 * a - 1) // 2, a * (3 * a + 1) // 2):
            if j <= degree:
                terms.append((j, sign))
        a += 1
    values = [0] * (degree + 1)
    values[0] = 1
    for j, sign in terms:
        if 2 * j <= degree:
            values[2 * j] = -sign
    for n in range(1, degree + 1):
        value = values[n]
        for j, sign in terms:
            if j > n:
                break
            value += values[n-j] if sign > 0 else -values[n-j]
        values[n] = value
    return values


def actual_series(degree):
    counts = odd_partition_counts(degree)
    width = ((2 * degree * counts[-1] + 1).bit_length() + 7) // 8
    ring = PackedSeries(degree, width)
    base = int.from_bytes(b"".join(c.to_bytes(width, "little") for c in counts), "little")
    return ring, base


def verify_actual(bounds, table, series):
    ring, base = actual_series(max(bounds.values()) + 2)
    for k, digits in series(ring, base, min(bounds), max(bounds)):
        bound = bounds[k]
        negative = []
        zeros = []
        for n in range(bound + 3):
            value = ring.coefficient(digits, n)
            if n < k:
                require(value == 0, f"nonzero hook difference before k={k}, n={n}")
            elif value < 0:
                negative.append(n)
            elif value == 0:
                zeros.append(n)
        require(negative, f"missing negative segment at k={k}")
        end = negative[-1]
        require(end <= bound and negative == list(range(k+1, end+1, 2)),
                f"nonconsecutive odd negative segment at k={k}")
        require(zeros == ([45] if k == 22 else []), f"unexpected zeros at k={k}: {zeros}")
        row = (k, negative[0], end, len(negative), ring.coefficient(digits, end),
               ring.coefficient(digits, end + 2), ",".join(map(str, zeros)) or "-")
        require(tuple(map(str, row)) == table[k], f"published table differs at k={k}")
        if k % 32 == 0 or k == max(bounds):
            print(f"Actual signs and endpoint values through k={k}", flush=True)


def exceptional_hook_counts():
    def partitions(remaining, largest):
        if remaining == 0:
            yield ()
            return
        start = min(remaining, largest)
        if start % 2 == 0:
            start -= 1
        for part in range(start, 0, -2):
            for tail in partitions(remaining - part, part):
                yield (part,) + tail

    counts = {22: 0, 23: 0}
    for partition in partitions(45, 45):
        heights = [0] * 46
        for length in reversed(partition):
            for column in range(1, length + 1):
                hook = length - column + 1 + heights[column]
                if hook in counts:
                    counts[hook] += 1
                heights[column] += 1
    require(counts == {22: 756, 23: 756}, f"direct count of exceptional hooks differs: {counts}")
    print("H_22(45) = H_23(45) = 756")


def decreasing_example():
    ring, base = actual_series(1303)
    expected = (477750402693347705978963, 503163940414307857832411)
    for method in (differences, direct_differences):
        _, digits = next(method(ring, base, 154, 154))
        values = tuple(ring.coefficient(digits, n) for n in (1301, 1303))
        require(values == expected, f"hook differences for the decreasing step differ: {values}")
    partitions = [1] + [0] * 574
    for part in range(1, 575):
        for weight in range(part, 575):
            partitions[weight] += partitions[weight - part]
    p, p_next = partitions[573:575]
    require((p, p_next) == (114721795630860408658491, 120824433490320564237125),
            "ordinary partition counts for the decreasing step differ")
    cross_product = p * values[1] - p_next * values[0]
    require(cross_product == -51014167606254748975270486590379783449574,
            "cross-product for the decreasing step differs")
    print(f"D_154(1301), D_154(1303) = {values}; p(573), p(574) = {(p, p_next)}")
    print(f"p(573) D_154(1303) - p(574) D_154(1301) = {cross_product}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=Path, default=Path(__file__).with_name("increments-signs.tsv"))
    parser.add_argument("--from-k", type=int, default=10, help="first even k to verify")
    parser.add_argument("--through", type=int, default=384, help="last even k to verify")
    parser.add_argument("--direct", action="store_true", help="evaluate the paired arm sum term by term")
    parser.add_argument("--examples-only", action="store_true",
                        help="only check the 756-hook equality and the decreasing step at k=154")
    args = parser.parse_args()
    exceptional_hook_counts()
    decreasing_example()
    if args.examples_only:
        return
    if not (10 <= args.from_k <= args.through <= 384) or args.from_k % 2 or args.through % 2:
        parser.error("choose endpoints in 10,12,...,384 in increasing order")
    with args.table.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream, delimiter="\t")
        require(tuple(next(reader, ())) == FIELDS, "unexpected table header")
        rows = [tuple(row) for row in reader]
    require(all(len(row) == len(FIELDS) for row in rows), "unexpected table width")
    require([int(row[0]) for row in rows] == list(range(10, 385, 2)), "incomplete k table")
    table = {int(row[0]): row for row in rows}
    series = direct_differences if args.direct else differences
    bounds = core_bounds(args.from_k, args.through, series)
    verify_actual(bounds, table, series)
    print(f"Verified {len(bounds)} all-n classifications. Largest finite cutoff {max(bounds.values())}.")


if __name__ == "__main__":
    main()
