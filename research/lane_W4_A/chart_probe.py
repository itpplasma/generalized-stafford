"""Chart-wise probe at anchor w-1 (p=2): search t_j (numerators in boxes) with
sum_j alpha^j(y) t_j a NONZERO element of C1 (z-degree 0) or of C2 (u,v-degree 0).
y = pi(class) : S-form uses y = alpha^{-1}(phi)-phi with phi = pi(B)+h a.
Exact over F_2; every reported element is re-multiplied and checked."""
import itertools, sys, time
from ring_rp import El, mono, gens
p = 2
G = gens(p); w, wi = G['w'], G['wi']
def alpha(t, j):
    r = t
    for _ in range(abs(j)):
        r = (w * r * wi) if j > 0 else (wi * r * w)
    return r
def in_chart(k, chart):
    return (k[4] == 0) if chart == 1 else (k[2] == 0 and k[3] == 0)
def solve(columns, chart):
    rin, rout = {}, {}
    for col in columns:
        for k in col.c:
            (rin if in_chart(k, chart) else rout).setdefault(k, None)
    rin = {k: i for i, k in enumerate(rin)}; nl = len(rin)
    rout = {k: nl + i for i, k in enumerate(rout)}
    basis = {}
    for j, col in enumerate(columns):
        vec = 0
        for k in col.c:
            vec |= 1 << (rin[k] if k in rin else rout[k])
        combo = 1 << j
        while vec:
            lb = vec.bit_length() - 1
            if lb in basis:
                bv, bc = basis[lb]; vec ^= bv; combo ^= bc
            else:
                basis[lb] = (vec, combo)
                if lb < nl:
                    return combo
                break
    return None
def run(y, chart, J, mr, xr, lr):
    orbit = [alpha(y, j) for j in range(-J, J + 1)]
    monos = [mono(p, m=(a, b), x=(c, d), l=l)
             for a, b in itertools.product(range(-mr, mr + 1), repeat=2)
             for c, d in itertools.product(range(-xr, xr + 1), repeat=2)
             for l in range(-lr, lr + 1)]
    cols = [o * M for o in orbit for M in monos]
    combo = solve(cols, chart)
    if combo is None:
        return None, len(cols)
    s = El({}, p)
    for i in range(len(cols)):
        if combo >> i & 1:
            s = s + cols[i]
    assert s.c and all(in_chart(k, chart) for k in s.c)
    return s, len(cols)
if __name__ == "__main__":
    a = eval(sys.argv[1], {}, dict(G)); B = eval(sys.argv[2], {}, dict(G)); h = eval(sys.argv[3], {}, dict(G))
    chart = int(sys.argv[4]); J, mr, xr, lr = map(int, sys.argv[5:9])
    phi = B + h * a
    y = alpha(phi, -1) - phi
    t0 = time.time()
    s, n = run(y, chart, J, mr, xr, lr)
    print(sys.argv[1:], "cols", n, ("FOUND |s|=%d s=%s" % (len(s.c), str(s)[:150])) if s else "none", f"{time.time()-t0:.1f}s")
