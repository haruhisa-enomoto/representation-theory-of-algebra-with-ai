# Actual negative ring deformations leave the JS Ext tail unchanged

Date: 2026-10-27 14:47:59 JST
Agent: `/root/structural_route` supplied
the residual conormal classes and the polynomial-minor argument;
`/root/canonical_engineering` constructed their modules and native
certificate and completed the tail calculation. New arguments are
`proved/agent`, with the stated native finite evidence; no independent
audit or owner check was undertaken.

## Three genuine ring/module deformations

Work over Q and fix alpha=2. Write G for the twelve-dimensional JS
algebra with variables u,v,w,z,t and the ten relations, in this order:

    r1=u^2, r2=v^2, r3=wz, r4=2uw+vw, r5=uz+vz,
    r6=w^2+2ut-vt, r7=z^2+ut-vt, r8=wt, r9=zt, r10=t^2.

Put D=Q[eps]/(eps^2). The following three maps leave r1,...,r5 fixed:

| Direction | Nonzero values f(r_i) |
|---|---|
| A | f(r6)=w |
| B | f(r7)=z |
| D0 | f(r7)=u-v; f(r8)=w; f(r10)=t |

The label D0 denotes a direction; D denotes the coefficient ring.
Structural_route's conormal calculation shows that these represent a
basis of the residual three-dimensional tangent quotient after its
remaining coordinate-translation gauge. The certificate for that
separate assertion is in [the conormal manifest](../../../results/commutative-auslander-reiten/js-residual-conormal.md); it
is not recomputed here.

For each direction define

    R_f=Q[u,v,w,z,t,eps]/(eps^2, r_i-eps*f(r_i): i=1,...,10),
    M_f=coker [[u,w],[z,v]] over R_f.                         (1)

These are actual commutative ring/module pairs. Native QPA verifies
that each R_f has dimension24 and Hilbert function `(1,6,10,6,1)`,
while M_f has dimension24, layers `(2,10,10,2)`, socle dimension2,
and multiplication by eps of rank12. Thus both the ring and module
are D-free, of ranks12 and12 respectively, and their fibers are G
and U=coker D(1).

For c in Q write D(c)=[[u,c*w],[z,v]]. Because the first five relations
are unchanged,

    D(c)*D(2c)=0                                             (2)

in every R_f. The complex with differentials D(2^(i-1)) is an exact
complete resolution of M_f: filter by eps and use the source exact
complete resolution in both associated graded pieces. The same
argument works for its dual. In particular the following Hom ranks
compute actual Ext, not homology of an unverified candidate complex.

## The native Hom calculation

The Hom differential is the D-linear map on M_f^2

    T_f(c):(h1,h2) -> (u*h1+z*h2, c*w*h1+v*h2).              (3)

On the underlying 48-dimensional Q-vector space, its matrix is affine
in c. The native outputs for each of the three directions are

    rank T_f(1)=15;
    rank T_f(c)=16 at c=0,2,3,...,17.                         (4)

The program also computes ranks at the resolution coefficients
1,2,4,8,16,32,64 and obtains `(15,16,16,16,16,16,16)`, giving
first six Ext dimensions `(17,16,16,16,16,16)`. The additional
coefficients in (4) are used for the following exact degree argument,
not as an unstructured extension of a finite window.

There are eighteen distinct coefficients in (4), namely 0,...,17.
Every 17-by-17 minor of the affine matrix T_f(c) is a polynomial in
c of degree at most17. All these minors vanish at those eighteen
points, so they vanish identically. Therefore

    rank_Q T_f(c)<=16 for every c in Q,                       (5)

and the same holds after any field extension of Q. The count eighteen
and the degree bound are essential: this is a polynomial identity
certificate, not extrapolation from a pattern.

Reduction modulo eps is the source Hom differential on U. Its rank
is eight except at c=1 and c=1/4, by the explicit top and middle rank
formulas in [the bounded-fiber calculation](2026-10-27-142129-bounded-fiber-extensions-and-isotypic-lifts.md). Each nonzero pivot modulo eps
gives two independent Q-directions in the lifted D-linear map.
Consequently (5) is an equality whenever c is outside {1,1/4}.
In particular

    rank_Q T_f(2^i)=16 for every i>=1.                       (6)

Equations (2), (4) and (6) prove, in all degrees, for each basis
direction,

    dim_Q Ext_(R_f)^1(M_f,M_f)=17,
    Ext_(R_f)^n(M_f,M_f) is D-free of rank8 for every n>=2.   (7)

For the freeness assertion, a D-linear matrix whose fiber rank is
eight and whose Q-rank is sixteen splits as eight identity entries
and zeros. Thus the successive high differentials have split image
of D-rank8 inside a free D-module of rank24. Their kernels have rank16,
and the quotient kernel/image is free of rank8.

## Every linear combination also has unchanged high Ext

This conclusion extends to every residual tangent combination over Q,
not merely the three displayed points. Here is the linearity argument
with its precise scope.

A D-linear matrix T=T0+eps*T1 has an induced first-order map

    ker T0 -> coker T0, [x] -> [T1*x].                       (8)

If T0 has rank r, then rank_Q T is 2r plus the rank of (8). This follows
by reducing T0 to an identity r-by-r block and using D-linear row and
column operations to remove the corresponding first-order entries.
The remaining block is eps times the map in (8).

For every c outside {1,1/4}, the map (8) is zero for each basis
direction by (6) and its polynomial proof. It is linear in the ring
deformation class and the corresponding first-order module lift.
One may fix the twelve lifted fiber basis words when making these
identifications; all eps coefficients then depend linearly on f,
since eps^2=0. Hence (8) is zero for every linear combination of A,B,D0.

The conormal construction supplies the flat ring deformation for each
such combination. Its first five relations remain fixed, so (2) and
the eps-filtration argument still give a D-free module M_f and its
complete resolution. Applying (8) yields

    Ext_(R_f)^n(M_f,M_f) is D-free of rank8 for all n>=2      (9)

for every such residual combination. Coordinate-translation gauges
give isomorphic pairs and do not change this conclusion. No constant
first-Ext dimension is asserted for arbitrary combinations.

The conclusion is specific to this negative tangent family at alpha=2
and to the unchanged lifted presentation D(1). It does not exclude
other module changes, higher coefficient extensions, other source
modules, or all commutative Artinian rings. These three genuine ring
directions change the pair but do not improve its high self-Ext tail.

## Reproducible native certificate

After the required preflight, `experiments/commutative-auslander-reiten/js_coupled_module_tangent.py` uses qpa-rust 0.2.1 over Q.
It constructs each ring and module natively, checks eps-freeness,
extracts its actions in an explicit eps-free basis, and computes all
the ranks in (4) and the indicated resolution coefficients. It uses
native QPA also for all rank and basis computations. The certificate
contains the parameter inputs, the three sets of module actions,
all sample ranks, and the degree bound used above.

The standalone program reads no source paper and imports no experiment.
Its `--verify PATH` mode reconstructs the three pairs and compares
every mathematical field, while treating the saved engine version as
provenance rather than a compatibility gate. Exact commands, hash and
replay outcomes are recorded in [the computation manifest](../../../results/commutative-auslander-reiten/js-coupled-module-tangent.md).

## Canonical implications

The three residual negative ring directions have actual flat module lifts,
but all their linear combinations retain the same positive Ext tail in
degrees at least two. The polynomial-minor step supplies all-degree evidence
from the certified finite ranks; it does not identify every higher-order
ring/module deformation with one of these first-order pairs.
