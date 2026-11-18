"""Exact right actions on a transverse fibre and the separated Weyl powers."""


from math import factorial

from sympy import Matrix, Poly, Symbol, diff, expand


w = Symbol("w")
X = Symbol("X")


def check_euler_fibre():
    # In right coordinates c=d/dX, Y=X, u=2+c+c², and C=u cY.
    def euler(value):
        after_u = 2*value + diff(value, X) + diff(value, X, 2)
        return expand(X*diff(after_u, X))

    order = 5
    columns = [[Poly(euler(X**j), X).nth(i) for i in range(order+1)]
               for j in range(order+1)]
    matrix = Matrix(columns).T
    assert matrix.diagonal() == Matrix([[2*j for j in range(order+1)]])
    vectors = {value: basis[0] for value, size, basis in matrix.eigenvects()}
    assert len(vectors) == order+1
    # The two different Euler eigenvalues 2,4 have the same Weyl potential.
    value = sum((vectors[2][j] + vectors[4][j])*X**j for j in range(order+1))
    assert euler(value) != 2*value
    operator_part = (1 + w**2)*euler(euler(value) - 6*value) + w*value
    common_potential = -8*(1+w**2) + w
    assert expand(operator_part - (common_potential*value - diff(value, w))) == 0


def check_sparse_weyl_actions():
    degree = 2
    potential = 2*w**2 - 3*w + 1
    bound = degree*2
    threshold = 5
    gap = 2*bound+1
    powers = range(threshold+bound+1, threshold+bound+1+2*(bound+1)*gap, gap)
    vectors = []
    for start in (0, bound+1):
        phi = sum(w**n for n in powers[start:start+bound+1])
        for a in range(degree+1):
            for b in range(degree-a+1):
                value = phi*w**a
                for _ in range(b):
                    value = expand(value*potential - diff(value, w))
                vectors.append(Poly(value, w))
    rows = [[vector.nth(i) for vector in vectors]
            for i in range(threshold+1, max(v.degree() for v in vectors)+1)]
    assert Matrix(rows).rank() == len(vectors)


def check_double_zero():
    for j in range(2, 8):
        vector = X**j
        value = vector
        for r in range(1, j):
            vector = X*diff(vector, X, 2)
            value += (-w**2/2)**r*vector/factorial(r)
        assert Poly(value, w).degree() == 2*(j-1)
        assert diff(value, X, 2*j) == 0
        assert expand(diff(value, w) + w*X*diff(value, X, 2)) == 0


if __name__ == "__main__":
    check_euler_fibre()
    check_sparse_weyl_actions()
    check_double_zero()
    print("PASS: right Euler action, repeated Weyl potential, separated polynomial action and unbounded-degree double-zero family")
