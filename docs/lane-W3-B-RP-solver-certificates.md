# Exact certificates for the 22 open L4 inputs in R_P (lane W3-B)

Lane W3-B-RP-solver, mode FALSIFY, reported 2 November 2026. Evidence status: finite
exact certificates, each verified by the independent checker (definitions of the audited
L4 checker run verbatim, memo cache disabled for memory); the two search lemmas below
are self-audited only and are NOT needed for certificate validity. Scope: R_P with p = 2,
P = [[2,1],[1,1]]; finitely many inputs; no theorem for R_P in general.

## Result

For each of the 22 triples (d, a, B) left open by the L4 grid (11 undecided and 11
heuristic-only), there are H in R_P, U, V in F_2[Gfull] and s in F_2[Lambda] \ 0 with
dU + (B + Ha)dV = s exactly, hence 1 = d(U s^-1) + (B + Ha)d(V s^-1) in R_P. The
independent checker returned PASS on all 22 (`checker_batch1.txt` .. `checker_batch4b.txt`,
23 PASS lines: the 22 inputs plus one extra certificate for d = w+1, a = u+1, B = 0). A certificate for one H excludes any all-H
obstruction at that input; no counterexample was found.

| # | d | a | B | H | c | \|U\| | \|V\| | \|s\| |
|---|---|---|---|---|---|---|---|---|
|0|(u+1)(z+1)+w|u+1|0|mu1|182|1985448|1351982|8018|
|1|(u+1)(z+1)+w|u+1|u|mu1|182|3295150|2231508|12854|
|2|(u+1)(z+1)+w|w+1|0|1|141|100876|59736|444|
|3|(u+1)(z+1)+w|w+1|u|1|110|120460|54604|564|
|4|mu1+u+zw|u+1|0|mu1|24|2900|1846|106|
|5|mu1+u+zw|u+1|u|mu1|24|11492|6868|378|
|6|mu1+u+zw|w+1|0|mu1|122|807052|479922|4278|
|7|mu1+u+zw|w+1|u|mu1|165|6918468|3362984|21010|
|8|1+u+w|u+1|0|1+z|208|3887960|2256990|11576|
|9|1+u+w|u+1|u|z|208|3669588|2256990|11576|
|10|1+z+w|w+1|u|mu1+u|158|4153460|2146526|14416|
|11|w+1|u+1|u|mu1+z|70|88698|37910|594|
|12|w+1|w+1|u|mu1+z|16|1310|314|36|
|13|1+u+w|w+1|0|mu1|30|7460|4554|204|
|14|1+u+w|w+1|u|mu1|30|42914|20676|698|
|15|1+z+w|u+1|0|mu1|123|606418|403320|3542|
|16|1+z+w|u+1|u|mu1|123|1202422|793776|6972|
|17|1+z+w|w+1|0|mu1|4|24|16|12|
|18|1+u+v|w+1|0|mu1+z^2|110|604052|195876|1306|
|19|1+u+v|w+1|u|mu1+z^2|110|747010|195876|1306|
|20|u+1|w+1|0|mu1·z+z^2|71|358|104|16|
|21|u+1|w+1|u|mu1·z+z^2|83|434|112|16|

Rows 20-21 escape the point-module obstruction (FA-14) with H = mu1·z + z^2, as Lemma 4.1
of the L4 note predicted.

## Artifacts and reproduction

`research/lane_W3_B_RP_solver_certificates/`: solver (`certify.py`, `exact.py`, `system.py`,
`gf.py`, `rp.py`, `inputs.py`, `summarize.py`), independent checker `check_certs.py`,
group-law cross-check `xcheck_law.py`, the checker outputs, and `cert-manifest.txt` with
the sha256 of all 23 certificate files (1.2 GB in total; the extra one is d = w+1, a = u+1, B = 0). The seven smallest certificates
(rows 12, 13, 17, 20, 21, 4, 5) are committed under `certs/` and re-verified
(`python3 -I check_certs.py certs/*.json`: PASS 7/7). The remaining 16 are not committed
(size); they are regenerated with
`python3 certify.py 'd' 'a' 'B' 'H' '((n0,n1),(x0,x1),(l0,l1))' [psi|R|C]` and checked
against the manifest hashes.

## Search lemmas (self-audit only; not used for validity)

- Lemma 1 (d = w + t, t in T, char 2; the all-p version is Q_{k-1} = -Q_k·alpha^k(t), coefficients w-left, audited in [W16](lane-W16-RP-w-plus-t.md)): r ≡ w^{-L} Phi_L(r) mod dR with
  Phi_L(r) = sum_{k<=L} Q_k r'_{-k}, Q_L = 1, Q_{k-1} = Q_k·alpha^k(t); reduces S at d to a
  K-linear problem in T for V only.
- Lemma 2 (d = 1+u+v): membership in dR as the vanishing of (1+U)^B c_{n,l}(U, 1+U).
- Exact solver: random-point screen over GF(2^20) for an independent column set,
  rational reconstruction along lines and interpolation in mu2, exact F_2 verification.

## Heuristic patterns (bounded screens, not theorems)

Anchors involving z: central H with F_2 coefficients (1, z, 1+z) screen solvable in most
cells (two exact: rows 2-3). z-free anchors with F_2 coefficients (w+1, 1+u+v, u+1) need a
K \ F_2 coefficient and a z-term in H, consistent with the point-module obstruction.

## Cycle record

TASK / MODE / RESULT: W3-B-RP-solver / FALSIFY / no counterexample; exact certificates for all 22 open L4 inputs.
CLAIM AND SCOPE: the 22 listed (d, a, B) in R_P (p = 2, P = [[2,1],[1,1]]) satisfy S with the stated H.
EVIDENCE: independent checker PASS 22/22; manifest hashes; 7 certificates committed and re-verified.
FIRST GAP: finitely many inputs; S for general (d, a, B) in R_P unproved.
SURVIVING CONDITIONAL SUFFIX: for d = w + t, S reduces (Lemma 1, self-audited) to a K-linear problem in T with K central.
NON-CLAIMS: no theorem for R_P; screens heuristic; Lemmas 1-2 not independently reviewed.
LEDGER: FA-12 evidence updated.
NEXT DISTINCT ACTION: proof lane for d = w + t with central H via Lemma 1 (after independent review of Lemma 1).
