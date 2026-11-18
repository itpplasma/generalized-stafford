"""Exact matrix certificates over the first rational Weyl algebra."""

from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_ideal_exchange import Weyl


zero = Weyl.scalar(1, 0)
one = Weyl.scalar(1, 1)
x = Weyl.variable(1, 0)
p = Weyl.variable(1, 1)


def product(left, right):
    return [[sum((u * v for u, v in zip(row, col)), zero)
             for col in zip(*right)] for row in left]


def add(left, right):
    return [[u + v for u, v in zip(a, b)] for a, b in zip(left, right)]


def identity(n):
    return [[one if i == j else zero for j in range(n)] for i in range(n)]


def rank_one_transfer():
    assert p * x - x * p == one
    assert (x * p) * x**3 == x**2 * (x**2 * p + 3 * x)
    c = [[zero, x], [zero, zero]]
    assert product(c, c) == [[zero, zero], [zero, zero]]
    d = [[x, zero], [zero, one]]
    a = offset = [[zero, zero], [one, zero]]
    h = [[zero, F(1, 6) * p**3 * x], [zero, zero]]
    v = [[x, zero], [zero, zero]]
    u = [[-F(1, 6) * x**2 * p**3 - F(3, 2) * x * p**2 - 3 * p, zero],
         [-x**2, one]]
    right = product(d, v)
    assert add(product(d, u), product(add(offset, product(h, a)), right)) == identity(2)
    assert add(product(d, u), product(add(offset, product(a, h)), right)) != identity(2)
    print("PASS nilpotent rank-one element, singular tail and ordered integral certificate")


def fullness_groups(n, rank):
    # On W/xW this operator extracts the constant term through degree n-1.
    projection = sum((F((-1)**k, factorial(k)) * x**k * p**k
                      for k in range(n)), zero)
    last_row = [x**j * projection for j in range(n)]
    last_column = [F(1, factorial(i)) * p**i for i in range(1, n + 1)]
    unit = identity(n)
    rows = [[(unit[i][j] - last_column[i] * x * last_row[j]).left_x_divide()
             for j in range(n)] for i in range(n)] + [last_row]
    columns = unit + [last_column]

    # The first rank diagonal entries of a are x. Pad each incomplete group by zero.
    a = [[x if i == j and i < rank else zero for j in range(n)] for i in range(n)]
    total = [[zero for _ in range(n)] for _ in range(n)]
    for start in range(0, n + 1, rank):
        count = min(rank, n + 1 - start)
        left = [[columns[start + j][i] if j < count else zero for j in range(n)]
                for i in range(n)]
        right = rows[start:start + count] + [[zero] * n for _ in range(n - count)]
        total = add(total, product(product(left, a), right))
    assert total == unit
    print(f"PASS rank {rank} in size {n}, identity in {(n + rank) // rank} two-sided terms")


def two_generator_reduction():
    s = x**2
    v1 = F(1, 6) * p**2 * (2 * x * p + 5)
    v2 = F(1, 6) * (3 - 2 * x * p)
    assert s * v1 + p**2 * s * v2 == one
    a, b = p * x, p * x + 2
    k1, k2 = x * v1, x * v2
    t = (a * k1 + b * k2).left_x_divide()
    h1, h2 = one - t, (one - t) * p**2
    assert (a + x * h1 * x) * k1 + (b + x * h2 * x) * k2 == x
    assert (a + x * h1 * x) * k1 + (b + x * p**2 * h1 * x) * k2 != x
    print("PASS ordered three-to-two reduction with regular nonunit tails")


if __name__ == "__main__":
    rank_one_transfer()
    two_generator_reduction()
    for size, rank in [(1, 1), (3, 1), (4, 2), (5, 2), (4, 4)]:
        fullness_groups(size, rank)
