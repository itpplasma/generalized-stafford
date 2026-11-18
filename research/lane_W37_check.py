"""Exact finite instances of the group shifts, support separation and width obstruction."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod

from sympy import Matrix, eye, zeros


def check_simple_domain_stage():
    size = 16
    shift = zeros(size)
    for row in range(size):
        shift[row, (row + 1) % size] = 2
    values = [3 + i * i for i in range(size)]
    diagonal = Matrix.diag(*values)
    moved = Matrix.diag(*(values[1:] + values[:1]))
    assert shift * diagonal == moved * shift
    assert shift**size == 2**size * eye(size)
    projectors = [
        Matrix([[1 - a, 1], [a * (1 - a), a]]) for a in range(size - 1)
    ]
    assert all(p * p == p and p.rank() == 1 for p in projectors)
    blocks = [2 * (eye(2) - p) for p in projectors] + [eye(2)]
    image_rank = sum(block.rank() for block in blocks)
    assert image_rank == 17
    complement_rank = 2 * image_rank - 2 * size
    chern_classes = [1]
    for _ in projectors:
        chern_classes = chern_classes + [2 * term for term in chern_classes]
    assert complement_rank == 2 < len(projectors)
    assert chern_classes[-1] == 32768
    for stage in range(1, 16):
        density = prod(1 - Fraction(1, 2 ** (i + 3)) for i in range(1, stage + 1))
        assert density > Fraction(7, 8)


def check_infinite_field_minors():
    group = list(permutations(range(3)))
    coefficients = dict(zip(group, [18, 73, 98, 9, 33, 16], strict=True))

    def parity(g):
        return sum(g[i] > g[j] for i, j in combinations(range(3), 2)) % 2

    matrix = zeros(len(group))
    for x in group:
        for j, h in enumerate(group):
            gh = tuple(x[i] for i in h)
            matrix[group.index(gh), j] = coefficients[x] * (-1) ** (parity(x) * parity(h))
    for size in range(1, len(group) + 1):
        subsets = list(combinations(range(len(group)), size))
        for rows, cols in product(subsets, repeat=2):
            assert matrix.extract(rows, cols).det() != 0


def check_finite_field_support():
    # Left multiplication in F_5[z]/(z^8-2), with the group powers as columns.
    modulus = 5
    coefficients = [1, 3, 4, 2, 1, 1, 4, 2]
    size = len(coefficients)
    rows = [[0] * size for _ in coefficients]
    for h, x in product(range(size), repeat=2):
        carry, target = divmod(x + h, size)
        rows[target][h] = (2**carry * coefficients[x]) % modulus
    for weight in (1, 2):
        for support in combinations(range(size), weight):
            for values in product(range(1, modulus), repeat=weight):
                image = [
                    sum(a * rows[i][j] for i, a in zip(support, values)) % modulus
                    for j in range(size)
                ]
                assert sum(value != 0 for value in image) > 2


def check_singular_constants():
    # The four Pauli group basis elements represent the scalar twist over F_5.
    basis = [eye(2), Matrix.diag(1, -1), Matrix([[0, 1], [1, 0]])]
    basis.append(basis[1] * basis[2])
    coefficients = list(product(range(5), repeat=4))
    matrices = [sum((a * u for a, u in zip(row, basis)), zeros(2)) % 5
                for row in coefficients]
    assert len({tuple(m) for m in matrices}) == 625
    ranks = [0, 0, 0]
    singular = (basis[0] + basis[1]) % 5
    fibres = {}
    for matrix in matrices:
        rank = 2 if matrix.det() % 5 else int(any(matrix))
        ranks[rank] += 1
        product_row = tuple((singular * matrix) % 5)
        fibres[product_row] = fibres.get(product_row, 0) + 1
    assert ranks == [1, 144, 480]
    assert len(fibres) == 25 and set(fibres.values()) == {25}
    assert (singular * basis[2] - basis[2] * singular) % 5 != zeros(2)


if __name__ == "__main__":
    check_simple_domain_stage()
    check_infinite_field_minors()
    check_finite_field_support()
    check_singular_constants()
    print("PASS: stage rank 17, top Chern coefficient 32768, twisted S3 minors, finite-field supports and singular-constant fibres")
