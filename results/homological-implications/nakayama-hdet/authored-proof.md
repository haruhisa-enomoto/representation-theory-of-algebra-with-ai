# The homological determinant of the Nakayama automorphism

Constructing author: `/root/fresh_candidates`, 2026-09-28.

Status: proved/agent. The constructing author has completed the argument below;
no mathematical gap is being retained as an assumption. This document is not an
independent audit of another argument. It has not been independently audited or
owner-checked. No computation is used.

## Target and conventions

The target is Reyes–Rogalski–Zhang, *Skew Calabi–Yau triangulated categories
and Frobenius Ext-algebras*, arXiv:1408.0536v3, Conjecture 5.5
(`xxcon5.5`, source lines 2505–2511): if A is a noetherian connected graded
AS-Gorenstein algebra, then hdet(μ_A)=1. It was already recorded in entry 165
of the ninth-campaign local formal-conjecture inventory. The standing field in
this source is algebraically closed. We work over an algebraically closed field
k, in arbitrary characteristic.

**Theorem.** For every noetherian connected graded AS-Gorenstein k-algebra A,
the homological determinant of its Nakayama automorphism is one.

All rings are k-algebras. An internal grading is a Z-grading, without Koszul
signs. A differential grading is a cohomological grading, with the usual
Koszul signs. For an internally graded complex V, write

    (DV)^i_j = Hom_k(V^(−i)_(−j), k).

This is the graded k-dual, not the ungraded dual. It is an exact contravariant
functor on complexes and reverses bimodule sides. The shift conventions are
V(r)_j=V_(j+r) and V[s]^i=V^(i+s). The left action on a shifted dg bimodule
is a·(v[s])=(−1)^(s|a|)(av)[s]; its right action has no extra sign.

For c∈k×, ξ_c denotes the automorphism multiplying an internally homogeneous
element of internal degree j by c^j. It acts by this same formula on any
internally graded dg algebra.

## 1. Reduction to a scalar grading automorphism

Reyes–Rogalski–Zhang, *Skew Calabi–Yau algebras and homological identities*,
arXiv:1302.0437v2, Lemma 6.2 (`xxlem6.2`, source lines 2608–2637), constructs
from A a noetherian connected graded AS-Gorenstein algebra C such that

    μ_C=ξ_c,                 hdet_C(μ_C)=hdet_A(μ_A).

The construction consists of adjoining a central polynomial variable (two if
necessary) and graded twists. It is valid over our algebraically closed field
without a field extension. In particular C is infinite dimensional. The
construction and preservation of noetherianity do not require the epsilon
condition. The use of the same reduction in arXiv:1408.0536v3, Theorem 5.3,
source lines 2457–2478, separates those facts from the additional epsilon
hypothesis used there.

Rename C as A. Let d be its injective dimension and ℓ its AS index. Put
m=A_(≥1). The AS-Gorenstein hypotheses give finite cohomological dimension
for graded m-torsion and a balanced dualizing complex

    R = D(RΓ_m A) ≅ {}^μ A(−ℓ)[d],              μ=ξ_c.       (1)

Here {}^μ means twisting the left action by μ. These conventions are the
ones in arXiv:1408.0536v3, Definition 3.1 and the discussion immediately
following it, source lines 1168–1199. The identification with the dual of the
full derived-torsion complex follows also by putting X=A in Lemma 3.2(1),
source lines 1251–1254. Also

    hdet_A(ξ_c)=c^ℓ;                                      (2)

see arXiv:1302.0437v2, Lemma 5.3, and arXiv:1408.0536v3, source lines
2004–2006. It remains to show c^ℓ=1.

## 2. Graded dg localization

We need the following form of derived torsion localization.

**Lemma 1.** Let A be a left noetherian connected graded algebra whose graded
torsion functor Γ_m has finite cohomological dimension. There is an internally
graded unital dg algebra B and a graded dg algebra morphism f:A→B with these
properties:

1. In the derived category of internally graded A-bimodules there is a triangle

       P → A → B → P[1],                 P=RΓ_m A,          (3)

   whose first map is the canonical torsion map and whose second map is f.
2. Multiplication B⊗^L_A B→B is a quasi-isomorphism.
3. B⊗^L_A DA=0.
4. If A is infinite dimensional, H(B) is nonzero, and its unit class is nonzero.

**Proof.** We explain the graded version of the localization construction so
that the use of a dg algebra, rather than only a bimodule complex, is explicit.

For graded left modules, Γ_m is stable. Its extension to graded bimodules is
weakly stable. For finite cohomological dimension, RΓ_m commutes with direct
sums and is represented, including its canonical map to the identity, by

       P⊗^L_A − ≅ RΓ_m(−).                                (4)

