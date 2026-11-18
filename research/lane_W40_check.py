"""Exact finite controls for W40-L/S, not a proof of their general statements.

Run with Python 3, standard library only.  The fixed random seed makes the
semisimple capacity and noncommutative reconstruction checks reproducible.
The dual-number example checks the extra kernel under radical reduction.
"""
import random

rng = random.Random(3901)


def mat(n, p):
    return [[rng.randrange(p) for _ in range(n)] for _ in range(n)]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mul(a, b, p):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) % p
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b, p, sign=1):
    return [[(x + sign * y) % p for x, y in zip(ar, br)]
            for ar, br in zip(a, b)]


def rank(a, p):
    a = [row[:] for row in a]
    r = 0
    for j in range(len(a[0])):
        k = next((k for k in range(r, len(a)) if a[k][j] % p), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        u = pow(a[r][j], -1, p)
        a[r] = [(x * u) % p for x in a[r]]
        for k in range(len(a)):
            if k != r:
                v = a[k][j]
                a[k] = [(x - v * y) % p for x, y in zip(a[k], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def inv(a, p):
    n = len(a)
    b = [ar[:] + er[:] for ar, er in zip(a, eye(n))]
    for j in range(n):
        k = next(k for k in range(j, n) if b[k][j] % p)
        b[j], b[k] = b[k], b[j]
        u = pow(b[j][j], -1, p)
        b[j] = [(x * u) % p for x in b[j]]
        for k in range(n):
            if k != j:
                v = b[k][j]
                b[k] = [(x - v * y) % p for x, y in zip(b[k], b[j])]
    return [row[n:] for row in b]


def unit(n, p):
    while True:
        a = mat(n, p)
        if rank(a, p) == n:
            return a


capacity = 0
for p in [2, 3, 5]:
    for n in range(3, 8):
        for r in range(1, 3):
            for q in [2, 3]:
                s = q * r
                if s >= n:
                    continue
                for _ in range(5):
                    left, right, a, b = [unit(n, p) for _ in range(4)]
                    dc = [[int(i == j and i >= r) for j in range(n)]
                          for i in range(n)]
                    dt = [[int(i == j and i < s) for j in range(n)]
                          for i in range(n)]
                    c = mul(mul(left, dc, p), right, p)
                    t = mul(mul(a, dt, p), b, p)
                    projection = inv(left, p)[:r]
                    stack = []
                    for j in range(q):
                        e = [[int(i < r and k == j * r + i)
                              for k in range(n)] for i in range(n)]
                        h = mul(mul(left, e, p), inv(a, p), p)
                        stack += mul(mul(projection, h, p), t, p)
                    assert rank(c, p) == n - r
                    assert rank(t, p) == s
                    assert rank(stack, p) == q * r
                    capacity += 1

reconstruct = 0
wrong_order = 0
for _ in range(30):
    prime, n = 5, 3
    identity = eye(n)
    d, b, c = [unit(n, prime) for _ in range(3)]
    t = mul([[rng.randrange(prime)] for _ in range(n)],
            [[rng.randrange(prime) for _ in range(n)]], prime)
    h, q, e = [mat(n, prime) for _ in range(3)]
    # Alternate the general theorem (c=d) and its c=dp reconstruction.
    if reconstruct % 2 == 0:
        c = d
    p = mul(inv(d, prime), c, prime)
    f = mul(mul(d, e, prime), inv(b, prime), prime)
    rhs = add(identity, mul(mul(mul(h, t, prime), b, prime), q, prime),
              prime, -1)
    capital_p = mul(inv(c, prime), rhs, prime)
    u = add(mul(p, capital_p, prime), mul(e, q, prime), prime, -1)
    v = mul(b, q, prime)
    affine = add(f, mul(h, t, prime), prime)
    lhs = add(mul(d, u, prime), mul(affine, v, prime), prime)
    assert lhs == identity
    bad = add(mul(d, u, prime),
              mul(affine, mul(q, b, prime), prime), prime)
    wrong_order += bad != identity
    reconstruct += 1

assert wrong_order > 0, "The negative control must detect product reversal."


def zero(n):
    return [[0] * n for _ in range(n)]


def matrix_unit(n, i, j):
    e = zero(n)
    e[i][j] = 1
    return e


def dual_mul(a, b, p):
    """Multiply a0 + epsilon*a1 modulo epsilon**2."""
    a0, a1 = a
    b0, b1 = b
    return (mul(a0, b0, p),
            add(mul(a0, b1, p), mul(a1, b0, p), p))


def flatten(a):
    return [x for row in a for x in row]


# A=M_3(F_5[epsilon]/epsilon^2), a=diag(1,1,epsilon),
# d=diag(epsilon,1,1).  M=aA and N=A/dA.
prime, n = 5, 3
a = (zero(n), zero(n))
a[0][0][0] = a[0][1][1] = a[1][2][2] = 1
d = (zero(n), zero(n))
d[1][0][0] = d[0][1][1] = d[0][2][2] = 1
basis = []
radical_basis = []
for i in range(n):
    for j in range(n):
        e = matrix_unit(n, i, j)
        basis.extend([(e, zero(n)), (zero(n), e)])
        radical_basis.append((zero(n), e))
m_vectors = [dual_mul(a, b, prime) for b in basis]
mj_vectors = [dual_mul(a, b, prime) for b in radical_basis]
dimension_m = rank([flatten(v[0]) + flatten(v[1]) for v in m_vectors], prime)
dimension_mj = rank([flatten(v[0]) + flatten(v[1]) for v in mj_vectors], prime)
dimension_image = rank([flatten(v[0]) for v in m_vectors], prime)
dimension_d_a = rank([flatten(dual_mul(d, b, prime)[0]) +
                     flatten(dual_mul(d, b, prime)[1]) for b in basis], prime)
assert dimension_m == 15
assert dimension_mj == 6
assert dimension_m - dimension_mj == 9
assert dimension_image == 6
assert 18 - dimension_d_a == 3

# N is the first constant row.  H1=E_11,H2=E_12 produce both
# arbitrary rows simultaneously; reduction's three extra dimensions
# cause no obstruction to surjectivity onto N^2.
h1 = (matrix_unit(n, 0, 0), zero(n))
h2 = (matrix_unit(n, 0, 1), zero(n))
target_vectors = [dual_mul(h1, v, prime)[0][0] +
                  dual_mul(h2, v, prime)[0][0] for v in m_vectors]
assert rank(target_vectors, prime) == 6

# Stafford recovery: gb=0 and y=ybq imply y=(g+y)bq and
# g=(g+y)(1-bq).  The chosen b,q do not commute.
prime = 5
g, y = [[1, 0]], [[0, 1]]
b, q = [[0, 0], [1, 1]], [[0, 1], [0, 0]]
bq = mul(b, q, prime)
assert bq != mul(q, b, prime)
assert mul(g, b, prime) == [[0, 0]]
assert mul(mul(y, b, prime), q, prime) == y
assert mul(add(g, y, prime), bq, prime) == y
assert mul(add(g, y, prime), add(eye(2), bq, prime, -1), prime) == g

print(f"PASS: {capacity} local-capacity matrix instances over F2,F3,F5.")
print(f"PASS: {reconstruct} ordered reconstruction identities over F5.")
print(f"CONTROL: reversed cofactor order failed {wrong_order}/{reconstruct}.")
print("PASS: dual-number reduction has kernel dimension 3 and surjective target rank 6.")
print("PASS: Stafford recovery identities with noncommuting factors.")
