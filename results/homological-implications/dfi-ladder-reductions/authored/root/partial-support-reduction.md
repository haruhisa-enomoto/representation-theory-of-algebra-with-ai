# Reduction of proper support to type A

Date: 2026-09-27. Constructing author: /root.
Status: proved/agent reduction with the type-A global-spectrum theorem as
an identified literature ingredient; not a solution of DFI Conjecture4.7.

Work over C and write R=C[[x,y]]/(y(x²+y^(n−2))), n≥4. Let M≠0 be
maximal Cohen–Macaulay and let P be its set of supported minimal primes.
Because M is torsion-free over the reduced one-dimensional ring R,
ann_R(M)=∩_(p∈P) p. Indeed one inclusion follows by localizing at each
supported minimal prime. For the other, an element of that intersection
annihilates M at all minimal primes, so its product with M is a finite-length
submodule of M and is zero since depth(M)=1.

Put R'=R/ann_R(M), the reduced union of the supported branches. Then
End_R(M)=End_(R')(M), and M is a maximal Cohen–Macaulay R'-module.
If P is proper, the possibilities are as follows.

For even n there are three smooth branches: y=0 and
x±i y^((n−2)/2)=0. One supported branch gives a regular power-series ring.
The pair of tangent branches gives the A_(n−3) curve
C[[x,y]]/(x²+y^(n−2)); either pair consisting of the transverse branch and
one tangent branch gives a node, type A1. The latter follows from the
invertible coordinate change u=y, v=x±i y^((n−2)/2), which turns their
product into uv.

For odd n there are two branches: the smooth transverse branch y=0 and
the irreducible A_(n−3) branch x²+y^(n−2)=0. Proper nonempty support
therefore gives either a regular ring or that type-A curve.

The type-A global-spectrum theorem in Doherty–Faber–Ingalls,
arXiv:1508.06287v2, source label Thm:specAn, implies in all these cases
that a finite global dimension of End_R(M) is at most3. For a regular
supported branch M is free over its discrete valuation ring, so the
endomorphism algebra has global dimension1.

Consequently the unresolved upper-bound part of their D_n Conjecture4.7
may be restricted to full-support M. At every minimal prime such M is
nonzero, so the generic factor-through-M argument used in the paper's
finite-length lemma applies. This supplies the missing support condition
without claiming it for unsupported target modules.
