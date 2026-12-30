# A complete cleaving cover proves ARC for the normal-curvature targets

Date: 2026-10-27T20:35:41+09:00
Agent: /root and /root/dg_realization.
Provenance: `/root` proposed independent root parameters and the
codimension-one small-fiber argument; `/root/dg_realization` constructed
the flat basis, localizations and complete reduction proof below.
Status: `proved/agent`, using the exact identified literature results.
Not independently audited or owner-checked.

## Statement

Let k be any field, c in k^times, and m>=2. The commutative Artinian
local algebra

    R_m(c)=k[x,y,z,t]/
       (x^2,y^2,xz,yz,t^2,tx,ty,xy-cz^m)             (1)

satisfies the Auslander--Reiten conjecture for every finite module.
Thus all the final commutative rings of [the normal-curvature construction](2026-10-27-203541-normal-curvature-and-comparison-cones.md) are excluded as
counterexample rings, although its aperiodic source resolutions and
comparison-cone boundary remain valid constructions.

The proof does not infer ARC of a special fiber from ARC of a generic
fiber. It constructs a complete Cohen--Macaulay local cover, proves
ARC at every one of its height-at-most-one primes, applies Kimura,
then descends along a regular sequence using completeness.

## 1. Literature inputs with exact scope

We use three previously recorded results.

1. **Codimension-one criterion.** Kaito Kimura, *Auslander--Reiten
   conjecture for normal rings*, arXiv:2304.03956v1. For a commutative
   Noetherian ring satisfying Serre's condition S_2, ARC holds if it
   holds at every prime of height at most one. The local source
   `references/items/arxiv/2304.03956v1/source/arxiv-source.tex`, lines
   440--446, states this as part (2) of the corollary on ARC over normal
   rings; lines 452--455 give its localization reduction. Normality
   is not assumed in this part of the corollary.
   https://arxiv.org/abs/2304.03956v1

2. **Regular-element ascent and complete descent.** Shinya Kumashiro,
   *The Auslander--Reiten conjecture for certain non-Gorenstein
   Cohen--Macaulay rings*, arXiv:1906.02669v3, Proposition 2.1.
   If a nonzerodivisor u belongs to the maximal ideal of a Noetherian
   local ring T, then ARC for T/uT implies ARC for T. Conversely,
   ARC for T implies ARC for T/uT if T is complete. The source
   `references/items/arxiv/1906.02669v3/source/arxiv-source.tex`, lines
   497--503, states precisely these two directions. It attributes
   the ingredients to Celikbas--Takahashi and Huneke--Leuschke.
   https://arxiv.org/abs/1906.02669v3

3. **Short Artinian rings.** Huneke--Sega--Vraciu, *Vanishing of Ext
   and Tor over some Cohen--Macaulay local rings*, Illinois J. Math.
   48 (2004), Theorem 4.1(1): a commutative Artinian local ring with
   radical cube zero satisfies ARC. The theorem has no field or
   Gorenstein hypothesis. Its exact source check is retained in
   [the short-coefficient source record](2026-10-27-151332-all-module-arc-over-graded-short-coefficients.md).
   The available arXiv source is 1409.1141v1, lines 1112--1119 for the
   theorem and 1225--1229 for part (1).
   https://arxiv.org/abs/1409.1141v1

We also use the established complete-intersection case of ARC for
the elementary rings K[w,t]/(w^h,t^2), h=1,2. Alternatively these
particular rings have radical cube zero, so input 3 alone covers
every Artinian fiber used below. Thus no separate complete-intersection
theorem is needed for this proof.

## 2. The independent-factor cover is finite free

Put d=m-1 and

    D=k[[a_1,...,a_d]],
    f(z)=z product_(j=1)^d (z-a_j).

Define the finite D-algebra

    S=D[x,y,z,t]/
       (x^2,y^2,xz,yz,t^2,tx,ty,xy-c f(z)).           (2)

The displayed relations imply zf=0 and tf=0. For example multiplying
xy-cf by z and using xz=0 gives zf=0, and multiplying by t and using
tx=0 gives tf=0. Consequently a candidate D-basis is

    1,z,...,z^m,x,y,t,tz,...,tz^(m-1).               (3)

It is an actual basis, so S is free of rank 2m+3 over D. Here is a
monic Groebner argument valid over the coefficient ring D. Order
x>y>t>z lexicographically, and use the displayed equations together
with zf and tf. Their leading monomials are

    x^2,y^2,xz,yz,t^2,tx,ty,xy,z^(m+1),tz^m.

The xy/xz and xy/yz overlaps give multiples of zf; the xy/tx and
xy/ty overlaps give multiples of tf. The xy/square overlaps vanish
using xz,yz. The common overlap of zf and tf is the identity
t(zf)-z(tf)=0. All overlaps of either monic polynomial with a
remaining quadratic monomial reduce by that same quadratic monomial;
the others are monomial overlaps. Thus every S-polynomial reduces
to zero. All leading coefficients are units, so the standard
monomials form a free basis over D, precisely (3).

Taking only one nonzero root parameter gives a flat one-parameter
cleaving family of this same constant length. The complete independent-factor
family is used for the codimension argument.

The special fiber S/(a_1,...,a_d)S is (1), which is local with
residue field k. Since D is complete and S is finite over D, S is
complete for the parameter-adic topology. It has a unique maximal
ideal, because its special fiber does. Its maximal-ideal and
parameter-adic topologies agree, as the special-fiber radical is
nilpotent. Hence S is a complete Noetherian local ring.

Freeness makes a_1,...,a_d a regular sequence on S. Since S is finite
over the dimension-d ring D, its dimension is d; it is therefore
Cohen--Macaulay and satisfies S_2. These assertions also hold for
its localizations.

## 3. Heights reduce to heights in the parameter ring

