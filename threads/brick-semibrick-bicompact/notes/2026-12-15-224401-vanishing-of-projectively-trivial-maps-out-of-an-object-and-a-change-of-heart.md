# Vanishing of projectively trivial maps out of an object and a change of heart

Date: 2026-12-15T22:44:01+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Work over algebraically closed k with finite left modules. Use the
[minimum-rank hypotheses](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
on (B,K), the strictly separated non-functorially finite torsion
class t⊂K, f=t^⊥ and the heart h=f[1]*t. Assume B∈f and DB∈t.
Write tX and fX for the torsion submodule and the torsion-free
quotient. Write τ for Auslander–Reiten translation. The two ideals
of h are 𝒫 of projectively trivial maps and ℐ of injectively
trivial maps as in [Claim 103](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md).
A map in 𝒫 lifts through every epimorphism onto its target.

## Statement

For Y∈h put T=H⁰Y and V=fτT. For all X∈h,

    D 𝒫(Y,X) ≅ im( Hom(X,τT[1]) → Hom(X,V[1]) ) ⊆ ℐ(X,V[1]),       (1)

using derived Hom. For every m≥1 and morphism a in h,

    a 𝒫ᵐ = 0    ⇔    ℐᵐ a = 0,
    𝒫ᵐ⁺¹(Y,−)=0    ⇔    𝒫ᵐ(−,V[1])=0.                             (2)

In particular 𝒫(Y,−)=0 iff V=0. This is the source test, distinct
from the target test in Claim 103.

Suppose t is minimal among non-functorially finite torsion classes.
After changing the ordinary module category by a tilt one still
has a minimum-rank model at a minimal such cut, with the same h
and the regular and dual regular signs, satisfying

    0 ≠ tτT ≠ τT          for every nonzero T∈t.                    (3)

Here (3) uses the new module category. In it every nonzero T∈t
maps nontrivially to every sufficiently late lower tilting generator.
In particular every positive simple fails the stopping test of
[Claim 92](2026-12-12-194043-simultaneous-stopping-on-the-two-sides-of-the-interval-limit.md).
The tilt can change the dimension of the basic algebra. We do not
assert that dimension minimality or faithfulness of the long labels
passes through it.

## Maps out of an arbitrary object

We recall the lower tilting generators M_g from Claim 103. Use
integral points in full chambers tending in direction to the
strict separator θ from strictly below coordinatewise, after
rescaling. Their ordinary cokernels M_g are classical tilting,
belong to t, and have Hom(M_g,B)=0. The degree −1 cohomology
of the Nakayama image is N_g=τM_g. Every fixed X∈h receives
an epimorphism from a sum of M_g for all sufficiently late g.
These assertions use local integral coverage, strict signs on
B and DB, and the tilting sequence, as in the proof of Claim 103.
The opposite assertion uses the upper chambers. The lower
assertions hold as well in any minimum-rank model with the same
two signs, without requiring a further minimum of the dimension.

For any epimorphism Y'→Y in h with kernel in f[1], precomposition
identifies 𝒫(Y,X) with 𝒫(Y',X). Indeed every map in the latter
lifts through a cover by copies of M_g, and thus kills the kernel.
Its descended map still lifts through any epimorphism Z→X, by
first covering Z by copies of a sufficiently late generator.
Apply this to Y→T. Apply it also to L→T for L the minimal two-term
projective presentation of T. The degree −1 kernel of L is in f
as a submodule of a projective. Thus L belongs to h and the map
is an epimorphism with kernel as required.

We have νL≅τT[1] because Hom(T,B)=0. The pairing

    D Hom(L,X) ≅ Hom(X,τT[1])

annihilates precisely the projectively trivial maps on the left
when tested on the span of all composites on the right through
Z[1] with Z∈h. This is the pullback test for Ext¹ in the heart
and Nakayama duality. Every map Z→τT factors through tτT, by
ordinary cohomology and the torsion pair. Thus the span consists
of the maps factoring through (tτT)[1]. This proves (1). Every
map X→τT[1] gives an injectively trivial composite to V[1] since
Hom(Z,τT[2]) is dual to Hom(L,Z[−1])=0 for all Z∈h.
Taking X=B[1] shows that the right side in (1) has dimension |V|,
the k-dimension of V.

For m=1 in the first assertion of (2), if ℐa=0 then precomposition
with a kills all the spaces on the right of (1). Naturality in X
gives a𝒫=0. The opposite heart gives the converse, using
X↦(DX)[1], and the sign hypotheses are dual to each other.
For the induction, a𝒫ᵐ=0 iff ℐᵐ⁻¹ a 𝒫=0 by applying the previous
case to each product of a with a member of 𝒫. By the m=1 case
this is equivalent to ℐᵐ a=0.

For the second assertion of (2), applying (1) in the target variable
shows that 𝒫ᵐ⁺¹(Y,−)=0 iff precomposition by 𝒫ᵐ kills the images
in (1) for every X. This follows if 𝒫ᵐ(−,V[1])=0. Conversely any
map in 𝒫ᵐ to V[1] lifts in the same ideal through a cover by a
sum X of lower tilting generators. Indeed 𝒫 sends epimorphisms in
the target variable to surjections by the finite Hom argument
in Claim 103. Lift the last arrow of each composite. The cover
itself is in the image in (1), since Hom(X,(tτT)[2])=0 by
projective dimension at most one. The equivalence follows.

## The ordinary torsion class

Put

    O = { T∈t : τT∈t }.

For fixed T∈t we have

    Hom(T,M_g) ≅ Hom(τT,N_g) ≅ Hom(fτT,N_g)                       (4)

eventually. Indeed the stable and costable Hom in the translation
equivalence are ordinary Hom here since Hom(T,B)=0 and
Hom(DB,N_g)=0. The latter vanishes by injectivity of the
projective differential of M_g. The fixed tτT belongs to
Fac M_g eventually by the strict quotient tests. This gives
the second isomorphism. For nonzero V=fτT the dimension on the
right is −g[V]>0 eventually, by the ordinary presentation
identity, Hom(M_g,V)=0 and θ[V]<0. Thus O is precisely the class
in t with eventual vanishing on these targets. It is closed under
quotients and extensions and so is a torsion class.

We recall why the long labels generate the ordinary composition
lattice, including when the dimension of the model is not minimized.
In the starting model one can use the
[tail argument of Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
It uses the eventual embedding of each fixed negative label and
the eventual surjection onto each fixed positive label, on the
corresponding sides. For labels inside K these are the
[minimum-rank map tests](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md).
For a negative label outside K the
[exterior embedding argument](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md)
uses the strict cut and the minimum-rank hypotheses. Alternatively
in passing to the tilt below the old long labels themselves remain
labels, so integral generation follows just by changing bases.

For every nonzero T∈t we have tτT≠0. Otherwise τT∈f, so L has
injective differential by Hom(DB,τT)=0. Its class pairs to zero
with every sufficiently long label W by

    [L][W] = hom(T,W) − hom(W,τT).

Here hom counts k-dimensions. Both terms vanish by the fixed-length
bounds on images from t and to f. Integral generation would give
[L]=0, impossible for a projective resolution of a nonzero module.
Also O is proper in t. To see this use the Euler
pairing of two lower generators.
For g sufficiently near θ and l still nearer it,

    hom(M_g,M_l) ≥ gᵀ C l > 0,

where C is the Cartan matrix of B in projective coordinates.
The inequality uses projective dimension one. Strict positivity
at θ follows from the [quadratic test](2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images.md)
using local integral coverage and the two regular signs. Thus
M_g is outside O by (4).

## Changing the ordinary heart

A minimal non-functorially finite class inside K exists. For a
descending chain of such classes the intersection cannot be
functorially finite. Otherwise each chain member contains one
of its finitely many upper covers, by the usual torsion mutation
theorem at a functorially finite class. One cover would then be
contained in the intersection. Apply Zorn's lemma. Equivalently
one can use compactness of the opposite torsion-free class of a
functorially finite intersection and the directed union of the
opposite classes along the chain.

Assume such minimality for t. Then O is functorially finite.
Take the ordinary heart

    G = O^⊥ * O[−1]

of the backward tilt. It is a finite-dimensional module category
of the same rank. Indeed the two-term silting at O belongs to h because its degree-zero cohomology is in t and
its degree −1 cohomology is a submodule of a projective. Hence
its negative self-Homs vanish and it is tilting. The shifted tilting equivalence
identifies G with the ordinary heart. Write L_O for a basic
tilting complex there before the shift, so the projective
generator of G is L_O[−1]. The injective cogenerator of G is
νL_O[−1], an ordinary module in O^⊥∩t. In fact it is the sum
of translates of the module summands for O and the injectives
coming from shifted projectives. These assertions use the
two-term silting correspondence and the Nakayama functor
under tilting.

For clarity the interval [O,mod B] of torsion classes is identified
with the interval [0,O^⊥] in G by intersecting with O^⊥, which is
a torsion class in G. For a torsion class D containing O, the
intersection is closed under extensions, and a quotient in G of
a member is in O^⊥ with ordinary cokernel in O. For the inverse
take the left ordinary Hom perpendicular of the torsion-free
part in G intersected with O^⊥. Testing on O^⊥ suffices since the
torsion-free quotient in G of an object in O^⊥ is there again.
In mod B a class containing O is determined by membership on
O^⊥ by the ordinary O-decomposition. These descriptions are
inverse and order preserving. If D=Fac E is functorially finite
its image is generated by the O-torsion-free quotient of E, since
ordinary epimorphisms between objects of O^⊥ are epimorphisms
in G. Conversely if the image is generated by X then D is the
ordinary torsion class generated by X and O.

Take K'=K∩O^⊥ and t'=t∩O^⊥. The two minimum-rank hypotheses
transfer to K'. Indeed K' is functorially finite and retains all
sufficiently long labels, since O is finitely generated inside t.
Bricks and mutual Hom there are unchanged. A torsion class in G
generated by one object in K' comes from the ordinary torsion
class generated by that object and a generator of O, hence is
functorially finite. This last argument by the inverse description
also shows t' is not functorially finite. Proper torsion subclasses
of t' are functorially finite by minimality of t.

The forward tilt of G at t' is h. Its torsion-free class f' in G
consists of extensions with ordinary subobject in f and quotient
in O[−1], by taking ordinary cohomology and the torsion
decomposition in t. Indeed the t-radical of an object of O^⊥
remains in O^⊥. Thus both inclusions of the tilted hearts follow
by extension closure and the O-decomposition of each object
of t. The projective generator L_O[−1] belongs to f' and
νL_O[−1] belongs to t'. The separator carries over by the
composition lattice identification since its values on h are
strictly positive off zero.

Here is also a direct check on the labels. A sufficiently long
old positive label lies in O^⊥. A t'-subobject in G is an
ordinary submodule, so it is relative simple. For a sufficiently
long negative label U in O^⊥ any nonzero f'-quotient in G is an
ordinary module in f, since O^⊥ is closed under G-quotients.
The map from U has ordinary cokernel in O, hence is nonzero
and injective by relative simplicity. If the cokernel were nonzero, its θ-value would be bounded
below by a fixed positive constant. Indeed O is generated by
a finite module in t, so its objects are filtered by quotients
of that module. But θ[U] tends to zero and the target is in f.
Thus this is an isomorphism, proving relative simplicity in G.
The lengths of these modules in G tend to infinity by the
invertible change of basis.

Finally by (1) the objects Y with 𝒫(Y,−)=0 in the *unchanged*
heart h are precisely

    f[1]*O = f'[1].

Applying (1) in the new ordinary module category proves that
the new class O is zero. The nonvanishing of the torsion radical
of the translate proved above and (4) give (3) and the assertion
on lower tilting generators.

## Canonical implications

This adds a source test and the comparison of ideal powers to
Claim 103. The choice (3) concerns the start of a construction.
There is no assertion that (3) survives an enlargement, or that
it holds together with simultaneous stopping in the same module
category.
