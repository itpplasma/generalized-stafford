"""Exact order controls for lane-RC4-X-monic-reduction.md.

Coefficients are formal polynomials over F_p, not evaluations at random
points.  The PBW basis is Y1^a X1^b Y2^c X2^d, with coefficients on the
right.  Periods are imposed only in explicitly labeled controls.

These checks verify displayed algebraic identities.  They do not prove
the finite-data specialization lemma, module vanishing, or any all-input
affine identity.
"""

from __future__ import annotations

from itertools import product


class PBW:
    def __init__(self, p: int, r_period: int | None = None,
                 s_period: int | None = None):
        self.p, self.r_period, self.s_period = p, r_period, s_period
        self.zero_monomial = (0, 0, 0, 0)
        self.one = {(): 1}
        self.X = self.elem((0, 1, 0, 0))
        self.Y = self.elem((1, 0, 0, 0))
        self.Z = self.elem((0, 0, 0, 1))
        self.W = self.elem((0, 0, 1, 0))
        self.unit = self.elem(self.zero_monomial)

    def var(self, name: str, index: int = 0):
        period = self.s_period if name == "s" else self.r_period if name == "r" else None
        if period is not None:
            index %= period
        return {((name, index),): 1}

    def ca(self, a, b, scalar=1):
        out = dict(a)
        for mon, val in b.items():
            out[mon] = (out.get(mon, 0) + scalar * val) % self.p
            if not out[mon]:
                del out[mon]
        return out

    def cm(self, a, b):
        out = {}
        for ma, va in a.items():
            for mb, vb in b.items():
                mon = tuple(sorted(ma + mb))
                out[mon] = (out.get(mon, 0) + va * vb) % self.p
                if not out[mon]:
                    del out[mon]
        return out

    def cs(self, a, n1=0, n2=0):
        out = {}
        for mon, val in a.items():
            term = self.one
            for name, index in mon:
                shift = n1 if name == "s" else n2 if name == "r" else 0
                term = self.cm(term, self.var(name, index + shift))
            out = self.ca(out, term, val)
        return out

    def elem(self, mon, coef=None):
        c = self.one if coef is None else coef
        return {mon: c} if c else {}

    def field(self, coef):
        return self.elem(self.zero_monomial, coef)

    def add(self, a, b, scalar=1):
        out = dict(a)
        for mon, coef in b.items():
            new = self.ca(out.get(mon, {}), coef, scalar)
            if new:
                out[mon] = new
            else:
                out.pop(mon, None)
        return out

    def rk(self, a, coef):
        return {mon: prod for mon, c in a.items() if (prod := self.cm(c, coef))}

    def sx(self, a, n1=0, n2=0):
        return {mon: shifted for mon, c in a.items()
                if (shifted := self.cs(c, n1, n2))}

    def right_generator(self, a, index):
        out = {}
        for mon, coef in a.items():
            powers = list(mon)
            is_first = index < 2
            n1 = (-1 if index == 1 else 1) if is_first else 0
            n2 = (-1 if index == 3 else 1) if not is_first else 0
            shifted = self.cs(coef, n1, n2)
            powers[index] += 1
            out = self.add(out, self.elem(tuple(powers), shifted))
            if index in (0, 2):
                exponent = mon[index + 1]
                if exponent:
                    coefficient = {}
                    for j in range(1 - exponent, 1):
                        coefficient = self.ca(
                            coefficient, self.var("s" if is_first else "r", j)
                        )
                    lower = list(mon)
                    lower[index + 1] -= 1
                    out = self.add(out, self.elem(
                        tuple(lower), self.cm(coefficient, shifted)
                    ))
        return out

    def mul(self, a, b):
        out = {}
        for mon, coef in b.items():
            term = a
            for index, exponent in enumerate(mon):
                for _ in range(exponent):
                    term = self.right_generator(term, index)
            out = self.add(out, self.rk(term, coef))
        return out

    def power(self, a, n):
        out = self.unit
        for _ in range(n):
            out = self.mul(out, a)
        return out

    def comm(self, a, b):
        return self.add(self.mul(a, b), self.mul(b, a), -1)


