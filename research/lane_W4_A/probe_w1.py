"""T-level orbit-generation probe at anchor d = w-1 in R_P (p=2).
S at (w-1,a,B) with a in T  <=>  exists h in T and t_j in T with
sum_j alpha^j(m) t_j = s in K^x, m = alpha^{-1}(phi)-phi, phi = pi(B)+h a  (L4 Lemma 3.1).
Here we search numerators t_j in F_2[mu,u,z]-boxes; s must land in F_2[Lambda]\\0."""
import itertools, sys, time
from ring_rp import El, mono, gens, solve_lambda_target_gf2, is_lambda
p = 2
G = gens(p)
w, wi = G['w'], G['wi']
def alpha(t, j):
    r = t
    for _ in range(abs(j)):
        r = (w * r * wi) if j > 0 else (wi * r * w)
    return r
def parse(expr):
    env = dict(G)
    return eval(expr, {}, env)
def search(phi, J, mr, xr, lr):
    m = alpha(phi, -1) - phi
    orbit = {j: alpha(m, j) for j in range(-J, J + 1)}
    monos = [mono(p, m=(a, b), x=(c, d), l=l)
             for a, b in itertools.product(range(mr[0], mr[1] + 1), repeat=2)
             for c, d in itertools.product(range(xr[0], xr[1] + 1), repeat=2)
             for l in range(lr[0], lr[1] + 1)]
    cols, labels = [], []
    for j, mj in orbit.items():
        for M in monos:
            cols.append(mj * M); labels.append((j, M))
    combo = solve_lambda_target_gf2(cols)
    if combo is None:
        return None, len(cols)
    s = El({}, p)
    for i in range(len(cols)):
        if combo >> i & 1:
            s = s + cols[i]
    assert all(is_lambda(k) for k in s.c) and s.c
    return (combo, labels, s), len(cols)
if __name__ == "__main__":
    a = parse(sys.argv[1]); B = parse(sys.argv[2]); h = parse(sys.argv[3])
    J = int(sys.argv[4]); mrr = int(sys.argv[5]); xrr = int(sys.argv[6]); lrr = int(sys.argv[7])
    phi = B + h * a
    t0 = time.time()
    res, n = search(phi, J, (-mrr, mrr), (-xrr, xrr), (-lrr, lrr))
    print(sys.argv[1:], "cols", n, "FOUND" if res else "none", "s=" + (repr(res[2]) if res else ""), f"{time.time()-t0:.1f}s")
