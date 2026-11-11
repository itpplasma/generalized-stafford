#!/usr/bin/env python3
"""Checker for docs/lane-W23-A-inverse-theorem.md (task W23-A, window covers).

Run:  python3 -I research/lane_W23_A_check.py

Pure Python, exact arithmetic over prime fields and small extensions, well under a
minute. The checks are finite instances of statements proved in the note; they
prove no quantified statement.

A. Lemma 3.1 (covers by q + 1 subspaces): for prime q and (q, d) in a declared
   range, every cover of F_q^d by q + 1 distinct nonzero proper subspaces is a pencil
   (pairwise distinct hyperplanes with one common intersection of codimension two);
   F_q^d is never a union of q distinct nonzero proper subspaces; weights of pencils
   and of line partitions (Remark 3.3). Covers with repeated or zero members are not
   enumerated (they reduce to covers with fewer members).

B. Lemma 3.2 (rank-one spaces): every subspace of F_q^2 (x) F_q^m all of whose
   elements have rank <= 1 lies in F_q^2 (x) u or in v (x) F_q^m.

C. Proposition 4.1 (pencil of places), linear core: for every F_q-linear map
   c : F_q^2 -> U^2, U = F_q^m, condition (i) "every vector of W has c-image with
   dependent components, and no (alpha:beta) kills all of c(W)" is equivalent to
   condition (ii) "c is injective with image F_q^2 (x) s"; under (ii) the lines of W
   and the points of P^1(F_q) correspond bijectively.

D. Proposition 5.1 (private places in the covering model): for windows W of
   constants inside F_{p^k}, the places m_a met by W are a = f^(p-1), one per line,
   W cap X_a = F_p f, and the first moment equals |W| - 1.

E. Remark 2.5 (orientation model): the ideal (2, 1 + sqrt(-5)) of Z[sqrt(-5)] has
   index 2, and 2 is not a norm a^2 + 5 b^2.
"""
import itertools
import sys

FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


# ---------------------------------------------------------------- vectors over F_p

def vec_add(u, v, p):
    return tuple((a + b) % p for a, b in zip(u, v))


def vec_scale(c, u, p):
    return tuple((c * a) % p for a in u)


def all_vectors(p, d):
    return list(itertools.product(range(p), repeat=d))


def span(gens, p, d):
    """Return the span of gens as a frozenset of vectors."""
    S = {tuple([0] * d)}
    for g in gens:
        S = {vec_add(s, vec_scale(c, g, p), p) for s in S for c in range(p)}
    return frozenset(S)


def extend(S, v, p):
    """Span of the subspace S and the vector v."""
    return frozenset(vec_add(s, vec_scale(c, v, p), p) for s in S for c in range(p))


def all_subspaces(p, d):
    """All subspaces of F_p^d, as frozensets of vectors."""
    vecs = all_vectors(p, d)
    zero = frozenset({tuple([0] * d)})
    seen = {zero}
    frontier = [zero]
    while frontier:
        nxt = []
        for S in frontier:
            for v in vecs:
                if v not in S:
                    T = extend(S, v, p)
                    if T not in seen:
                        seen.add(T)
                        nxt.append(T)
        frontier = nxt
    return seen


def dim_of(S, p):
    n, k = len(S), 0
    while n > 1:
        n //= p
        k += 1
    return k


# ---------------------------------------------------------------- part A

