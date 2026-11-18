"""Exact right-ideal certificates and modular image obstructions for derivative powers."""

from sympy import Function, Poly, cancel, diff, expand, ff, gcd, prod, symbols


def coefficient_certificate():
    z, y = symbols('z y')
    vector = Function('f')(z)
    c = z**2 - y

    def commutator(f):
        return diff(c*f, z, 2) - c*diff(f, z, 2)

    def square(f):
        # The two terms generating the right ideal give multiplication by z².
        return (commutator(c*f) - c*commutator(f)) / 8

    def parameter(f):
        return square(f) - c*f

    def second_square(f):
        # y commutes with differentiation, so this expression stays in the ideal.
        return diff(c*f, z, 2) + parameter(diff(f, z, 2))

    assert expand(square(vector)) == z**2 * vector
    euler = z * diff(vector, z)
    first = square(diff(2*euler + 5*vector, z, 2))
    second = second_square(3*vector - 2*euler)
    assert expand((first + second) / 6 - vector) == 0


def modular_images():
    x = symbols('x')

    def image(p, m, n):
        basis = set()
        for start in range(p):
            degree = start + m
            if degree >= p:
                continue
            coefficient = 1
            for _ in range(n):
                coefficient = coefficient * degree % p
                degree -= 1
                if not coefficient:
                    break
            if coefficient:
                basis.add(degree)
        return basis

    for p in (2, 3, 5, 7, 11, 13):
        for m in range(1, p):
            first = image(p, m, 0)
            assert len(first) == p-m
            for n in range(p+2):
                assert (len(first | image(p, m, n)) == p) == (m <= n <= p-m)

            # Balancing each translate on the right gives polynomials in zX.
            # A polynomial Bezout identity lifts to the actual Weyl algebra.
            q = p-m
            common = Poly(0, x, modulus=p)
            for index in range((p + q - 1) // q):
                n = index*q
                if n < m:
                    polynomial = ff(x, m-n) * ff(x+n, n)
                else:
                    polynomial = ff(x+n, n)
                common = gcd(common, Poly(polynomial.expand(func=True), x, modulus=p))
            assert common.degree() == 0


def global_contact():
    x, y, t, z = symbols('x y t z')

    # For the symplectic form dx dy / x, the Hamiltonian is y + (x-1)^b.
    for b in (2, 3):
        for m in (1, 2, 3):
            value = y**m
            for j in range(b*m):
                assert value.subs({x: 1, y: 0}) == 0
                value = expand(x * (diff(value, x) - b*(x-1)**(b-1)*diff(value, y)))
            assert value.subs({x: 1, y: 0}) != 0

    # The interpolation leading coefficient is computed in two independent ways.
    nodes = (t, t + t**2, -t + t**3)
    f = (z - t)**2 + t*z**3 + z**5
    coefficient = sum(f.subs(z, node) / prod(node - other for other in nodes if other != node)
                      for node in nodes)
    remainder = Poly(f, z).rem(Poly(prod(z - node for node in nodes), z))
    assert cancel(coefficient - remainder.nth(2)) == 0
    assert cancel(coefficient).subs(t, 0) == 1


if __name__ == '__main__':
    coefficient_certificate()
    modular_images()
    global_contact()
    print('PASS: quadratic right certificate, six modular characteristics, Hamiltonian contacts and interpolation')