These statements are proved in Yekutieli, *Derived Categories*,
arXiv:1610.09640v4, `block6_190413.tex`: Theorem `thm:3990` at 4267–4272,
Theorem `thm:3900` at 4466–4490, Theorem `thm:4050` at 4162–4184, and the
Representability Theorem `thm:3750` at 4611–4641. The latter explicitly permits
an auxiliary graded right action. The copointed functor is idempotent,
Corollary `cor:3966`, 4507–4519. In particular both maps

       P⊗^L_A P → P

induced by P→A are isomorphisms.

Let Q be the cone of P→A in graded A-bimodules. Tensoring this triangle with
P on either side gives P⊗^L_A Q=0=Q⊗^L_A P. The associated localization is
L=Q⊗^L_A−. Idempotence implies that its unit maps Q→Q⊗^L_AQ are
isomorphisms. It also gives

       RunderlineHom_A(Q,Q) → RunderlineHom_A(A,Q) ≅ Q     (5)

as an isomorphism of graded A-bimodules, by restriction along A→Q: the
fiber is RunderlineHom_A(P,Q), which vanishes because P is in the torsion
subcategory and Q is right orthogonal to that subcategory. Equivalently,
RΓ_m is the right adjoint onto its essential image, whereas Q is in its
kernel.

Choose graded A-bimodule K-injective resolutions A→J and of the localized
complex L(J)→I, so that I represents Q and A→Q is implemented through
these graded bimodule resolutions. Set

       B=underlineHom_A(I,I)^op.

The internal degree-j part consists of cochain maps of internal degree j,
with the full Hom complex in the cohomological direction. Composition defines
a dg algebra. Right multiplication by A on I defines a graded dg algebra
map A→B. The resolution version of (5) identifies B with Q as an A-bimodule,
and identifies its unit map with A→Q. This is precisely the construction in
Vyas, *Weakly stable torsion classes*, arXiv:1802.09457v2, Theorem `t:03`,
source lines 679–713. In the graded setting every resolution and Hom is
graded, with underline Hom in place of Hom; (4) and weak stability above
supply the same hypotheses. Composition and the right-multiplication map
preserve internal degree. Thus the construction retains the internal grading
and proves (3), not merely an ungraded comparison.

The unit map B→B⊗^L_A B is an isomorphism by the corresponding assertion
for Q. Multiplication is its retraction and is consequently an isomorphism.
This proves (2). One may also apply Vyas's Corollary `c:01`, source lines
768–775, whose proof uses the same unit identities.

The graded module DA is m-torsion: a homogeneous functional supported in
degree n is killed by sufficiently high positive degrees. It is graded
injective, since graded duality identifies Hom_GrA(−,DA) with the dual of
the degree-zero part. Consequently RΓ_m(DA)=DA. Applying (4) and the
localization triangle gives B⊗^L_A DA=0, proving (3).

If B were acyclic, (3) would identify P with A. Its degree-zero cohomology
would then give Γ_m A=A. In particular 1 would be killed by A_(≥n) for some
n, so A would be finite dimensional, a contradiction. Finally, a unital dg
algebra with an exact unit is acyclic: multiplication by a primitive of the
unit contracts every cycle. Hence its unit class is nonzero. ∎

The only adaptation of a literature construction in this lemma is keeping
the internal grading in the endomorphism-dg-algebra construction. No
assertion about a general bimodule complex possessing a multiplication is
being assumed.

## 3. A graded Frobenius scalar lemma

**Lemma 2.** Let B be an internally graded unital dg algebra with nonzero
cohomology. Suppose that, in the derived category of internally graded dg
B-bimodules,

       DB ≅ {}^ξ_c B(−ℓ)[s]                               (6)

for integers ℓ,s and a scalar c∈k×. Then c^ℓ=1.

**Proof.** Put E=H(B), bigraded by cohomological and internal degree.
Taking cohomology of (6) gives an isomorphism of bigraded E-bimodules

       Θ:{}^ξ_c E(−ℓ)[s] → DE.

It gives a nonzero functional λ=Θ(1) of cohomological degree −s and
internal degree ℓ. Thus λ is supported on E^s_(−ℓ), and λ(a)≠0 for some
a∈E^s_(−ℓ). The unit is nonzero, so such a exists.

For a homogeneous b∈E^i_j, the bimodule relation on the shifted source
gives

       bλ = (−1)^(si) c^j λb.                             (7)