Let P be a prime of S and q=P intersect D. Then

    height P = height q.                            (4)

For a direct argument, the local map D_q -> S_P is flat. A regular
system of parameters of the regular local ring D_q stays a regular
sequence on S_P. Its quotient is a localization of the finite
algebra S tensor_D kappa(q), hence is zero-dimensional. Thus that
sequence is also a system of parameters of S_P, proving (4).
In particular every height-at-most-one localization of S lies over
either q=0 or a height-one prime of D.

## 4. The only codimension-one collisions are double collisions

Let K=kappa(q), and denote the images of the a_j in K by alpha_j.
The fiber of (2) is

    S_K=K[x,y,z,t]/
      (x^2,y^2,xz,yz,t^2,tx,ty,
       xy-c z product_j(z-alpha_j)).                 (5)

If q=0, the alpha_j are nonzero and pairwise distinct. If height q=1,
the following are the only possible departures from that situation:

* precisely one alpha_i is zero, when q=(a_i);
* precisely one pair alpha_i,alpha_j coincide and are nonzero,
  when q=(a_i-a_j).

Indeed each a_i and each a_i-a_j generates a height-one prime of
the formal power-series ring D. Distinct entries in this list are
nonassociate. A height-one prime containing one of them equals that
principal prime and cannot contain another. This argument works
over every field. A prime not in the list gives no collisions.

The equation zf=0 shows that all maximal ideals of the finite
K-algebra (5) are indexed by z=0 and the distinct nonzero roots
alpha_j; x,y,t are nilpotent. We describe each resulting local
Artinian factor.

At z=0, the multiplicity h of zero in f is either one or two. Write
f=z^h u(z), where u(0)!=0. Since zf=0 gives z^(h+1)=0 locally,
the product z^h u(z) equals u(0)z^h. Similarly tf=0 gives tz^h=0.
The local factor is consequently

    K[x,y,z,t]/
      (x^2,y^2,xz,yz,t^2,tx,ty,xy-c u(0)z^h).        (6)

If h=1, eliminate z: it is
K[x,y,t]/(x^2,y^2,t^2,tx,ty), of length five.
If h=2, it has layers (1,4,2), of length seven.
Both have radical cube zero, independently of the nonzero scalar
c u(0) or the characteristic of K.

At a nonzero root alpha, z is a unit. Thus x=y=0 by xz=yz=0, and
the remaining relation is f=0 with t^2=0. Its local multiplicity
h is one or two, so, with w=z-alpha, this factor is

    K[w,t]/(w^h,t^2),   h=1 or 2.                   (7)

Again its radical cube is zero. This proves that every local
factor of every fiber over a prime q of height at most one satisfies
ARC by the short-ring theorem.

For reference, the generic fiber is the product of the length-five
ring in (6) with m-1 copies of K[t]/t^2. In particular S is not
being claimed reduced or generically a complete intersection. The
codimension-one argument uses ARC of these local factors, exactly
as Kimura permits.

## 5. Ascent, codimension-one passage, and complete descent

Take a prime P of S with height P<=1. If its contraction q is zero,
S_P itself is one of the generic-fiber local factors just described,
and satisfies ARC.

If q has height one, D_q is a discrete valuation ring. A uniformizer
pi is a nonzerodivisor on S_P, by flatness. The quotient

    S_P/pi S_P

is a local factor of (5), and satisfies ARC by Section 4. Apply the
ascent direction of Kumashiro's Proposition 2.1 to conclude ARC
for S_P. Completeness of S_P is not required for this direction.

We have now checked all primes of S of height at most one. Since
S is Cohen--Macaulay, Kimura's S_2 criterion proves ARC for S.
Finally S is complete and a_1,...,a_d is an S-regular sequence.
Repeatedly apply the complete-descent direction of Proposition 2.1.
Each successive quotient is still complete. This proves ARC for

    S/(a_1,...,a_d)S = R_m(c),

as claimed, for arbitrary k and nonzero c.

## 6. General regular-base criterion

The same argument gives the following reusable criterion, proposed by
/root. Let D be any complete regular local ring, let S be a commutative
finite flat local D-algebra, and assume that every local factor of
S tensor_D kappa(q) satisfies ARC for each prime q of D of height at
most one. Then S and its closed fiber S/m_D S satisfy ARC.

Indeed finite flatness makes S complete Cohen--Macaulay. The proof of
(4) applies to any regular local D, so every height-at-most-one
localization S_P lies over a prime of that same height in D. At height
zero it is a local factor of the generic fiber. At height one use a
D_q-uniformizer and regular-element ascent. Kimura then proves ARC
for S, and completeness permits descent through a regular system of
parameters of D. This proves the criterion, including mixed-characteristic
D. It places no bound on the lengths or embedding dimensions of the fibers.

For a one-dimensional base the hypothesis already includes the closed
fiber. Thus the criterion does not assert that an ARC generic fiber
alone implies an ARC special fiber. The independent-factor construction
is useful precisely because its low-codimension fibers involve only
simple root collisions, even when the closed fiber has much larger
Loewy length.

## Canonical implications

The normal-curvature source succeeds at preserving an aperiodic
complete parameter orbit, and its residual Tor comparisons remain
explicit. However no ordinary module over its unchanged final
type-two ring can refute ARC. The successful exclusion uses a
complete cover with short codimension-one fibers; it neither
requires that cover to be lci nor invokes generic-to-special
preservation of ARC.

The normal-curvature resolution formulas, simple residual Tor,
nonrigidity results, source-exact square, and single-cone obstruction
retain their precise scope. The general regular-base criterion is
conditional on all the specified low-codimension fibers. No conclusion
about arbitrary non-Gorenstein socle identifications or all smoothable
Artinian rings is asserted.
