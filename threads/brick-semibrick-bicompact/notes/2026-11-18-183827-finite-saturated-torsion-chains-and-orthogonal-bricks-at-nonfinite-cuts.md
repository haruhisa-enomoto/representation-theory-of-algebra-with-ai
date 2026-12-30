# Finite saturated torsion chains and orthogonal bricks at nonfinite cuts

Date: 2026-11-18T18:38:27+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra over an algebraically closed
field. For torsion classes U⊆V in mod A, write E=V∩U^⊥. A saturated
chain here is a chain in the lattice of all torsion classes with a
cover at each step.

**Theorem.** If U and V are functorially finite and E contains no
infinite semibrick of one ordinary composition vector, there is a
finite saturated chain from U to V. All of its vertices are
functorially finite. If E contains no two distinct Hom-orthogonal
bricks, the entire interval is a finite chain, and E has only
finitely many bricks. Both conclusions hold in every rank.

**Consequence for a possible counterexample.** Suppose A is E-finite,
meaning that its two-term silting fan covers every integral weight.
At every non-functorially finite torsion class t, arbitrarily small
neighborhoods specified by finite torsion and torsion-free observations
contain infinitely many pairwise incomparable functorially finite torsion
classes. They also contain intervals whose brick labels include a
Hom-orthogonal pair B,D with B in t^⊥ and D in t. All proper quotients
of B belong to t and all proper submodules of D belong to t^⊥.
Pairs can be chosen with both lengths arbitrarily large.
The two bricks can be stabilized at one integral weight realizing
the prescribed strict torsion and torsion-free observations.

In particular, the torsion lattice of every brick-infinite algebra
over an algebraically closed field has an infinite antichain. Only
the last conclusion drops E-finiteness.

## A path of weights in a lower interval

