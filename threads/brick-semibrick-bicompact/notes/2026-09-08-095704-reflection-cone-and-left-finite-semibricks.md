# A reflection cone forces the finite heart part to be the whole heart

Date: 2026-09-08T09:57:04+09:00
Agent: codex
Status: proved/agent

## Results

Let A be finite-dimensional over an algebraically closed field. The
following conditions are equivalent:

1. Every wide subcategory of mod A is functorially finite.
2. Every semibrick S is left finite, meaning T(S) is functorially finite.
3. Every semibrick S is right finite, meaning F(S) is functorially finite.

Under these conditions, every torsion pair with at least one widely
generated half is functorially finite. In particular, every bicompact
torsion class is functorially finite.

The implication to tau-tilting finiteness is not proved here. The assertion
that condition 2 forces brick finiteness is stated as a conjecture in
Asai, *Mutations of simple-minded collections revisited*,
arXiv:2606.15537v1, `source/mutation_smc2_arXiv1.tex`, lines 2014–2028.
Thus this equivalence is not a resolution of the Angeleri Hugel–Sentieri
target, and the conditional bicompact result is not a proof of Asai's
bicompact conjecture for arbitrary A.

## Reflection lemma

Let H=F*T[-1] be an HRS heart in D^b(mod A). Assume every nonzero
object of H has a simple quotient. Let W be a functorially finite wide
subcategory of mod A containing the underlying modules of all H-simple
objects: whenever S is simple in H, either S belongs to W or S[1]
belongs to W. Then W=mod A.

Choose the finite ring epimorphism f:A -> Gamma realizing W. Its
restriction image is W, and Tor_1^A(Gamma,Gamma)=0. The module Gamma
is an intrinsic projective generator of W. Therefore, for every Y in W,

    Hom_A(Gamma,Y) -> Hom_A(A,Y) is an isomorphism,
    Ext^1_A(Gamma,Y)=0.

The first assertion is adjunction and the ring-epimorphism property.
For the second, an extension of Gamma by Y lies in W, where it splits.

Put C=cone(f). The long exact Hom sequence and projectivity of A give

    Hom_D(C,Y[j])=0       for all Y in W and every j<=1.       (1)

In degrees 0 and 1 this uses exactly the two displayed properties;
negative degrees vanish because A and Gamma are modules. No higher Tor
vanishing is used.

Suppose C is nonzero. Standard cohomology of C is supported in degrees
-1 and 0, with H_A^-1(C)=ker(f) and H_A^0(C)=coker(f). An ordinary
module has H-cohomology in degrees -1 and 0. The triangle
A -> Gamma -> C -> A[1] consequently puts H-cohomology of C in degrees
-2,-1,0.

Let b be its highest nonzero H-cohomological degree. A simple quotient
of H_H^b(C), composed with the highest truncation map, gives a nonzero
morphism

    C -> S[-b]

for an H-simple S. Every H-simple is either a module U or a shifted
module D[-1], by the canonical exact sequence in the HRS heart. If
b=0 or b=-1, the target S[-b] is Y[j] for some Y in W and j<=1.
This contradicts (1). Hence b=-2, and C=E[2] for some E in H.

The standard cohomological support of E[2] is contained in {-2,-1},
whereas that of C was contained in {-1,0}. Thus coker(f)=0: f is
surjective. In fact C=ker(f)[1] and ker(f) belongs to T, though the
latter fact is not needed below.

Write Gamma=A/I. The Tor condition gives I/I^2=0. If I were nonzero,
it would contain a nonzero idempotent e: an idempotent ideal of a finite-
dimensional algebra cannot lie in the nilpotent Jacobson radical, and
idempotents lift modulo that radical. Every W-module is annihilated by I,
so the nonzero projective Ae has

    Hom_D(Ae,S[j])=0       for every H-simple S and every integer j.

But the simple objects of H are left spanning under the assumed
simple-quotient property. Indeed, a simple quotient of the highest
nonzero H-cohomology of any nonzero bounded complex gives a nonzero
map to a shift of a simple, exactly as above. Applying this to Ae is
a contradiction. Therefore I=0, f is an isomorphism, and W=mod A.

This proves the reflection lemma. Its dual follows by vector-space
duality. More precisely, H is sent, after shifting by [-1], to the HRS
heart D(T)*D(F)[-1] over A^op; simple subobjects become simple quotients,
and a wide category W is sent to the functorially finite wide category
D(W).

## Applying the finite-length wide construction

Let L be the finite-length Serre subcategory of H and put

    W_L=thick(L) intersect mod A.

Claim 96 proves W_L is wide by restricting the inverse HRS torsion pair
to L. It contains the underlying modules of every H-simple object.
The reflection lemma therefore shows that if W_L is functorially finite
and every nonzero H-object has a simple quotient, then W_L=mod A.
Claim 96 then gives L=H. The dual argument gives the same conclusion
if every nonzero H-object has a simple subobject.

For a torsion pair (T,F) in a length category, semibrick generation of
T is equivalent to simple-subobject occurrence throughout H, and
semibrick generation of F is equivalent to simple-quotient occurrence.
These exact assertions, including infinite semibricks, are in Shimpi,
*Torsion pairs and 3-fold flops*, arXiv:2502.05146v2,
`source/mainv2.tex`, lines 3683–3763, proposition
`prop:sbrickqAcorrespondence` and its dual. Therefore, if all wide
subcategories of mod A are functorially finite, either widely generated
half makes H a length heart and the torsion pair functorially finite.

In particular this applies to a bicompact torsion pair, whose halves are
generated by finite semibricks (Claim 2 and its source audit).

## Equivalence of the three global conditions

Assume condition 1. Given any semibrick S, apply the preceding argument
to (T(S),T(S)^perp). Its torsion half is widely generated, so it is
functorially finite. Thus condition 2 holds. Applying the same argument
to the torsion pair with torsion-free half F(S) gives condition 3.

Conversely assume condition 2. Any wide W is Filt(S) for its semibrick
of simple objects, and alpha(T(W))=W. The class T(W)=T(S) is
functorially finite, hence alpha(T(W)) is functorially finite. Thus
condition 1 holds. This uses Marks–Stovicek,
*Torsion classes, wide subcategories and localisations*,
arXiv:1503.04639v2, `source/arxiv-source.tex`, lines 183–205 and
267–285. Condition 3 implies condition 1 by duality.

The same source, lines 347–355, supplies the finite ring epimorphism
used in the reflection lemma. Its conjectural universal-localization
remark is not needed. In particular, the proof does not assume that
every functorially finite wide category is a universal-localization image.

## Canonical implications

The proper functorially finite wide configuration left by Claim 96 cannot
arise from a heart with the required one-sided simple occurrence. The
reflection cone excludes it using only degrees 0 and 1, then an
idempotent-kernel argument. An arbitrary claim excluding all proper
functorially finite derived-spanning wide subcategories is unnecessary.

Asai's bicompact conjecture is proved here for algebras satisfying the
all-wide-ff condition. The Angeleri Hugel–Sentieri converse has been
reformulated as the all-semibricks-left-finite conjecture, not resolved.
None of the four full campaign targets is marked complete.