For clarity, the dg-dual actions can be written

       (bλ)(x) = (−1)^(|b|(|λ|+|x|)) λ(xb),
       (λb)(x) = λ(bx).

Evaluating (7), with b=a, at x=1 gives

       (−1)^(s²) λ(a) = (−1)^(s²) c^(−ℓ) λ(a).

Since λ(a)≠0, c^(−ℓ)=1. This proves the lemma in every characteristic.
Neither finite total dimension nor a Frobenius basis is required. ∎

## 4. Dualizing the localization triangle

Apply Lemma 1 to the infinite-dimensional scalar-Nakayama algebra in
Section 1. Dualizing (3) gives a triangle of graded A-bimodules

       DB → DA → R → DB[1].                               (8)

Apply the derived extension-of-scalars functor

       L_bi(M)=B⊗^L_A M⊗^L_A B

from graded A-bimodules to graded dg B-bimodules.

First, L_bi(DA)=0 by Lemma 1(3).

Second, DB is naturally a graded dg B-bimodule. Since A→B is a
homological epimorphism, its multiplication counit gives

       B⊗^L_A DB⊗^L_A B ≅ DB.                             (9)

Indeed for any left dg B-module M,
B⊗^L_A M≅(B⊗^L_A B)⊗^L_B M≅M; apply this on both sides. The comparison
is a B-bimodule comparison, not just an A-bimodule or cohomology comparison.

Third, ξ_c extends to B by internal grading, because A→B is graded. Hence

       L_bi(R)
         ≅ B⊗^L_A {}^ξ_c A(−ℓ)[d]⊗^L_A B
         ≅ {}^ξ_c B(−ℓ)[d].                              (10)

For the last step, the tensor-twist comparison before shifts is the one
induced by b⊗a⊗b'↦ξ_c(b)ab', followed by B⊗^L_A B≅B. It respects the left
twisted and the right ordinary B-actions. This is where using a scalar
grading automorphism, which extends strictly to B, avoids any unresolved
equivariance comparison for the original Nakayama automorphism.

The image of (8) under L_bi is therefore the triangle

       DB → 0 → {}^ξ_c B(−ℓ)[d] → DB[1].

It yields

       DB ≅ {}^ξ_c B(−ℓ)[d−1]

as graded dg B-bimodules. Lemma 1(4) and Lemma 2 imply c^ℓ=1.

Equation (2) and the determinant-preserving scalar reduction now give

       hdet_A(μ_A)=1

for the original algebra.

## Scope and provenance

The proof addresses all noetherian connected graded AS-Gorenstein algebras
over an algebraically closed field, at the source's stated scope. It does
not assume finite global dimension, a finite-dimensional quotient of finite
projective dimension, an epsilon-object, or smoothness of qgr A.

The construction of the graded localization and the dualized two-sided
localization argument above are authored in this campaign. The scalar
reduction, AS-Gorenstein local duality, and graded derived-torsion
representability are literature ingredients. The separate rigid-transport
strand remains unnecessary: this argument uses the actual graded dual DB
to normalize the Frobenius functional, rather than asserting that a
self-cancellation is a rigid morphism.

No QPA calculation, enumeration, or computational certificate is used.
The argument is not independently audited and is not owner-checked.

## Supporting source locators

- Reyes–Rogalski–Zhang, arXiv:1408.0536v3,
  `references/items/arxiv/1408.0536v3/source/arxiv-source.tex`:
  Conjecture `xxcon5.5` at 2505–2511; AS-Gorenstein and local duality
  at 1168–1199 and 1251–1254; hdet of ξ_c at 2004–2006.
- Reyes–Rogalski–Zhang, arXiv:1302.0437v2,
  `references/items/arxiv/1302.0437v2/source/arxiv-source.tex`:
  determinant-preserving scalar reduction, Lemma `xxlem6.2`, 2608–2637.
- Yekutieli, *Derived Categories*, arXiv:1610.09640v4,
  `references/items/arxiv/1610.09640v4/source/block6_190413.tex`:
  quasi-compactness 4162–4184; stability 4267–4272; weak bimodule stability
  4466–4490; idempotence 4507–4519; graded bimodule tensor representation
  4611–4641.
- Vyas, *Weakly stable torsion classes*, arXiv:1802.09457v2,
  `references/items/arxiv/1802.09457v2/source/arxiv-source.tex`:
  endomorphism-dg-algebra construction 679–713; homological epimorphism
  definition and consequence 768–775. The graded adaptation is explained
  in Lemma 1, using the preceding graded representability statements.

The parent's separate source-status screen supplies latest-version,
forward-citation and prior-closure coverage. It is not a proof audit.
