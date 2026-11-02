"""Cross-check rp.rmul against the group law of the independent checker (imported by path)."""
import sys, random, importlib.util
import rp
spec = importlib.util.spec_from_file_location('chk', '/home/user/generalized-stafford/research/lane_L4/check_rp_certificates_independent.py')
# The checker runs its main on import (reads argv); replicate its gm/mul by exec of the top part.
src = open('/home/user/generalized-stafford/research/lane_L4/check_rp_certificates_independent.py').read()
src = src.split("c=json.load(open(sys.argv[1]))")[0]
ns = {}; exec(src, ns)
random.seed(5)
names = ['u','v','z','w','wi','ui','zi','mu1','mu2i','vi']
def rnd():
    r = {}
    for _ in range(4):
        m = rp.gen('one')
        for _ in range(4): m = rp.rmul(m, rp.gen(random.choice(names)))
        r = rp.radd(r, m)
    return r
for _ in range(50):
    a, b = rnd(), rnd()
    assert rp.to_gfull(rp.rmul(a, b)) == ns['mul'](rp.to_gfull(a), rp.to_gfull(b))
print('law cross-check OK')