First take U=0 and write K=V. There is a finite module N with
K={}^⊥N. Choose an integral weight u in the interior of the silting
chamber corresponding to K and a positive integral weight h on all
ordinary simples. If the rank is at least two, choose u off the
line spanned by h. Write T_η for the class whose nonzero quotients
all have strictly positive η-weight, and T̄_η for the version with
weak inequality. We have K=T_u=T̄_u. Every nonzero submodule of N
has strictly negative u-weight. Thus the cone spanned by u and −h
lies in the region of weights nonpositive on all submodules of N.
A missing integral point in this region would give infinitely many
common-vector bricks in K stable at one weight. They would be an
infinite semibrick. [The presentation-space proof of integral
coverage on this cone](2026-11-18-183353-arbitrary-targets-and-integral-weights-in-the-smaller-perpendicular-algebra.md#a-cone-with-integral-coverage).

In fact finitely many cones cover the whole real sector. Take a rigid
two-term complex P of class u and let Q be the projective stalk of
class h shifted by one. Then Hom(P,Q[1])=0. For each a,b≥0 the
integral class au−bh has a rigid representative. On the prescribed
terms of Pᵃ and Qᵇ, add contractible identity maps to its minimal
representative. In the full space of differentials the rigid orbit
is open. Restriction to the old source columns of Pᵃ is surjective
onto its differential space, in which the orbit of the differential
of Pᵃ is open. Choose a point of both open loci and change bases on
those columns and the target. The resulting rigid complex is an
extension of Qᵇ by Pᵃ. Proposition B on bisection now bounds the
indecomposable summands of such extensions by one finite list.
Consequently finitely many closed cones cover every rational point
and, by closure, every real point of the sector. [Bisection, including
the treatment of nonminimal terms](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md).

Consider η_λ=u−λh for λ≥0. At zero its torsion class is K, and for
large λ its torsion class is zero. At every λ>0, T̄_η is contained
in K, since u is positive on each nonzero quotient when η is
nonnegative there. On a compact segment between these endpoint
chambers each point lies in the relative interior of a face of a
cone in the finite cover. The two numerical torsion pairs are
constant on such a relative interior. There are therefore only
finitely many changes. [Asai, Theorem 3.11, source lines 348–360,
and the sign definitions at 1152–1185](https://arxiv.org/abs/1905.02180v2).

At a change λ the class just above λ is T_η and the class just
below λ is T̄_η. For a fixed module this follows by taking the
minimum of u[Z]/h[Z] over its nonzero quotient vectors. The list
of vectors is finite. The adjacent open segments already have
constant torsion classes, so the objectwise conclusion identifies
the entire classes on both sides. On an open segment the strict
and weak classes coincide: the quotient attaining equality would
put its module outside the weak class at every larger parameter.
Thus the path gives finitely many intervals [T_η,T̄_η], joined
end to end in order.

## Refining each change to covers

The interval [T_η,T̄_η] is isomorphic to the entire torsion lattice
of the semistable length category W_η. At our covered weight W_η
is equivalent to mod C for a finite-dimensional algebra C. When
η is in the relative interior of a nonzero presilting cone, C has
fewer simple classes than A. The choice of u ensures η_λ≠0 along
the path. A common-vector semibrick of C would give one of A
inside K because W_η embeds fully and exactly and vectors add on
its simple factors. [Asai–Pfeifer, wide interval theorem, source
lines 299–316 and 740–752](https://arxiv.org/abs/1905.01148v2),
[Asai, reduction and number of simples, source lines 2434–2467](https://arxiv.org/abs/1905.02180v2).

Induct on ambient rank for the lower-interval assertion. In rank
zero or one there are at most two torsion classes, since any
nonzero one contains an ordinary simple. In higher rank apply the
induction hypothesis to [0,mod C] at each change. Pull the finite
saturated chains back through the interval isomorphisms and
concatenate. Starting at zero, each successive cover is again
functorially finite by the torsion mutation theorem. [Demonet–Iyama–Jasso,
Theorem 1.3, source lines 506–527](https://arxiv.org/abs/1503.00285v6).

## General endpoints and totally ordered intervals

For functorially finite U, set F=U^⊥. The tilted heart H=F[1]*U
is equivalent to the module category of a finite-dimensional
algebra. Each torsion class V′ containing U gives the H-torsion
class J(V′) consisting of X[1] for X∈V′∩F. It is closed under
extensions. A quotient of X[1] in H is X′[1], and the cokernel of
X→X′ in mod A lies in U by the standard cohomology exact sequence.
Hence X′∈V′∩F. If V′=Fac G, every X∈V′∩F is a quotient of a
sum of G/t_U G with kernel in F. After shifting this remains a
quotient in H. Thus J(V′) is functorially finite whenever V′ is.
[Heart model and finite generation](2026-11-18-183353-arbitrary-targets-and-integral-weights-in-the-smaller-perpendicular-algebra.md#finitely-generated-torsion-classes-inside-k).

The map J identifies [U,V] with [0,J(V)]. Indeed V′ is generated
by U and V′∩F, by the U-torsion decomposition. Conversely, for
an H-torsion class Z⊆J(V), generate V′ by U and the modules X
with X[1]∈Z. For any heart object Y,
Hom_H(X[1],Y)=Hom_A(X,H⁻¹Y), with H⁻¹Y∈F. The vanishing on
these generators is the vanishing on V′ and on V′∩F: maps from
V′ to H⁻¹Y factor through the quotient by U-torsion. Consequently
Z and J(V′) have the same right perpendicular and are equal.
The shift and the bounded-heart class isomorphisms identify equal
ordinary vectors on these objects and preserve their Hom. Apply
the lower-interval result to J(V). Covers in [U,V] are covers in
the full lattice and the starting class U is functorially finite.

Two incomparable torsion subclasses K₁,K₂ of a torsion class K
yield a nonzero object of K₁∩K₂^⊥ by taking a torsion-free quotient
of an object of K₁ outside K₂. A minimum positive-dimensional
endomorphism image is a brick in this intersection. Interchanging
the indices gives another brick, orthogonal to the first in both
directions. Conversely a pair of orthogonal bricks generates
incomparable torsion classes. Apply this in H. With no such pair
in E the interval is totally ordered, so the finite saturated
chain exhausts it. Its bricks inject into the interval by sending
X∈E to U∨T(X). [Demonet–Iyama–Reading–Reiten–Thomas, interval
brick labelling, source lines 1434–1453](https://arxiv.org/abs/1711.01785v4).

## Crossing a non-functorially finite torsion class

For E-finite A, every compact or cocompact torsion class is functorially
finite, and A has finitely many bricks per ordinary vector. Fix a
non-functorially finite torsion class t, write f=t^⊥, and prescribe
finite modules X∈t and Y∈f. Finite lists can be replaced by their
sums. The functorially finite bounds L=T(X) and R={}^⊥Y satisfy
L⊊t⊊R. [Functorial finiteness of compact classes](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md#from-approximation-to-the-finite-test),
[brick-discreteness](2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md).

Take a finite saturated chain C₀=L⊊⋯⊊Cₘ=R. The vertex t cannot lie
on it. Write i for the first index with Cᵢ not contained in t and
j for the first with Cⱼ containing t. We have i<j, since a single
cover cannot contain t strictly between its endpoints. In particular
Cᵢ is incomparable with t.

Write B for the brick labelling Cᵢ₋₁⊊Cᵢ. We have Cᵢ=Cᵢ₋₁∨T(B), so
B lies outside t. Every proper quotient of B lies in Cᵢ₋₁: its
torsion-free quotient for this lower class would otherwise be a
nonzero module in Filt(B) of length smaller than B.
Hence all proper quotients of B lie in t; its t-torsion-free quotient
can only be B itself, and B∈f. Write D for the label of
Cⱼ₋₁⊊Cⱼ. A map from t to D is nonzero because Cⱼ₋₁=Cⱼ∩{}^⊥D
and Cⱼ₋₁ does not contain t. Every nonzero map from Cⱼ to D is
onto, so D∈t and every proper submodule of D lies in Cⱼ^⊥⊆f.
Now Hom(D,B)=0 by the torsion pair, and Hom(B,D)=0 by
B∈Cᵢ⊆Cⱼ₋₁. Both labels belong to R∩L^⊥. In particular
Hom(X,B⊕D)=0=Hom(B⊕D,Y). [Cover differences and the surjectivity
lemma, source lines 1434–1453 and 1479–1487](https://arxiv.org/abs/1711.01785v4).

Repeat with X enlarged by previous labels D and Y by previous labels
B. This produces pairwise distinct labels on each side. More generally
one can exclude all bricks of length at most m: there are finitely
many and for each such brick Z either tZ is nonzero or Z∈f. Add
each nonzero tZ to X and each remaining Z to Y. This proves the
simultaneous length assertion.

There is also one integral weight stabilizing B and D that is
strictly positive on every nonzero quotient of X and strictly
negative on every nonzero submodule of Y. Impose zero on [B],[D],
and impose strict negativity on their proper nonzero submodules,
on the nonzero submodules of Y, and on the negatives of the
nonzero quotient vectors of X. Failure of separation in the
quotient by the span of [B],[D] would give an integral equality
between sums of these module vectors. On the source side put
quotients of X and the appropriate positive copies of B,D; on
the target side put submodules of Y, proper submodules of B,D,
and the opposite copies of the two whole bricks. Hom from source
to target is zero by Hom(X,B⊕D)=Hom(B⊕D,Y)=Hom(X,Y)=0 and the
semibrick property. The common vector is nonzero because the
strict separation obstruction uses at least one nonzero class.
This contradicts the equal-class criterion for E-finite A. Thus
strict rational separation gives the asserted weight, and the
fan covers it. If a nonzero observation was prescribed the weight
is nonzero. It belongs to a cone of codimension at least two,
since its semistable category has the two distinct simples B,D.
In rank three it lies on a fan ray.

For any previously chosen vertex C incomparable with t, enlarge X
by an object of t outside C. Enlarge Y by the nonzero f-quotient
of an object of C outside t. The new lower bound is outside ↓C
and the new upper bound is outside ↑C. Every vertex between the
new bounds is therefore incomparable with C. Repeating the
construction gives an infinite antichain of functorially finite
vertices in the original observation neighborhood.

Finally, for an arbitrary brick-infinite A, an infinite common-vector
semibrick itself gives an infinite antichain by generating one
torsion class from each member. In the remaining case A is E-finite,
since a missing integral weight yields such a semibrick. A
non-functorially finite torsion class exists by Demonet–Iyama–Jasso.
Apply the preceding construction. Thus finite order width of the
torsion lattice implies brick-finiteness in every rank. The abstract
[compact and cocompact infinite polygon](2026-09-08-101930-compact-cocompact-infinite-polygon.md)
is excluded by the saturated-chain condition in its internal intervals.
An infinite antichain of torsion classes, or pairs with both lengths
unbounded, still leaves open the production of one finite semibrick
with dependent composition vectors.
