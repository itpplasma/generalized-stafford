"""Exact right Weyl actions for the residue, shift and squarefree-divisor tests."""

from math import comb, prod

from sympy import Poly, Symbol, diff, expand


X, w = Symbol("X"), Symbol("w")
slope = Symbol("r")


def falling(j, k):
    return prod(j - i for i in range(k))


def check_graded_tail():
    # On the right, c is differentiation in X, Y is X, and P is -d/dw.
    def tail(value):
        first = diff(value, X, 2)
        second = diff(value, X)
        return expand((first + diff(first, X))*w*X**3
                      - diff(2*second + diff(second, X), w)*X**2)

    def direction(value):
        # The y-independent part of the coefficient z_r acts by slope.
        # Its nonconstant part differentiates in X and lowers the degree.
        return expand(w*(slope*value + diff(value, X)) + diff(value, w))

    for j in range(7):
        start = w**2 * X**j
        result = Poly(tail(start), X)
        assert result.degree() <= j + 1
        assert result.nth(j + 1) == falling(j, 2)*w**3 - 4*j*w
        raised = direction(direction(start)) * X**3 + start*X**2
        leading = Poly(raised, X).nth(j + 3)
        assert expand(leading - (slope**2*w**4 + 5*slope*w**2 + 2)) == 0
        expected = falling(j + 3, 2)*leading*w - 2*(j + 3)*diff(leading, w)
        assert expand(Poly(tail(raised) + start, X).nth(j + 4) - expected) == 0


def check_integer_shifts():
    # Entries are (Y order, c order, coefficient) in left normal form.
    examples = [
        [(3, 1, 1), (2, 0, -4), (1, 2, 3)],
        [(2, 4, 1), (1, 3, -2)],
        [(0, 3, 2)],
    ]
    for terms in examples:
        weight = max(l - n for l, n, _ in terms)
        shift = max(l for l, _, _ in terms) + 9
        shifted = []
        for l, n, a in terms:
            for k in range(l + 1):
                index = l - k
                order = n + weight - k
                assert order >= index
                shifted.append((index, order, a*comb(l, k)*falling(shift, k)))
        for j in range(9):
            diagonal = sum(a*falling(j, n) for l, n, a in shifted if n == l)
            arg = j + shift - weight
            old = sum(a*falling(arg, n) for l, n, a in terms if l - n == weight)
            assert diagonal*falling(arg, shift-weight) == old*falling(j+shift, shift)
            assert diagonal != 0


def check_squarefree_support():
    # Here w=d/dX and P=X. Exercise both branches of w(w-1).
    from sympy import exp

    def apply_p(value):
        return expand(diff(value, X, 2) - diff(value, X))

    def iterate(value, n):
        for _ in range(n):
            value = apply_p(value)
        return value

    for j in range(4):
        y = X**j*(1 + exp(X))
        last = iterate(y, j)
        assert last != 0 and apply_p(last) == 0
        expected = (j+1)*(2*diff(last, X) - last)
        assert expand(iterate(X*y, j+1) - expected) == 0
        assert iterate(X*y, j+1) != 0 and iterate(X*y, j+2) == 0


if __name__ == "__main__":
    check_graded_tail()
    check_integer_shifts()
    check_squarefree_support()
    print("PASS: ordered Weyl residue, normalized positive and negative weight shifts, squarefree support")
