# Jørgensen–Şega pairings and the exceptional exponential fibre

Date: 2026-09-09T04:52:18+09:00
Agent: /root/boundedness_construction; canonical integration by /root
Status: proved/agent
Provenance: /root/boundedness_construction proposed and proved the source
family argument; /root checked the complete proof and the load-bearing
primary presentation, complete resolution and source identifications.
/root/gsc_n2 independently checked the complete argument and both primary
sources, including the field scope and the exponential special fibre.

## Outcome and scope

The standard Jørgensen–Şega modules over their 12-dimensional Gorenstein
algebra and their 14-dimensional Gorenstein algebra do not give a
higher-rank finite Euler pairing. This includes the distinguished
14-dimensional module with exponentially growing Betti numbers: it is a
special fibre of a family whose generic member has a constant-rank free
resolution.

For each specified source K over its symmetric algebra A, and every finite
target Y with Ext_A^n(K,Y)=0 for n sufficiently large, the result is

    χ_A(K,Y) = dim_k K · dim_k Y / dim_k A.                 (1)

This does not classify every module over either algebra. In particular it
does not establish (1) for arbitrary sources, or for arbitrary bounded
complexes with cancellation between the Ext tails of their cohomology.
No classical conjecture is resolved.

The coefficient fields below may be any fields containing an element α of
infinite multiplicative order, as in the cited sources. Taking k=C and α=2
is a concrete instance.

## 1. Euler constancy in an irreducible family

The following lemma is /root's irreducible-family extension of the Euler
lemma, proved in the [short-local pairing note](2026-09-09-045218-short-local-euler-pairings-and-arbitrary-triangular-semibricks.md), section 1.
Its use here has been independently checked.

Let A be finite-dimensional, T an integral variety, and let K_t and Y_t be
families of finite A-modules whose underlying vector spaces have fixed
dimensions and whose action matrices are regular on T. If two fibres have
eventually vanishing Ext, their finite Euler characteristics agree.

Indeed, the ordinary bar resolution of K_t has terms

    K_t ⊗_k A^(⊗n) ⊗_k A,

which are free right A-modules of fixed finite ranks. Applying Hom_A(-,Y_t)
gives terms C^n of fixed dimensions c_n, with differential matrices regular
on T. Write r_n(t) for their ranks. At a fibre where Ext^(N+1)=0,

    r_N(t)+r_(N+1)(t)=c_(N+1).

The two generic ranks are at least the two special ranks, while their sum
is at most c_(N+1) everywhere because the differentials compose to zero.
Consequently both ranks at that fibre equal their generic ranks. At two
Ext-finite fibres choose N beyond both tails and use

    χ(t)=Σ_(n=0)^N (-1)^n c_n − (-1)^N r_N(t).

This also compares an Ext-finite special fibre with the generic fibre:
eventual vanishing at the special fibre implies eventual vanishing at the
generic fibre, degree by degree, with the same bound. No openness of the
entire Ext-finite locus, and no countable intersection of open sets, is
claimed. Vector-bundle families reduce to this statement on an open
trivialization around the chosen special fibre and the generic point.

## 2. A constant free tail with one geometric parameter

Suppose K has a free resolution P_n with P_n=A^b for all n≥r. Suppose the
differentials within this tail are obtained from a single matrix D(z)
over A[z,z^(-1)] by substituting z=cα^n, with c≠0 and α of infinite order;
shifting the index, replacing α by α^(-1), or transposing all matrices
does not change the argument. Let P_n=A^(β_n) for n<r.

For fixed Y, the Hom differentials in the tail are a fixed polynomial
matrix over k evaluated at cα^n. Such a matrix has one generic rank and
only finitely many exceptional nonzero parameters: take any nonzero
maximal minor attaining its generic rank. Hence the Hom ranks are
constant for all sufficiently large n. If the pair is Ext-finite,
eventual exactness forces that common rank to be b·dim Y/2. Telescoping
the finite Euler sum therefore gives

    χ_A(K,Y)=a_K dim Y,
    a_K=Σ_(n<r)(-1)^n β_n + (-1)^r b/2.                 (2)

For a Frobenius algebra, testing (2) against Y=A identifies
a_K=dim K/dim A, since Ext_A^>0(K,A)=0 and dim Hom_A(K,A)=dim K.

There is a useful generic-parameter version. Over F=k(ξ), a tail with
matrices D(cα^n ξ), where the target is obtained by scalar extension from
k, has exactly the same Hom rank at every n. This follows from the field
automorphisms ξ↦cα^nξ, and needs no deletion of exceptional parameters.
An Ext-finite generic fibre therefore also satisfies (2).

