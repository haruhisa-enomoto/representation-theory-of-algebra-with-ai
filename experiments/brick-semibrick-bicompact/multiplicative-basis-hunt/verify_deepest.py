"""Verifier for the deepest example of the monomial scan through dimension 15.

Quiver: vertices 0,1,2; loops x at 1 and y, z at 2; arrows a: 0 -> 2, b: 1 -> 2.
Nonzero paths of length >= 2 (in order of traversal): xb, yy, zy, az, zyy, azy, azyy.  Dimension 15.
Checks: (1) every primitive weight of max-norm <= 4 is rigid (corank zero at a point, exact over F_p);
(2) the weight (-5,-1,2) has corank 1 at four independent random points in the engine;
(3) the QPA engine gives the same value at the engine's first point;
(4) the orbit form dim G - dim V at (-5,-1,2) is 7, so the dimension count does not explain the failure;
(5) the mutation closure from the projective chamber stops at open walls;
(6) the exact pencil certificate of certify.py in integer arithmetic: (-5,-1,2) is not rigid over any field.
python verify_deepest.py
"""
import sys
sys.path.insert(0, '.')
import qpa
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension
import engine, xcheck_qpa, certify

arrows = [(1, 1), (2, 2), (2, 2), (0, 2), (1, 2)]
paths = [(0, 4), (1, 1), (2, 1), (3, 2), (2, 1, 1), (3, 2, 1), (3, 2, 1, 1)]
A = engine.monomial_algebra(arrows, paths)
assert A.total_dim() == 15 and A.cartan() == [[1, 0, 0], [0, 2, 0], [4, 2, 6]]
bad = engine.box_failures(A, 4, stop=10)
assert bad == [], bad
print('all primitive weights of max-norm <= 4 are rigid:', len(engine.box_weights(3, 4)), 'weights, of which the mixed-sign ones were tested')
g = (-5, -1, 2)
c = [A.e(g, g)] + [engine.fresh_corank(A, g, 1000 + k) for k in range(3)]
assert c == [1, 1, 1, 1], c
print('corank at', g, 'at four points:', c, ' orbit form:', engine.orbit_form(A.cartan(), g))
assert engine.orbit_form(A.cartan(), g) == 7
field = qpa.Field.prime(engine.PR)
B, elem, zeroB = xcheck_qpa.qpa_opposite(arrows, paths, field)
f = xcheck_qpa.qpa_presentation(B, zeroB, elem, A, g, field)
q = two_term_shifted_hom_dimension(f, f)
assert q == 1, q
print('QPA two-term shifted Hom dimension at the same point:', q)
res = engine.close_fan(A, max_ch=400, norm_cap=30, K=12)
assert not res['closed']
print('mutation closure: chambers found', res['chambers'], 'reason', res['reason'], 'open walls', len(res['open_walls']))
cert = certify.certify(A, g, 7)
assert cert['ok'] and cert['method'] == 'pencil', cert
print('exact certificate:', {k: cert[k] for k in ('nt', 'c', 'degs', 'grid')})
print('VERIFIED')
