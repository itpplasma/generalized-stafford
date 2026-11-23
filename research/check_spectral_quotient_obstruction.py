"""Exact finite-field oracle for Proposition 3's coordinate identities.

This checks ranks and Frobenius projectors only. The infinite simple
module and its common regular annihilator are supplied by the written
proof, not by a finite matrix-ring model.
"""

from itertools import product


class Field:
    def __init__(self, q):
        assert q in (2, 3, 4)
        self.q = q

    def add(self, x, y):
        return x ^ y if self.q == 4 else (x + y) % self.q

    def neg(self, x):
        return x if self.q == 4 else (-x) % self.q

    def sub(self, x, y):
        return self.add(x, self.neg(y))

    def mul(self, x, y):
        if self.q != 4:
            return x * y % self.q
        out = 0
        while y:
            if y & 1:
                out ^= x
            y >>= 1
            x <<= 1
            if x & 4:
                x ^= 7  # F_2[a]/(a^2+a+1)
        return out

    def power(self, x, n):
        out = 1
        for _ in range(n):
            out = self.mul(out, x)
        return out

    def rank(self, rows):
        rows = [row[:] for row in rows]
        rank = 0
        for col in range(len(rows[0])):
            pivot = next((i for i in range(rank, len(rows))
                          if rows[i][col]), None)
            if pivot is None:
                continue
            rows[rank], rows[pivot] = rows[pivot], rows[rank]
            inv = self.power(rows[rank][col], self.q - 2)
            rows[rank] = [self.mul(inv, v) for v in rows[rank]]
            for i in range(len(rows)):
                if i != rank and rows[i][col]:
                    a = rows[i][col]
                    rows[i] = [self.sub(x, self.mul(a, y))
                               for x, y in zip(rows[i], rows[rank])]
            rank += 1
            if rank == len(rows):
                break
        return rank


def check(q, r):
    field = Field(q)
    grid = list(product(range(q), repeat=r))
    n = len(grid)
    ambient = r * n + 1

    def basis(i):
        vector = [0] * ambient
        vector[i] = 1
        return vector

    s = [[basis(j * n + a) for a in range(n)] for j in range(r)]
    w = basis(ambient - 1)
    assert field.rank([s[j][a] for j in range(r) for a in range(n)]) == r * n
    assert field.rank([s[j][a] for j in range(r) for a in range(n)] + [w]) == r * n + 1

    for mu_index, mu in enumerate(grid):
        old_rows = []
        for a, lam in enumerate(grid):
            row = [0] * ambient
            for j in range(r):
                row[j * n + a] = field.sub(mu[j], lam[j])
            old_rows.append(row)
        assert [a for a, row in enumerate(old_rows) if not any(row)] == [mu_index]
        assert field.rank(old_rows) == n - 1
        assert field.rank(old_rows + [w]) == n

        for lam in grid:
            projector = 1
            for j in range(r):
                assert field.power(mu[j], q) == mu[j]
                factor = field.sub(1, field.power(field.sub(mu[j], lam[j]), q - 1))
                projector = field.mul(projector, factor)
            assert projector == int(mu == lam)

    return {"q": q, "r": r, "head": n, "bad_candidates": n,
            "candidate_cokernel_length": 1, "retained_length": 1,
            "first_residual_length": r}


if __name__ == "__main__":
    for parameters in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1), (4, 2)):
        print(check(*parameters))
    print("PASS: finite-field coordinate ranks and Frobenius projectors only.")