Finite free prefixes are important: syzygies and cosyzygies of the sources
below need not have constant Betti numbers from degree zero. Once a
resolution eventually reaches a tail of the displayed kind, (2) applies.

## 3. The 12-dimensional Jørgensen–Şega algebra

Source: David A. Jorgensen and Liana M. Şega, *Nonvanishing Cohomology and
Classes of Gorenstein rings*, arXiv:math/0306001v2.

Local primary TeX:
`references/items/arxiv/math-0306001v2/source/arxiv-source.tex`.

The algebra A=A_α is the commutative quotient of k[X1,...,X5] by

    αX1X3+X2X3, X1X4+X2X4,
    X3²+αX1X5−X2X5, X4²+X1X5−X2X5,
    X1², X2², X3X4, X3X5, X4X5, X5².

It is Gorenstein, has dimension 12, and Hilbert series 1+5t+5t²+t³
(source lines481–499). Put

    D_i = [[x1, α^i x3], [x4,x2]],       i∈Z,
    M = im D_0.

The source proves that the bi-infinite complex with differentials D_i,
its A-dual, and their reductions modulo x5 are exact
(lines541–623). Moreover dim M=dim M*=12 (lines630–633).
Every syzygy or cosyzygy of M or M* therefore has a rank-two free
resolution of the kind in Section2, possibly with a finite prefix. Thus
(1) holds for all of them against every Ext-finite target. It also holds
for finite direct sums of these modules and projectives, whenever the
whole pair is Ext-finite.

The quotient B=A/(x5) has dimension8 and radical cube zero, with Hilbert
series 1+4t+3t² (lines503–510). Its displayed modules L=M⊗_A B and L*
have dimension8 and constant rank-two complete resolutions
(lines558–599 and630–637), so χ_B(L,Y)=χ_B(L*,Y)=dim Y whenever defined.
The separate radical-cube-zero theorem of the parent agent now covers
all B-modules; it does not cover A, whose radical cube is nonzero.

The standard targets

    T_q=A/(x1−x2, x1−α^q x3, x1−x4, x5)

have dimension2. The source's Ext windows are in lines767–815. They do
not produce Euler variation: for q≥2 the only positive groups are in
degrees q−1 and q, both one-dimensional; they cancel. For q=1, Hom has
dimension3 and Ext¹ dimension1, again giving χ=2. These dimensions also
follow directly from the source's rank-one versus rank-two matrix
calculation in lines898–928.

## 4. The 14-dimensional algebra and its two distinguished sources

Source: David A. Jorgensen and Liana M. Şega, *Asymmetric complete
resolutions and vanishing of Ext over Gorenstein rings*,
arXiv:math/0510644v1.

Local primary TeX:
`references/items/arxiv/math-0510644v1/source/arxiv-source.tex`.

The commutative algebra R=R_α is k[T,U,V,X,Y,Z] modulo

    Z², UZ−TX−αUV, U², YZ+VY, UY,
    Y²−TX−(α−1)UV, XZ+αVX, UX, XY, X²−TX−TV,
    TZ+TY+αVX, TU, TY−VX+TV, T²+(α+1)UV−VY, V².

It is local Gorenstein, has dimension14, Hilbert series1+6t+6t²+t³,
and socle spanned by tvx (source lines469–507). Thus it is symmetric.

To avoid confusing a parameter with the algebra generator t, define

    D(c)=[[v,y],[c x,z]].

The source uses d_i=D(α^(1−i)) for i≤0, and

    d_1=[[v,y,0],[x,z,tv]].

It proves that

    ... → R³ --d_1→ R² --D(α)→ R² --D(α²)→ R² → ...

extends on the left to a complete resolution whose left ranks grow
exponentially and whose displayed right ranks equal2
(lines512–548). Each displayed D(α^n), n≥1, has rank14
(lines560–594).

Write

    M=coker D(α)^*,       Q=M*=ker D(α)=im d_1.

The equality for Q follows by dualizing the presentation of M; equality
with im d_1 is the exactness just cited. Both M and Q have dimension14.
The source explicitly identifies Q=M* in lines924–927. The positive
resolution of M has the constant-rank tail of Section2, so

    χ_R(M,Y)=dim Y                                      (3)

for every Ext-finite target Y. In contrast, Q has exponentially growing
Betti numbers. The next section proves the same formula for Q without
claiming that Q has a bounded resolution.

