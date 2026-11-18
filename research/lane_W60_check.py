"""Exact residue-curve and lattice calculations for the threefold example."""

from itertools import product
from math import gcd

from sympy import Poly, resultant, symbols
from sympy.ntheory.modular import crt


def translated_hyperbolas():
    x, y = symbols("x y")
    base = x*y-1
    for beta, gamma in product(range(1, 5), repeat=2):
        shifted = (x+beta)*(y+gamma)-1
        eliminated = Poly(resultant(base, shifted, y), x, modulus=5)
        expected = Poly(gamma*x*x+beta*gamma*x+beta, x, modulus=5)
        assert eliminated == expected
        assert expected.eval(0) != 0
    # This third shift misses the intersection of the first two.
    first = resultant(base, (x+1)*(y+1)-1, y)
    third = resultant(base, (x+1)*(y+2)-1, y)
    assert int(resultant(first, third, x)) % 5 != 0


def opposite_crossings():
    offsets = {(0, 0), (1, -2), (-3, 1)}
    differences = {(x-u, y-v) for x,y in offsets for u,v in offsets}
    double = {(x+u, y+v) for x,y in differences for u,v in differences}
    for nx, ny in [(1, 2), (3, -1), (2, 5)]:
        heights = {nx*x+ny*y for x,y in offsets}
        low, high = heights, {80+h for h in heights}
        upward = {b-a for b in high for a in low}
        downward = {a-b for b in high for a in low}
        assert {a+b for a in upward for b in downward} == {nx*x+ny*y for x,y in double}


def primitive_vectors():
    offsets = [(0, 0), (-2, 3), (1, 1), (4, -1)]
    primes = [11, 13, 17, 19]
    common = 1
    for p in primes:
        common *= p
    center = []
    for coordinate in range(2):
        residues = [(e[coordinate]*pow(2, -1, p)) % p for e,p in zip(offsets, primes)]
        center.append(int(crt(primes, residues)[0]))
    for scale in [3*common, 7*common, 12*common]:
        for e,p in zip(offsets, primes):
            x, y = 2*center[0]-2*scale-e[0], 2*center[1]-4*scale-e[1]
            factor = gcd(x, y)
            assert factor and factor % p == 0
            assert (x//factor)**2 + (y//factor)**2 <= (x*x+y*y)//(p*p)


if __name__ == "__main__":
    translated_hyperbolas()
    opposite_crossings()
    primitive_vectors()
    print("PASS: translated curves over F5, cancellation of opposite heights and simultaneous primitive-vector bounds")