def part_A():
    cases = [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (5, 2)]
    for p, d in cases:
        subs = all_subspaces(p, d)
        V = frozenset(all_vectors(p, d))
        proper = [S for S in subs if 1 < len(S) < len(V)]
        # no cover by q proper subspaces
        for combo in itertools.combinations(proper, p):
            check(frozenset().union(*combo) != V,
                  f"A: F_{p}^{d} covered by {p} proper subspaces")
        # every cover by q + 1 proper subspaces is a pencil
        n_covers = 0
        for combo in itertools.combinations(proper, p + 1):
            if frozenset().union(*combo) != V:
                continue
            n_covers += 1
            hyper = all(len(S) == p ** (d - 1) for S in combo)
            inter = {a & b for a, b in itertools.combinations(combo, 2)}
            check(hyper, f"A: cover of F_{p}^{d} with a non-hyperplane")
            check(len(inter) == 1, f"A: cover of F_{p}^{d} with two different intersections")
            L = next(iter(inter))
            check(len(L) == p ** (d - 2), f"A: common intersection not of codim 2")
            weight = sum(len(S) - 1 for S in combo)
            check(weight - (len(V) - 1) == p ** (d - 1) - p,
                  f"A: pencil weight excess wrong for F_{p}^{d}")
        # number of pencils: subspaces of codim 2, each giving one cover
        n_codim2 = sum(1 for S in subs if len(S) == p ** (d - 2))
        check(n_covers == n_codim2, f"A: F_{p}^{d}: {n_covers} covers vs {n_codim2} pencils")
        print(f"A  q={p} d={d}: {len(proper)} proper subspaces, "
              f"{n_covers} covers by q+1 subspaces, all pencils")
    # Remark 3.3: the partition into lines has weight exactly |V| - 1
    for p, d in [(2, 3), (3, 3), (2, 4)]:
        lines = [S for S in all_subspaces(p, d) if len(S) == p]
        check(sum(len(S) - 1 for S in lines) == p ** d - 1, "A: line partition weight")
        check(len(lines) == (p ** d - 1) // (p - 1), "A: number of lines")
    print("A  line partitions have weight |V| - 1 (q=2,3; d=3,4)")


# ---------------------------------------------------------------- part B

def rank_le1(a, b, p):
    """(a, b) in U^2 has rank <= 1 iff a, b are F_p-dependent."""
    if all(x == 0 for x in a) or all(x == 0 for x in b):
        return True
    for c in range(1, p):
        if vec_scale(c, a, p) == b:
            return True
    return False


def part_B():
    for p, m in [(2, 2), (2, 3), (3, 2), (5, 2)]:
        U = all_vectors(p, m)
        zeroU = tuple([0] * m)
        pairs = [(a, b) for a in U for b in U if rank_le1(a, b, p)]
        # encode (a, b) as a vector of length 2m
        def enc(ab):
            return ab[0] + ab[1]

        def dec(v):
            return v[:m], v[m:]
        rk1 = [enc(ab) for ab in pairs if ab != (zeroU, zeroU)]
        found = set()
        frontier = [span([v], p, 2 * m) for v in rk1]
        found.update(frontier)
        while frontier:
            nxt = []
            for S in frontier:
                for v in rk1:
                    if v in S:
                        continue
                    T = extend(S, v, p)
                    if T in found:
                        continue
                    if all(rank_le1(*dec(x), p) for x in T):
                        found.add(T)
                        nxt.append(T)
            frontier = nxt
        for T in found:
            nz = [dec(x) for x in T if any(x)]
            # columns: the line of the nonzero component; rows: (gamma:delta)
            cols = set()
            rows = set()
            for a, b in nz:
                u = a if any(a) else b
                # normalize u: first nonzero coordinate 1
                i = next(k for k in range(m) if u[k])
                inv = pow(u[i], p - 2, p)
                cols.add(vec_scale(inv, u, p))
                ua = vec_scale(inv, u, p)
                # gamma, delta with a = gamma u_n, b = delta u_n
                gamma = next(((a[k] * pow(ua[k], p - 2, p)) % p for k in range(m) if ua[k]), 0)
                delta = next(((b[k] * pow(ua[k], p - 2, p)) % p for k in range(m) if ua[k]), 0)
                j = 0 if gamma else 1
                c0 = (gamma, delta)[j]
                invc = pow(c0, p - 2, p)
                rows.add(((gamma * invc) % p, (delta * invc) % p))
            check(len(cols) == 1 or len(rows) == 1,
                  f"B: rank-one space neither column- nor row-type (q={p}, m={m})")
        print(f"B  q={p} m={m}: {len(found)} nonzero rank<=1 subspaces, all of type "
              f"F^2 (x) u or v (x) U")


# ---------------------------------------------------------------- part C

def part_C():
    for p, m in [(2, 2), (2, 3), (3, 2), (3, 3), (5, 2)]:
        # vectors of U = F_p^m encoded as integers 0 .. p^m - 1
        N = p ** m
        vecs = all_vectors(p, m)
        idx = {v: i for i, v in enumerate(vecs)}
        add = [[idx[vec_add(vecs[i], vecs[j], p)] for j in range(N)] for i in range(N)]
        scl = [[idx[vec_scale(c, vecs[i], p)] for i in range(N)] for c in range(p)]
        P1 = [(1, b) for b in range(p)] + [(0, 1)]
        W = [w for w in itertools.product(range(p), repeat=2) if any(w)]
        lines = [w for w in W if w[0] == 1 or w == (0, 1)]
        pencil_sets = {}
        for s in range(1, N):
            pencil_sets[frozenset((scl[l][s], scl[mu][s]) for l in range(p) for mu in range(p))] = s
        n_ii = 0
        for a1, b1, a2, b2 in itertools.product(range(N), repeat=4):
            imgs = {}
            for l, mu in itertools.product(range(p), repeat=2):
                imgs[(l, mu)] = (add[scl[l][a1]][scl[mu][a2]], add[scl[l][b1]][scl[mu][b2]])

            def killed(ab, pt):
                return add[scl[pt[0]][ab[0]]][scl[pt[1]][ab[1]]] == 0
            covered = all(any(killed(imgs[w], pt) for pt in P1) for w in W)
            no_place_contains = all(not all(killed(imgs[w], pt) for w in W) for pt in P1)
            cond_i = covered and no_place_contains
            injective = all(imgs[w] != (0, 0) for w in W)
            cond_ii = injective and frozenset(imgs.values()) in pencil_sets
            check(cond_i == cond_ii, f"C: (i) != (ii) for q={p}, m={m}")
            if cond_ii:
                n_ii += 1
                for w in lines:
                    check(sum(killed(imgs[w], pt) for pt in P1) == 1,
                          "C: a line in two places of the pencil")
                for pt in P1:
                    check(sum(killed(imgs[w], pt) for w in lines) == 1,
                          "C: a place of the pencil with two lines")
        print(f"C  q={p} m={m}: (i) <=> (ii) on all {N ** 4} maps, {n_ii} pencil maps")


# ---------------------------------------------------------------- part D

def find_irreducible(p, k):
    """Monic irreducible polynomial of degree k over F_p (k <= 3: no roots)."""
    for coeffs in itertools.product(range(p), repeat=k):
        poly = list(coeffs) + [1]  # poly[i] = coefficient of x^i
        if k == 1 or all(sum(poly[i] * pow(x, i, p) for i in range(k + 1)) % p for x in range(p)):
            return poly
    raise ValueError


def gf_mul(a, b, mod, p):
    k = len(mod) - 1
    prod = [0] * (2 * k - 1) if k > 1 else [0]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            prod[i + j] = (prod[i + j] + x * y) % p
    for deg in range(len(prod) - 1, k - 1, -1):
        c = prod[deg]
        if c:
            for i in range(k + 1):
                prod[deg - k + i] = (prod[deg - k + i] - c * mod[i]) % p
    return tuple(prod[:k])


def gf_pow(a, e, mod, p):
    k = len(mod) - 1
    r = tuple([1] + [0] * (k - 1))
    while e:
        if e & 1:
            r = gf_mul(r, a, mod, p)
        a = gf_mul(a, a, mod, p)
        e >>= 1
    return r


def part_D():
    for p in [3, 5, 7]:
        for k in [1, 2, 3]:
            mod = find_irreducible(p, k)
            field = list(itertools.product(range(p), repeat=k))
            zero = tuple([0] * k)
            windows = [field]
            if k == 3:
                # a two-dimensional window of constants: span(1, x)
                one = tuple([1, 0, 0])
                x = tuple([0, 1, 0])
                windows.append(sorted(span([one, x], p, k)))
            for W in windows:
                dimW = dim_of(W, p)
                places = {}
                for f in W:
                    if f == zero:
                        continue
                    a = gf_pow(f, p - 1, mod, p)
                    places.setdefault(a, None)
                for a in places:
                    # X_a cap W = {g in W : g^p = a g}
                    places[a] = [g for g in W
                                 if gf_pow(g, p, mod, p) == gf_mul(a, g, mod, p)]
                nlines = (p ** dimW - 1) // (p - 1)
                check(len(places) == nlines, f"D: p={p} k={k}: places != lines")
                for a, X in places.items():
                    check(len(X) == p, f"D: p={p} k={k}: W cap X_a not a line")
                    f = next(g for g in X if g != zero)
                    line = {vec_scale(c, f, p) for c in range(p)}
                    check(set(X) == line, f"D: p={p} k={k}: W cap X_a != F_p f")
                moment = sum(len(X) - 1 for X in places.values())
                check(moment == p ** dimW - 1, f"D: p={p} k={k}: first moment")
                # places of distinct lines are distinct (bijection lines <-> places)
                check(sum(len(X) - 1 for X in places.values()) == len(W) - 1,
                      f"D: p={p} k={k}: not a partition")
                print(f"D  p={p} window of constants of dim {dimW} in the field with {p ** k} elements: "
                      f"{len(places)} places, one per line, first moment {moment} = |W| - 1")


# ---------------------------------------------------------------- part E

def part_E():
    # Z-lattice of (2, 1 + sqrt(-5)) in the basis 1, sqrt(-5): generators as Z-vectors
    gens = [(2, 0), (0, 2), (1, 1), (-5, 1)]  # 2, 2 sqrt(-5), 1 + sqrt(-5), (1+sqrt(-5)) sqrt(-5)
    import math
    dets = {abs(a[0] * b[1] - a[1] * b[0]) for a, b in itertools.combinations(gens, 2)}
    dets.discard(0)
    index = 0
    for dd in dets:
        index = math.gcd(index, dd)
    check(index == 2, "E: index of (2, 1 + sqrt(-5)) is not 2")
    check(all(a * a + 5 * b * b != 2 for a in range(-2, 3) for b in range(-1, 2)),
          "E: 2 is a norm")
    print("E  (2, 1 + sqrt(-5)) has index 2 in Z[sqrt(-5)]; a^2 + 5 b^2 = 2 has no solution")


def main():
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()
    if FAIL:
        print("FAILURES:")
        for f in FAIL[:20]:
            print("  ", f)
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
