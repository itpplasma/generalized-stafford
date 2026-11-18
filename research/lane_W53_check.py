"""Check the right tensor telescope and the extracted coefficient exactly."""

from sympy import Matrix, Symbol, eye, factor, kronecker_product, simplify, zeros


def check_telescoping():
    # The second factor in a tensor is multiplied on the right; the
    # first factor is multiplied on the left in the derivative rule.
    x1 = Matrix([[1, 1], [0, 2]])
    x2 = Matrix([[2, 0], [1, 3]])
    z1 = Matrix([[3, 1], [1, 2]])
    z2 = Matrix([[1, 2], [0, 4]])
    identity = eye(2)

    def product(a, b):
        a1, a2, derivative_a = a
        b1, b2, derivative_b = b
        return (a1*b1, a2*b2, kronecker_product(a1, identity)*derivative_b
                + derivative_a*kronecker_product(identity, b2))

    def add(a, b):
        return tuple(i+j for i, j in zip(a, b))

    def power(a, n):
        result = unit
        for _ in range(n):
            result = product(result, a)
        return result

    def theta(tensor):
        return tensor*(kronecker_product(identity, x2) - kronecker_product(x1, identity))

    unit = (identity, identity, zeros(4))
    x = (x1, x2, eye(4))
    z = (z1, z2, zeros(4))
    d = add(unit, product(z, x))
    t = add(unit, product(x, power(z, 2)))
    f = product(z, product(x, z))
    inputs = [(product(x, z), 2), (product(z, x), 5)]
    h = add(*(product(a, power(x, n)) for a, n in inputs))
    y = add(f, product(h, t))

    def normalized(a):
        return a[2] - d[2]*kronecker_product(identity, d[1].inv()*a[1])

    inverse_tail = kronecker_product(identity, t[1].inv())
    lhs = theta(normalized(y)*inverse_tail)
    rhs = theta((normalized(f) + kronecker_product(h[0], identity)*t[2])*inverse_tail)
    rhs -= kronecker_product(h[0], identity)
    for a, n in inputs:
        tensor = kronecker_product(a[0], identity) + theta(normalized(a))
        rhs += tensor*kronecker_product(identity, x2**n)
    assert lhs == rhs and lhs != zeros(4)


def check_resolvent():
    x = Symbol("x")
    # Left multiplication by the class of x modulo (x²+1)² in the power basis.
    t = Matrix([[0, 0, 0, -1], [1, 0, 0, 0], [0, 1, 0, -2], [0, 0, 1, 0]])
    e = Matrix([1, 0, 0, 0])
    p = (x**2+1)**2
    g = (x*eye(4)-t).inv()*e
    assert ((x*eye(4)-t)*g-e).applyfunc(simplify) == zeros(4, 1)
    assert factor(p*g[-1]) == 1
    # Compare the action on a localized rational element with the divided difference.
    a_t = (t**3+2*t+eye(4))*(t+eye(4)).inv()
    a_x = (x**3+2*x+1)/(x+1)
    delta = (x*eye(4)-t).inv()*(a_x*eye(4)-a_t)*e
    assert (delta - (g*a_x-a_t*g)).applyfunc(simplify) == zeros(4, 1)


if __name__ == "__main__":
    check_telescoping()
    check_resolvent()
    print("PASS: noncommuting right tensor telescope and repeated-factor localization resolvent")
