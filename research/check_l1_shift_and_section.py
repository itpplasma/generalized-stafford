#!/usr/bin/env python3
"""L1 exact finite controls (not universal proofs).

Reuses the exact GF(2^24) skew-Laurent arithmetic of the repository checker
research/check_finite_centre_activation.py (imported read-only by path).

A. The q=2 frozen pair (f,g) of finite-centre-dimension-width Theorem 3 /
   activation-obstructions Section 1 fails in every F_2 direction.  The
   annihilator-shift Z (Z d L in dR) repairs it with the SAME Q:
   dR+(f+g+Z)dR = R, with an explicit certificate 1 = dU + (f+g+Z)dV.
B. Section-central obstruction O1: valid auxiliary data where lambda=1 works,
   and c in Id(dR) cap Id(Q) inducing the identity on R/Q, with the germ of
   (f+cg)d epic in R/Q, yet dR+(f+cg)dR != R (certified by an R-linear
   coordinate functional M -> S killing it and not the generator).
Run: python3 check_l1_shift_and_section.py [path-to-repo]
"""
import importlib.util, sys, json
from pathlib import Path

repo = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/home/user/generalized-stafford')
spec = importlib.util.spec_from_file_location('fca', repo / 'research' / 'check_finite_centre_activation.py')
fca = importlib.util.module_from_spec(spec); sys.modules["fca"] = fca; spec.loader.exec_module(fca)
add, mul, vecact, act = fca.add, fca.mul, fca.vecact, fca.act
COUNT = {}
def check(name, cond):
    if not cond: raise AssertionError(name)
    COUNT[name] = COUNT.get(name, 0) + 1

field = fca.find_field(24); m = 3
check('irreducible', field.irreducible())
eta = fca.subfield_basis(field, m)          # F_2-basis of F_8: cyclic vector of S^3
vv = fca.subfield_basis(field, 2)           # F_2-basis of F_4: killed by T=t^2-1
d = {m: 1, 0: 1}; T = {2: 1, 0: 1}; L = mul(T, d, field)
cols_d = [act(1 << j, d, field) for j in range(field.m)]
cols_L = [act(1 << j, L, field) for j in range(field.m)]
w = fca.binary_preimage(cols_L, 1, field.m)
Moore = [[field.frob(a, -j) for j in range(m)] for a in eta]
check('Moore_invertible', fca.eliminate(Moore, field) == m)
rank = lambda vec: len(fca.binary_basis(vec))
rem = lambda p: fca.principal_remainder(p, m)
one = {0: 1}

def source(target):            # f with eta*f*d = target
    pre = [fca.binary_preimage(cols_d, a, field.m) for a in target]
    co = fca.eliminate(Moore, field, pre)
    f = {j: c for j, c in enumerate(co) if c}
    check('source_reconstruction', vecact(eta, mul(f, d, field), field) == target)
    return f

def ring_elt(target):          # c with eta*c = target
    co = fca.eliminate(Moore, field, target)
    c = {j: x for j, x in enumerate(co) if x}
    check('element_reconstruction', vecact(eta, c, field) == target)
    return c

def certificate(src):          # 1 = dU + src d V when eta*src*d has independent coords
    y = vecact(eta, mul(src, d, field), field)
    A = [[field.frob(a, -j) for j in range(m)] for a in y]
    co = fca.eliminate(A, field, eta)
    V = {j: x for j, x in enumerate(co) if x}
    check('recovery_V', vecact(y, V, field) == eta)
    rhs = add(one, mul(mul(src, d, field), V, field))
    U = fca.divide_by_t_power_minus_one(rhs, m)
    check('certificate_identity', add(mul(d, U, field), mul(mul(src, d, field), V, field)) == one)
    return U, V

# ---------- A. shift repair of the frozen q=2 pair ----------
v = vv + [0]; u = [vv[0], 0, w]
f, g = source(v), source(u)
check('fdL_in_dR', rem(mul(mul(f, d, field), L, field)) == {})
check('gdL_is_last_unit_vector', vecact(eta, mul(mul(g, d, field), L, field), field) == [0, 0, 1])
for A_, B_ in ((1, 0), (0, 1), (1, 1)):
    cand = add(f if A_ else {}, g if B_ else {})
    check('frozen_plane_direction_bad', rank(vecact(eta, mul(cand, d, field), field)) < m)
wt = [vv[0], 0, 0]                                   # minus the L-killed part of u (char 2)
check('shift_killed_by_L', vecact(wt, L, field) == [0, 0, 0])
Z = source(wt)
check('ZdL_in_dR', rem(mul(mul(Z, d, field), L, field)) == {})
fp = add(f, g, Z)
check('Q_inside_new_ideal', rem(add(mul(mul(fp, d, field), L, field), mul(mul(g, d, field), L, field))) == {})
y = vecact(eta, mul(fp, d, field), field)
check('shift_germ_value', y == [vv[0], vv[1], w])
check('shift_generates', rank(y) == m)
U, V = certificate(fp)
check('negative_control_wrong_order', add(mul(d, U, field), mul(mul(d, fp, field), V, field)) != one)

# ---------- B. section-central obstruction O1 ----------
v1 = [vv[0], vv[1], 0]; u1 = [0, 0, w]
f1, g1 = source(v1), source(u1)
check('O1_fdT_in_dR', rem(mul(mul(f1, d, field), T, field)) == {})
check('O1_gdL_last_unit', vecact(eta, mul(mul(g1, d, field), L, field), field) == [0, 0, 1])
check('O1_lambda1_works', rank(vecact(eta, mul(add(f1, g1), d, field), field)) == m)
certificate(add(f1, g1))
c = ring_elt([eta[0], eta[1], 0])                    # phi_c = projection killing coordinate 3
check('O1_c_in_idealizer_dR', vecact(eta, mul(c, d, field), field) == [0, 0, 0])
check('O1_c_identity_on_R_mod_Q', [a ^ b for a, b in zip(vecact(eta, c, field), eta)][:2] == [0, 0])
check('O1_cQ_in_dR', rem(mul(c, mul(mul(g1, d, field), L, field), field)) == {})
yc = vecact(eta, mul(add(f1, mul(c, g1, field)), d, field), field)
check('O1_germ_value', yc == [vv[0], vv[1], 0])
check('O1_germ_epic_in_R_mod_Q', rank(yc[:2]) == 2)
# properness certificate: the R-linear functional pr_3: S^3 -> S kills eta*(f1+c g1)*d*R and eta*d*R,
# but pr_3(eta) = eta[2] != 0, so 1 is not in dR + (f1+c g1)dR.
check('O1_failure_certificate', yc[2] == 0 and eta[2] != 0)
print(json.dumps({'status': 'passed', 'assertions': sum(COUNT.values()), 'checks': COUNT}, indent=1))
