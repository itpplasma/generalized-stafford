"""Check singular-tail extraction for the free product of a matrix ring and k[x]."""

from sympy import Matrix, Symbol, expand, eye, zeros


IDENTITY = eye(2)
X = Matrix([[1, 1], [1, 3]])
Z = Symbol("z")
E11 = Matrix([[1, 0], [0, 0]])
E12 = Matrix([[0, 1], [0, 0]])
E21 = E12.T
MATRICES = {"a": E11, "b": E12, "c": E21}


def value(word, x):
    result = IDENTITY
    for letter in word:
        result = result * (x if letter == "x" else MATRICES[letter])
    return result


def extract(word, s):
    # The second summand detects a nonzero Leibniz error at arbitrarily large N.
    scalar = value(word, Z * IDENTITY)
    return expand(scalar[0, 1]).coeff(Z, s + 1) + scalar[1, 1].subs(Z, 1)


def contracted_derivative(word, s):
    return sum((value(word[:j], X) * extract(word[j + 1:], s)
                for j, letter in enumerate(word) if letter == "x"), zeros(2))


def check_truncation():
    tail = "axb"
    assert value(tail, X) == E12 and E12**2 == zeros(2)
    assert X * E12 != E12 * X
    for s in (0, 1, 3):
        assert extract("b", s) == 0  # δ(t) = e11 ⊗ e12
        for n in range(10):
            word = "x" * n + tail
            assert extract(word, s) == int(n == s)
            expected = X**(n - 1 - s) if n > s else zeros(2)
            assert contracted_derivative(word, s) == expected
            # For v = x e21 the first factor of δ(v) is 1.
            assert contracted_derivative("xc" + word, s) == X * E21 * expected + IDENTITY


if __name__ == "__main__":
    check_truncation()
    print("PASS: singular square-zero tail, boundary exponents and nonzero Leibniz errors")
