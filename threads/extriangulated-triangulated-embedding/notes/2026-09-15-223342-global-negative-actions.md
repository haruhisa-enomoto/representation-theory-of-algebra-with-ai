# Global negative actions and the remaining exactness gap

Date: 2026-09-15T22:33:42+09:00
Agent: Codex

## Outcome

For every essentially small Hom-finite k-linear extriangulated category,
over any field k, compatible left and right actions of hypothetical
degree-minus-one morphisms exist globally and cover the required kernels
in degree zero. No finite-type, Ext-finiteness, Serre duality, or enough
projective/injective morphisms assumption is required.

This is `proved/agent`, not a triangulated realization theorem and not
yet a negative first extension structure. The construction below has not
been proved exact at its negative terms. No novelty is claimed.

We also isolate the exact functor-extension test which would obstruct
an arbitrary triangulated realization if it failed. In addition to the
Hom-finite case, its one-sided version cannot fail when the relevant
extension functor is countably generated.

## 1. The global necessary condition

Write C(U,V) for the morphism group. For fixed X,Y, consider pairs
of additive natural transformations

    α: E(-,X) → C(-,Y),
    β: E(Y,-) → C(X,-).

Require, for all e∈E(Z,X) and ζ∈E(Y,W), the compatibility

    α_Z(e)^* ζ = β_W(ζ)_* e  in E(Z,W).                    (1)

Let M(X,Y) be the group of these pairs. In the k-linear setting we
use k-linear natural transformations. Pre- and postcomposition give
a biadditive bifunctor M: Cᵒᵖ×C→Ab (to k-vector spaces in the linear
case): for x:X'→X and y:Y→Y', its action is

    α ↦ C(-,y) α E(-,x),
    β ↦ C(x,-) β E(y,-).

Equation (1) is preserved by these operations. There is no assumption
that M is finite-dimensional.

Suppose C has the realization sought in the campaign. After identifying
C and E with the corresponding ambient morphism groups, an ambient
morphism t:ΣX→Y gives

    α(e)=t e,       β(ζ)=Σ⁻¹(ζ t).

Associativity gives (1). Naturality in Z and W makes these transformations
k-linear if C and E are k-linear, even when the ambient category is only
additive: scalar multiplication on an input extension can be expressed
using the scalar endomorphism of Z, respectively W, which is already
inside C. No linear enrichment of the ambient target is being imposed.

For a conflation A --f--> B --g--> Y realizing δ, ambient triangle
exactness therefore implies that

    M(X,Y) → C(X,A),       (α,β) ↦ β_A(δ)                 (2)

surjects onto ker C(X,f). Dually, for X --i--> I --j--> J
realizing ι, the map

    M(X,Y) → C(J,Y),       (α,β) ↦ α_J(ι)                (3)

surjects onto ker C(j,Y). This condition concerns every candidate
triangulated target, not a preferred one-sided derived functor.

