# Every injective gives the same ideal in the finite tilted heart

Date: 2026-12-16T06:07:01+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over algebraically closed k. Let h=f[1]*t be its finite tilted heart,
H=Ind h the [large heart](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md),
and ℐ the ideal of maps in h extending along all monomorphisms out
of their source. Write D for k-duality, also on infinite spaces,
and ℝY=tτ⁻H⁻¹Y for the [right adjoint](2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md).

## Statement

The only Serre subcategories of h are zero and h. For any nonzero
injective I of H the contravariant exact functor E=Hom_H(−,I) on h
therefore detects nonzero maps. It takes the same infinite dimension
on all nonzero objects. For each Y∈h one has, naturally in I,

    Hom_H(I,Y) ≅ D E(ℝY).                                           (1)

For any fixed X,Y∈h there is a single a:X→I with

    ℐ(X,Y) = Hom_H(I,Y) a.                                          (2)

One can use the same a for any prescribed finite list of Y. This
applies in particular to the injective envelope of **any one**
shifted simple F-module. No nonzero map from such a simple to an
object of h exists, so all the second factors in this case kill
the essential simple subobject.

Under escape, every injective envelope of a finite heart object
is a direct summand of a product in H of objects U[1], U∈f.
Conversely this property for all finite heart objects implies escape.

## Generation

For a fixed positive label P, every sufficiently long positive label
L admits an ordinary epimorphism to P with nonzero kernel U∈f by the
fixed-label maps and relative simplicity of L. In h this gives

    0 → L → P → U[1] → 0.

Dually, for a fixed negative label N and every sufficiently long
negative label W, there is a sequence in h

    0 → T → N[1] → W[1] → 0,          0 ≠ T∈t.

In fact take an ordinary embedding N→W with cokernel T.
Every nonzero object has a signed label as a subquotient, using
ordinary cohomology and relative-simple filtrations. Thus a nonzero
Serre subcategory contains a label of each sign, with the shift on
the negative one, and hence both tails. Together these tails filter
h by [Claim 103](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md#ordinary-modules-and-nilpotence).
This proves generation.

The kernel on objects of E is Serre. It is proper since h generates
H, proving faithfulness. A finite nonzero value would bound the length
of the object by exactness and faithfulness, whereas h has no simple
objects. All nonzero dimensions are therefore infinite, and generation
from any one object makes them equal.

## Evaluation on injectives

Every injective I is Q[1] for an ordinary module Q∈𝓕=t^⊥.
Indeed B∈f, so

    H⁰I ≅ Hom_D(B)(B,I) = Ext¹_H(B[1],I) = 0,

where the middle Hom is derived. For V=H⁻¹Y ordinary cohomology
therefore gives

    Hom_H(I,Y) ≅ Hom_B(Q,V) ≅ D(DV ⊗_B Q).

Use a minimal finite projective presentation P₁→P₀→DV of right
B-modules. Its B-dual is a monomorphism P₀*→P₁* with cokernel
τ⁻V, since Hom_Bop(DV,B)=0 by DB∈t. In h the kernel of
P₀*[1]→P₁*[1] is tτ⁻V, by taking tilted cohomology of its
cone. Exactness of E gives

    DV ⊗_B Q ≅ coker(E(P₁*[1]) → E(P₀*[1])) ≅ E(ℝY).

This proves (1), including naturality on injectives.

## One simultaneous factorization

First, ℐ(X,Y) consists of maps factoring through injectives in H.
One direction follows by extending the first factor. In the other
direction take any embedding X→J into an injective. Write J as a
filtered colimit from h, factoring X→J through one term. Above
that term every map X→J_i in the system is monic. Given u in ℐ,
the equations on J_i→Y of extending u and being compatible with
the transition maps are finitely consistent by filteredness and the
extension property at a common successor. They have a simultaneous
solution since Hom(J_i,Y) is finite dimensional. In coordinates
this is the extension of a linear functional from the span of
the rows of a system of linear equations to the free vector space
on the unknowns. Thus u extends over J.

For λ∈D Hom_h(X,Y) and z:X→J, consider the functional

    Hom_H(J,Y) → k,             b ↦ λ(bz).

Under (1) it is evaluation at a vector of E_J(ℝY), where
E_J=Hom_H(−,J), even for infinite J. Indeed b is an ordinary
map Q→V, and z factors through an object of h mapping to Q[1]
via W[1] for a finite submodule W⊂Q. To see the latter assertion
directly, Hom in the derived category from the finite complex X
commutes with filtered unions of targets in degree −1, by a
resolution by finite projectives. The functional consequently
factors through restriction to Hom_B(W,V), which is finite dimensional.
It is represented by the image of a vector of DV ⊗_B W.

These vectors are natural in the injective J. Hence for a unique
u_λ:ℝY→X they equal z u_λ. Indeed restricted Yoneda on injectives
is fully faithful in this direction. Apply the natural map to an
embedding X→J⁰ and use a copresentation X→J⁰→J¹ by injectives to
see that the result factors through X. Extend arbitrary z across
the embedding to get the formula. It follows that u_λ=0 exactly
when λ annihilates ℐ(X,Y), by the factorization already proved.

Take Z the sum of ℝY over the finite list. There exists a:X→I
for which Hom_h(Z,X)→Hom_H(Z,I), u↦au, is injective.
Indeed for every u≠0 the operator E(u) has infinite rank by
exactness and the dimension assertion. Choose a giving maximum
rank to evaluation on the finite-dimensional space Hom_h(Z,X).
If it kills u≠0, vary a to a+c a' for c∈k and a':X→I. Wedging
the values on a basis modulo the kernel with the value on u and
taking the linear coefficient in c shows a'u lies in the original
finite-dimensional image. This contradicts infinite rank, since k
is infinite. With this a, the annihilator of Hom_H(I,Y)a is just
the kernel of λ↦u_λ. This proves (2).

The assertion on simples follows from [Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
since any map G[1]→Y is an ordinary map G→V and G∈{}^⊥f.

## Envelopes of finite objects

In the escape case the maps in ℐ out of X separate all nonzero
maps of h into X by [the lifting ideal criterion](2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md#composing-lifting-maps).
They also separate nonzero subobjects in H, since the latter
receive nonzero maps from objects of h. Extend the maps across
the injective envelope of X. They can all be taken with targets
in f[1] by the factorization and (1), since a map from an injective
to Y factors through V[1]→Y. The combined map from the envelope
into the product is monic by essentiality and splits by injectivity.
Conversely a splitting as stated supplies nonzero ℐ out of every
nonzero X, implying escape by Claim 103.

## Canonical implications

This adds the simultaneous factorization and the envelope criterion
to Claim 103. In particular the product splitting for finite objects
does not extend to the envelopes of simples. The proof does not
decide escape.