def identity_controls(p):
    a = PBW(p)
    s, r = lambda i: a.var("s", i), lambda i: a.var("r", i)
    assert a.comm(a.X, a.Y) == a.field(s(0))
    assert a.comm(a.Z, a.W) == a.field(r(0))
    for u, v in product((a.X, a.Y), (a.Z, a.W)):
        assert not a.comm(u, v)

    k = a.ca(a.cm(s(0), r(1)), a.cm(s(-1), r(0)))
    assert a.mul(a.X, a.field(k)) == a.mul(a.field(a.cs(k, 1, 0)), a.X)
    assert a.mul(a.W, a.field(k)) == a.mul(a.field(a.cs(k, 0, -1)), a.W)

    k0 = a.ca(s(0), r(1))
    k1 = a.ca(a.cm(s(2), r(0)), s(-1))
    k2 = a.ca(s(1), a.cm(r(0), r(1)))
    k3 = a.ca(a.cm(s(0), r(-1)), s(-2))
    beta = a.add(a.add(a.field(k0), a.rk(a.Z, k2)), a.rk(a.W, k3))
    d = a.add(a.add(a.Y, a.rk(a.X, k1), -1), beta, -1)
    expected = a.add(a.field(s(0)), a.rk(a.power(a.X, 2), a.ca(a.cs(k1, -1), k1, -1)))
    expected = a.add(expected, a.mul(a.X, a.add(a.sx(beta, -1), beta, -1)))
    assert a.comm(a.X, d) == expected
    wrong = a.add(a.field(s(0)), a.rk(a.power(a.X, 2), a.ca(a.cs(k1, 1), k1, -1)))
    wrong = a.add(wrong, a.mul(a.X, a.add(a.sx(beta, 1), beta, -1)))
    assert a.comm(a.X, d) != wrong, "inverse-shift order control did not discriminate"

    invariant_alpha = a.add(a.rk(a.X, r(1)), a.rk(a.Z, r(0)))
    invariant_alpha = a.add(invariant_alpha, a.rk(a.W, r(-1)))
    invariant_alpha = a.add(invariant_alpha, a.field(r(2)))
    assert a.comm(a.X, a.add(a.Y, invariant_alpha, -1)) == a.field(s(0))

    d0 = a.add(a.mul(a.X, a.Z), a.unit)
    lhs = a.add(a.mul(a.field(s(0)), d0), a.rk(d0, s(-1)), -1)
    assert lhs == a.field(a.ca(s(0), s(-1), -1))

    f = a.add(a.X, a.rk(a.W, s(0)))
    g = a.add(a.Y, a.rk(a.Z, r(1)))
    h = a.add(a.field(k), a.mul(a.X, a.W))
    assert a.mul(a.mul(f, g), h) == a.mul(f, a.mul(g, h))

    t = a.mul(a.Y, a.X)
    for n in range(1, 5):
        beta, beta_prime = a.unit, a.unit
        negative, positive = {}, {}
        for j in range(n):
            if j:
                negative = a.ca(negative, s(-j))
            beta = a.mul(beta, a.add(t, a.field(negative), -1))
            positive = a.ca(positive, s(j))
            beta_prime = a.mul(beta_prime, a.add(t, a.field(positive)))
        assert a.mul(a.power(a.Y, n), a.power(a.X, n)) == beta
        assert a.mul(a.power(a.X, n), a.power(a.Y, n)) == beta_prime


def periodic_second_controls(p, m):
    a = PBW(p, r_period=m)
    n = p * m
    u, v = a.power(a.Z, n), a.power(a.W, n)
    for z in (a.Z, a.W, a.field(a.var("s", 0))):
        assert not a.comm(u, z)
        assert not a.comm(v, z)
    for j in range(m):
        assert not a.comm(u, a.field(a.var("r", j)))
        assert not a.comm(v, a.field(a.var("r", j)))
    assert a.comm(a.power(a.Z, m), a.W), "p-fold cancellation control disappeared"


def rho_polynomial(a, poly):
    out = {}
    for mon, value in poly.items():
        term = a.one
        for name, index in mon:
            factor = (a.ca(a.var("t"), a.var("s", 0)) if name == "t"
                      else a.var(name, index + (name == "s")))
            term = a.cm(term, factor)
        out = a.ca(out, term, value)
    return out


def first_shift_negative_control(p, m):
    def polynomial(a):
        out, partial = a.one, {}
        for j in range(p * m):
            out = a.cm(out, a.ca(a.var("t"), partial))
            partial = a.ca(partial, a.var("s", j))
        return out

    periodic = PBW(p, s_period=m)
    invariant = polynomial(periodic)
    assert rho_polynomial(periodic, invariant) == invariant
    independent = PBW(p)
    not_invariant = polynomial(independent)
    assert rho_polynomial(independent, not_invariant) != not_invariant


def main():
    for p in (2, 3, 5):
        identity_controls(p)
    print("PASS: formal PBW identities (6), (7), inverse-shift control, associativity, and Euler products; p=2,3,5")
    for p, m in product((2, 3, 5), (1, 2, 3)):
        periodic_second_controls(p, m)
    print("PASS: periodic second-copy central powers Z^(pm), W^(pm); p=2,3,5 and m=1,2,3")
    for p, m in product((2, 3), (1, 2)):
        first_shift_negative_control(p, m)
    print("PASS: periodic first shift admits a monic invariant; independent first shift defeats the same polynomial")
    print("Finite algebraic checks only; specialization and universal module statements require their written proofs.")


if __name__ == "__main__":
    main()