An equivalent description of the one-sided part of (2) is useful.
Define the subfunctor

    Dδ = im[C(A,-) --δ^#--> E(Y,-)].

For u:X→A with fu=0, the rule a_*δ↦a u defines a natural map
Dδ→C(X,-): if a_*δ=0, Hom–E exactness gives a=h f and hence a u=0.
An ambient negative morphism forces this map to extend across
Dδ⊆E(Y,-). Nonextendability would be a genuine nonembedding test.
The rest of the note checks substantial cases in which it cannot occur.

## 2. A lifting lemma for enlarging a finite part

Let θ∈E(Y,Q), let a:Q→A, and let δ=a_*θ. Realize them by

    Q --q--> P → Y --θ⇢,
    A --f--> B → Y --δ⇢.

For every u:X→A with fu=0 there is v:X→Q such that

    qv=0,       av=u.                                    (4)

Indeed, the usual cobase-change construction supplies a conflation

    Q --(a,q)--> A⊕P --(-f,b)--> B

for a suitable b:P→B. Since (-f,b)(u,0)=0, weak-kernel exactness
lifts (u,0) through (a,q), proving (4).

For a source-faithful justification of the chosen signs and the specified
object B, see Nakaoka–Palu, [arXiv:1605.05607v4](https://arxiv.org/abs/1605.05607v4),
local `source/arxiv-source.tex`, lines 1686–1780, the proof of
`CorTrivWIC`. Applied to q and a, its Baer construction starts with
the displayed realization of a_*θ, constructs precisely that cofiber B,
and changes the middle object by an automorphism. Its restriction to the
A summand after that change is -f. The proof does not assume (WIC),
idempotent completeness, or a monomorphic inflation.

For θ as above put

    Dθ=im[C(Q,-)→E(Y,-)].

The morphism v in (4) induces a natural map Dθ→C(X,-) by
r_*θ↦rv. It is well-defined because r_*θ=0 implies r=hq.
Its restriction to Dδ is the map determined by u.

Every finitely generated subfunctor of E(Y,-) is of the form Dθ:
combine finitely many generating extensions by the finite biproduct
isomorphism E(Y,⊕Q_i)≅⊕E(Y,Q_i). If Dδ⊆Dθ, then δ∈Dθ(A),
so δ=a_*θ for some a. Consequently restriction

    Nat(Dθ,C(X,-)) → Nat(Dδ,C(X,-))                      (5)

is surjective whenever these subfunctors are finitely generated and
nested. This assertion holds for arbitrary additive extriangulated C.

## 3. Simultaneous finite left and right actions

Retain δ and u as in (2). Choose any finite family of extensions in
E(Y,-), including δ, and any finite family in E(-,X).

Combine the first family into θ∈E(Y,Q) and the second into
ι∈E(J,X), so that their generated subfunctors are respectively

    Dθ⊆E(Y,-),       Dι=im[C(-,J)→E(-,X)].

The projection a:Q→A satisfies a_*θ=δ. Realize θ as above and
ι by X --i--> I --j--> J. By Section 2 choose v with (4).
Axiom (ET3), applied to the first two maps and the square (v,0),
then gives w:J→Y satisfying

    wj=0,       v_*ι=w^*θ.                               (6)

These define natural transformations on the generated subfunctors:

    α₀:Dι→C(-,Y),       α₀(c^*ι)=wc,
    β₀:Dθ→C(X,-),       β₀(r_*θ)=rv.

They are well-defined by Hom–E exactness and wj=qv=0. They satisfy
β₀(δ)=u. For all e=c^*ι∈Dι(Z) and ζ=r_*θ∈Dθ(W),

    α₀(e)^*ζ = c^*w^*r_*θ
              = r_*c^*v_*ι
              = β₀(ζ)_*e.

Thus any finite collection of extension inputs admits natural compatible
actions, with the prescribed degree-zero lift. All relations within the
generated subfunctors are respected, not merely their values on a chosen
list of generators. Neither enough projectives nor injectives were used.

This statement does not say that every previously chosen pair of partial
actions extends when the finite families grow. Section 4 uses compactness,
not an unproved surjectivity assertion for restrictions of pairs.

## 4. Hom-finiteness makes the actions global

Assume C is essentially small and k-linear, and every C(U,V) is
finite-dimensional. Work on a small skeleton.

For every e∈E(Z,X), introduce an unknown α_Z(e)∈C(Z,Y), and
for every ζ∈E(Y,W), introduce β_W(ζ)∈C(X,W). Impose:

- k-linearity of every component;
- naturality in Z and W;
- all equations (1);
- β_A(δ)=u.

After choosing finite bases for the target Hom spaces, these become a
set of linear equations over k in scalar unknowns, each involving only
finitely many unknowns. Equation (1) may take values in an infinite-
dimensional E(Z,W), but after choosing a basis of that vector space
it also expands into scalar linear equations. Each instance involves
only finitely many Hom coordinates, and the images of their finitely
many basis vectors have finite support in E(Z,W). No Ext-finiteness
assumption is needed.

Every finite subsystem is solvable. Collect all extension elements
mentioned in it, and apply Section 3. The resulting transformations on
the generated subfunctors satisfy all the listed linearity, naturality,
compatibility, and prescribed-value equations. Coordinates not involved
in this subsystem may be assigned arbitrarily.

Here is the required linear compactness argument, without an assumption
that k is finite. Write the scalar equations as ℓ_s(x)=b_s, where
each ℓ_s has finite support on the set V of scalar variables. Finite
solvability implies that the assignment ℓ_s↦b_s defines a linear
functional on their span in k^(V), the direct sum of copies of k:
every relation among the ℓ_s is
finite and can be checked in a finite subsystem. Extend that functional
to k^(V) using a vector-space basis. Its values on the coordinate basis
give x∈k^V solving every equation simultaneously.

The resulting (α,β) belongs to M(X,Y) and satisfies (2). Applying the
same argument to Cᵒᵖ proves (3).

Conversely, the images of (2) and (3) always lie in the stated kernels:
for example fβ(δ)=β(f_*δ)=β(0)=0. We have therefore proved exactness
at the Hom terms in both sequences

    M(X,A) → M(X,B) → M(X,Y) → C(X,A) → C(X,B),
    M(J,Y) → M(I,Y) → M(X,Y) → C(J,Y) → C(I,Y).

These are complexes with the indicated evaluation connecting maps.
The theorem does NOT assert exactness at their M terms.

## 5. A countability boundary without Hom-finiteness

Suppose E(Y,-) is countably generated as an additive C-module.
Then the one-sided evaluation map

    Nat(E(Y,-),C(X,-)) → ker C(X,f),       β↦β_A(δ)

is surjective, with no finiteness or field assumption on C.

To prove this, enumerate a generating family and include δ. Its successive
finite initial segments generate an increasing sequence
D₀⊆D₁⊆⋯ whose union is E(Y,-). Begin with the map on Dδ determined
by u. Surjectivity (5) extends it to D₀ and then successively to D₁,
D₂, and so on. These compatible maps glue to β on the union.
The dual statement holds for a countably generated E(-,X).

In particular, a proposed obstruction based only on infinitely many
successive divisibility equations for one extension cannot work by
asserting that the required successive degree-zero lifts lack compatible
choices: (4) supplies a lift of every already chosen kernel element
at the next stage. This does not resolve the simultaneous two-sided
compatibility problem when Hom spaces are infinite-dimensional.

## 6. Comparison with the literature and the exact remaining gap

The two unrestricted transformation groups in Section 1 are the C-dual
constructions of Gorsky–Nakaoka–Palu,
[arXiv:2103.12482v1](https://arxiv.org/abs/2103.12482v1), local
`source/Extensions_in_extriangulated_categories-arXiv.tex`, lines
1979–2032 (`DefNegativeExtension`, `RemNegativeExtension`, and
`DefCdualProlong`). Lines 2119 onward prove full one-sided δ-functor
exactness under enough projective morphisms; its dual uses enough
injective morphisms. The present argument does not establish that
stronger conclusion without those hypotheses.

The earlier [first attack](2026-09-15-205447-first-attack.md#1-the-first-compatibility-test-is-already-an-axiom-consequence)
proved compatibility at two fixed conflations. The present proof extends
that route exclusion to globally natural compatible actions in every
Hom-finite k-linear category, including infinitely many indecomposables.
With enough projective and injective objects, the transformation groups
can be evaluated at the chosen projective and injective conflations,
recovering the compatible-pair presentation already discussed there.

An actual triangulated target can still supply additional negative
morphisms invisible to both actions. Failure of M to be exact at its
negative terms is therefore not, by itself, a nonembedding certificate.
We must either construct the needed invisible morphisms with compatible
composition and further exactness, or prove that no such enlargement
can exist. Outside the Hom-finite setting, failure of the global
functor-extension test remains another possible route, subject to the
countability boundary above. The general realization question is open.

No computation was performed and no data files were produced. The proof
was checked against the cobase-change construction, both variance
conventions, the finite-system reduction, and the scalar compactness
argument. Focused searches found no matching statement; this is not
evidence of novelty.

## Canonical implications

Record the Hom-finite global-action theorem as an additional positive
boundary, distinct from both the exact-Serre negative-extension theorem
and the finite-type embedding results. The global degree-zero action
test is exhausted in this class; negative-term exactness and invisible
negative morphisms remain live. Preserve the one-sided countability
boundary in the evidence so that a divisibility-only construction is
not mistaken for a counterexample.