## 5. The exponential source is a special fibre of a bounded generic family

The defining relations imply the identity

    D(c)D(c/α)=0                                        (4)

for every parameter c. Entry by entry, the four products are
v²+(c/α)yx=0, vy+yz=0,
c xv+(c/α)zx=0, and cxy+z²=0.

Let ξ be transcendental over k and set F=k(ξ). The two matrices D(ξ)
and D(ξ/α) have the same rank over F, since rescaling ξ is a field
automorphism. By (4) that rank is at most14. The specialization D(α)
has rank14, so the generic rank is exactly14. In particular every
D(ξ/α^n) has rank14, and the generic complex with these differentials
is exact.

Let U be the rank-14 open subset of the parameter line. It contains
c=α. The kernels K_c=ker D(c), c∈U, form a rank-14 vector bundle with
R-action. After restricting to an open trivialization containing α,
this is an irreducible family of 14-dimensional R-modules, with

    K_α=Q.

Its generic fibre has the free resolution

    ... → R_F² --D(ξ/α³)→ R_F² --D(ξ/α²)→ R_F²
           --D(ξ/α)→ K_ξ → 0,                           (5)

where the final map is the corestriction to im D(ξ/α)=ker D(ξ).

Now fix any Y such that Ext_R^n(Q,Y)=0 for all n>N. Section1, applied
on U with constant target Y, shows that the generic pair (K_ξ,Y_F)
has the same eventual vanishing bound and the same finite Euler value.
Applying Hom to (5), every differential rank is the rank of one matrix
over F transformed by ξ↦ξ/α^n; the coefficients of Y remain in k.
Thus these ranks are equal in every degree. Exactness of the high Hom
tail forces their common rank to be dim Y, and telescoping yields

    χ_R(Q,Y)=χ_(R_F)(K_ξ,Y_F)=dim Y.                    (6)

This argument is valid even though special-fibre Betti numbers grow
exponentially. It uses a family of modules of constant dimension, not a
family of minimal resolutions of constant rank at the special fibre.

All syzygies and cosyzygies of Q satisfy (1) as well. For a short exact
sequence 0→K'→R^b→K→0 over the symmetric algebra R, eventual Ext
finiteness of either pair with Y implies that of the other, and

    χ(K',Y)+χ(K,Y)=b dim Y.

The corresponding module dimensions satisfy dim K'+dim K=14b. This
propagates (1) in both directions along the syzygy orbit. The same
applies to M. Finite direct sums of these specified sources and free
modules consequently have scalar Euler rows.

## 6. The original asymmetric pair and the construction consequence

The source's target is

    N=R/(t,u,v−x,y−x,z−x) ≅ k[x]/(x²).

It proves Ext_R^i(M,N)=0 and Ext_R^i(N,M)≠0 for every i>0
(lines830–853 and906–947). To compute the finite direction directly,
apply Hom to M's presentation. The first Hom differential is

    x [[1,1],[α,1]] : N²→N².

Its rank is2 because α≠1, so dim Hom_R(M,N)=4−2=2. Thus the finite
Euler value is precisely 14·2/14=2. The reverse Euler characteristic
is undefined; Ext-asymmetry is not an asymmetry between two finite
Euler values.

The source also proves that Q's first syzygy has nonzero Ext in every
positive degree against every length-two target (lines858–865 and
924–929). Hence the special-fibre theorem is not relying on a hidden
length-two Ext-finite example on the exponential side.

For NRS triangular induction over R or the 12-dimensional algebra,
the local first-Tor gate still applies. If Tor² sources are finite
direct sums of the specified modules, their syzygies/cosyzygies, and
projectives, then positive self-orthogonality forces all the necessary
Ext-finite pairings. Their Hom matrix is an outer product by (1), hence
has rank at most1. It cannot equal the full-rank NRS second-Ext matrix
for two or more colours. This conclusion permits arbitrary connecting
bimodules subject to the stated Tor²-source condition.

The remaining gap is not the known exponential source Q. An escape
over these old algebras needs a source outside the specified families
(or a different construction); no all-module Euler theorem for either
Gorenstein algebra has been proved here. Source novelty has not been
assessed, and the arguments above are not claimed to be unpublished.

## Canonical implications

The distinguished source with exponential Betti growth does not escape
the NRS scalar-pairing obstruction. Both specified Jørgensen–Şega
syzygy orbits remain excluded against arbitrary Ext-finite targets.
This is a consequence of the family mechanism in Boundedness claim 93,
not an all-module assertion for either algebra or a classical resolution.
