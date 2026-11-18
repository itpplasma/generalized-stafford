"""Check cyclic determinants, word paths and mixed skew Laurent coefficients."""

from sympy import Matrix, Symbol, diag, expand, eye, zeros


def cycle(size):
    return Matrix(size, size, lambda i, j: int(j == (i + 1) % size))


def check_determinant_and_paths():
    size = 5
    x, t = Symbol("x"), Symbol("t")
    w = cycle(size)
    w[size - 1, 0] = x
    roots = [2, 5, -1, 8, 3]
    a = diag(*roots)
    assert w**size == x * eye(size)
    assert expand((t * eye(size) - a - w).det() - (t * eye(size) - a).det() + x) == 0

    path = zeros(size)
    path[3, 0] = path[0, 2] = 1
    word = a * path * a * path + 2 * path**2 * a + a**4 + path + path**3
    assert word[3, 2] == roots[3] * roots[0] + 2 * roots[2] != 0


def product(left, right):
    a, da = left
    b, db = right
    return a * b, da * b + a * db


def inverse(pair):
    a, da = pair
    ai = a.inv()
    return ai, -ai * da * ai


def power(pair, h):
    if h < 0:
        return power(inverse(pair), -h)
    result = eye(pair[0].rows), zeros(pair[0].rows)
    for _ in range(h):
        result = product(result, pair)
    return result


def check_shift_coefficients():
    # z = P / t. Ordinary matrix value and t-derivative at zero
    # retain the two terms needed after scalar degree normalization.
    p = cycle(7)
    a = diag(1, 3, 7, 12, 2, 9, -1)
    c = diag(3, 8, 11, -2, 4, 9, 2)
    v = diag(5, 1, -3, 7, 12, -8, 4)

    def shift(matrix, j):
        return p**j * matrix * p**(-j)

    u = c - shift(c, -1)
    eta = 3
    for h in (-3, -1, 1, 2, 5):
        leading, derivative = power((p, a), h)
        s = leading, derivative + eta * p**(h - 1)
        y = c, v * p.inv()
        yp = product(product(s, y), inverse(s))
        correction = eta * eye(7)
        for j in range(min(h, 0), max(h, 0)):
            correction += (1 if h > 0 else -1) * shift(a, j)
        assert s[1] == correction * p**(h - 1)
        assert yp[0] == shift(c, h)
        assert yp[1] * p == shift(v, h) - correction * shift(u, h)
        commutator = (product(y, yp)[1] - product(yp, y)[1]) * p
        expected = u * shift(u, h) * (shift(v * u.inv(), h) - v * u.inv() - correction)
        assert commutator == expected and commutator != zeros(7)


if __name__ == "__main__":
    check_determinant_and_paths()
    check_shift_coefficients()
    print("PASS: cyclic determinant, isolated word path and mixed-shift coefficients at five signed degrees")
