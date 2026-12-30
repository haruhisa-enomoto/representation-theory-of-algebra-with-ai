# Finite-type reduction through defects

Date: 2026-09-15T21:07:30+09:00
Agent: Codex

## Outcome and scope

Let (C,E,s) be a k-linear, Hom-finite, idempotent-complete extriangulated
category with only finitely many isomorphism classes of indecomposable
objects. Then:

1. C has enough E-projectives and enough E-injectives. Moreover, E is
   automatically finite-dimensional on every pair of objects.
2. If C has no nonzero E-projective objects, or no nonzero E-injective
   objects, its specified extriangulated structure is triangulated.
3. If C has precisely one nonzero indecomposable up to isomorphism, its
   structure is either split or triangulated. In either case it has the
   requested full extension-closed realization.

These deductions are `proved/agent`, using the literature theorem on
defects below. They are not claims of novelty. No assumption of Ext-finiteness,
enough projectives, an enhancement, or an ambient triangulated category is
made at the outset. The general embedding question remains open.

Here an E-projective object P means E(P,-)=0, and E-injectivity is dual.
These are relative to the specified extriangulated structure. In particular,
when the underlying category is proj Λ, its objects need not be E-projective.

## 1. Literature input and conventions

Write mod C for finitely presented contravariant additive functors on C.
Choose a sum M of one representative of each indecomposable. Evaluation at
M identifies mod C with finite-dimensional right modules over End_C(M),
using composition as multiplication and precomposition as the right action.
Thus mod C is an abelian length category, and equals coh C, the category
of coherent functors. Its simple objects are

    S_X = C(-,X)/rad_C(-,X)

for indecomposable X. Evaluation at an indecomposable Y vanishes on S_X
unless Y is isomorphic to X. No splitness assumption on End(X)/rad End(X)
is needed.

For a conflation A → B → C realizing δ, its contravariant defect is

    def(δ) = coker(C(-,B) → C(-,C)).

The following facts are the load-bearing literature input:

- Defects form a Serre subcategory def E of coh C.
- Every defect is effaceable: for F in def E, X in C, and z in F(X),
  there is a deflation y:B→X with F(y)(z)=0.

Source: Haruhisa Enomoto, *Classifying substructures of extriangulated
categories via Serre subcategories*,
[arXiv:2005.13381v1](https://arxiv.org/abs/2005.13381v1), published in
Applied Categorical Structures 29 (2021), 1005–1018. Exact local locators:
`references/items/arxiv/2005.13381v1/source/arxiv-source.tex`,
lines 412–448 (functors, defects, Serre statement), 463–485
(effaceability and its relation to defects), and 532–535 (Serre proof).
The source has notation slips such as `coh E` in place of `coh C`;
the introduction, definitions, and proof make the intended ambient category
unambiguous. The only listed arXiv version was checked on 2026-09-15.

We also use Hom–E exactness, additivity of realizations, and the equivalence
between extriangulated structures represented by an autoequivalence and
triangulations. Source: Nakaoka–Palu,
[arXiv:1605.05607v4](https://arxiv.org/abs/1605.05607v4), local
`references/items/arxiv/1605.05607v4/source/arxiv-source.tex`,
lines 1298–1305 (`ExactToShow`) and 2086–2180 (`PropTriaExt`).

## 2. Defect support is exactly the nonprojective support

Let P be the full subcategory of E-projective objects. We claim

    def E = { F in mod C : F(P)=0 for every P in P }.                 (1)

For one inclusion, applying C(P,-) to a conflation shows that its defect
vanishes at P. Evaluation is exact, so none of its composition factors can
be S_P for an indecomposable projective P.

Conversely, let X be indecomposable and not E-projective. Choose a nonzero
δ in E(X,A), realized by A→B→X. The deflation y:B→X is not a retraction.
Consequently C(-,y) has image in rad_C(-,X): at X, any invertible composite
yh would make y a retraction; at other indecomposables every map to X is
radical. The defect therefore surjects onto S_X. The Serre property gives
S_X in def E.

Every finite-length functor vanishing on P has only these S_X as composition
factors. Closure under extensions proves (1).

This statement uses the entire Serre closure, not just one conflation or a
particular negative-extension construction.

## 3. Removing a zero summand from a deflation

We first record an elementary cancellation argument so that no additional
admissibility or (WIC) hypothesis is hidden in the proof.

Suppose [b,0]:B⊕Q→C is a deflation, realized by

    A --x--> B⊕Q --[b,0]--> C --δ⇢.

Hom exactness lifts the inclusion Q→B⊕Q to h:Q→A with xh equal to that
inclusion. Thus r=pr_Q x satisfies rh=1_Q. Idempotent completeness splits
A as K⊕Q, with h the inclusion and r the projection. In these coordinates
x=diag(a,1_Q). Since x_*δ=0, also r_*δ=0, and hence δ=(η,0) under
E(C,K⊕Q)=E(C,K)⊕E(C,Q).

Realize η by K→D→C. Additivity gives a realization of δ with middle
D⊕Q by adjoining the split conflation Q→Q→0. The isomorphism of this
realization with the original one is the identity on K⊕Q and C. Its middle
map t:D⊕Q→B⊕Q restricts to the identity on Q, so has block form

    t = [ t_11  0 ]
        [ t_21  1 ].

Since t is invertible, t_11:D→B is invertible. Commutativity at C identifies
the last map D→C with b t_11. Thus b itself is a deflation. In particular,
if a zero map Q→C is a deflation, there is a conflation K→0→C.

## 4. Enough projectives and injectives

For X in C choose a right P-approximation p:P_X→X. Such a finite
approximation exists: there are only finitely many indecomposable
E-projectives, and each Hom(P_i,X) is finite-dimensional; use a basis of
each such space as the components of p. If P contains only zero, take
P_X=0.

Set F=coker C(-,p). Then F(P)=0 for all E-projective P, so (1) gives
F in def E. Efface the class of 1_X in F(X). We obtain a deflation
y:B→X with y=p b for some b:B→P_X.

The map [p,y]:P_X⊕B→X is a deflation. Indeed, it is, up to the order of
summands, the composite of the deflation diag(y,1_{P_X}) and the split
epimorphism [1_X,p]; deflations compose by (ET4)^op. A source automorphism
using y=p b changes [p,y] into [p,0]. Section 3 then shows that p is a
deflation. This proves that C has enough E-projectives. Apply the same
argument to C^op to obtain enough E-injectives.

For the promised finiteness of E, choose a conflation K→P_X→X. For any Y,
Hom–E exactness gives a surjection

    C(K,Y) → E(X,Y),

because E(P_X,Y)=0. Thus E(X,Y) is finite-dimensional.

## 5. Absence of projectives forces a triangulation

Suppose P contains only zero. Section 4 supplies, for every X, a conflation

    ΩX → 0 → X --δ_X⇢.

Hom–E exactness gives natural isomorphisms

    C(X,Y)       → E(X,ΩY),       f ↦ f^*δ_Y,
    C(ΩX,ΩY)    → E(X,ΩY),       a ↦ a_*δ_X.                       (2)

Define Ωf as the unique a satisfying a_*δ_X=f^*δ_Y. The commuting
bifunctor actions show that Ω preserves identities and compositions;
additivity follows from (2). Thus Ω is a fully faithful additive
endofunctor.

Full faithfulness makes Ω carry nonzero indecomposables to nonzero
indecomposables and reflect isomorphisms. There are only finitely many
indecomposable isomorphism classes, so this injection on their set is a
permutation. Hence Ω is an autoequivalence. Writing Σ for a quasi-inverse,
(2) gives a bifunctorial isomorphism

    E(X,A) ≅ C(X,ΣA).

Transport the given realization along this isomorphism. Nakaoka–Palu's
`PropTriaExt` now makes C triangulated with precisely the original
extriangulated structure. This is not merely a triangulation on the same
underlying additive category with unrelated extensions.

The injective assertion follows by duality. The finite-indecomposable
hypothesis is essential to this proof: a fully faithful endofunctor on an
infinite set of indecomposables need not be essentially surjective.

## 6. Complete answer with one indecomposable

Suppose C=add G, where G is nonzero indecomposable. If E is nonzero, then
E(G,G) is nonzero by biadditivity. Thus G is not E-projective, and no
nonzero object is E-projective. Section 5 makes C triangulated, so the
identity functor is the requested realization.

If E=0, its specified realizations are the split ones. The degree-zero
inclusion C→K^b(C), with K^b(C) the bounded homotopy category, is fully
faithful, has no degree-one morphisms between image objects, and has
extension-closed image. It realizes the split structure.

In particular, every k-linear extriangulated structure on proj Λ for any
finite-dimensional local k-algebra Λ is either split or triangulated and
therefore embeds. Neither symmetry of Λ nor Λ/rad Λ=k is required.

### The radical-square-zero test

The initial radical test consequently admits a short complete answer.
Let Λ=k⊕J with J²=0 and dim_k J=r≥2. Every k-linear extriangulated
structure on proj Λ is split.

Otherwise the one-indecomposable result would give a triangulation. Take
0≠t in J and complete multiplication by t to a triangle

    Λ --t--> Λ --g--> Λ^m → ΣΛ.

Hom(Λ,-) exactness requires ker g=im t=k t, of dimension one. But gt=0
forces every entry of g into ann(t)=J. Since J²=0, g kills J, so ker g
has dimension at least r≥2, a contradiction. This argument includes m=0.

For r=1 the conclusion available here is split-or-triangulated, not a
classification of possible triangulations or their suspension functors.

## 7. What this leaves unresolved

Within the Hom-finite, idempotent-complete finite-type class, a counterexample
must have at least two indecomposables, at least one nonzero E-projective,
and at least one nonzero E-injective. Enough projectives and injectives,
and Ext-finiteness, are automatic there; they are not additional candidate
selection assumptions. If additionally End(X)/rad End(X)=k for every
indecomposable X, a candidate needs nonzero radical morphisms: otherwise
it is one of the finite split semisimple categories already realized in
the preceding note. The corresponding assertion for several distinct
division endomorphism rings is not needed or proved here.

The defect-support calculation does not provide an embedding in this mixed
case. Projective presentations can have nonzero middle terms. Their
syzygies therefore need not give the fully faithful endofunctor used in
Section 5: Hom terms involving projectives intervene in (2). Passing to a
stable quotient would discard morphisms that the required embedding must
retain. This is the precise limit of the present argument, not evidence
of a counterexample or a proof of the general assertion.

No QPA computation, exhaustive search, or machine certificate was used.
No data files were produced.

## Canonical implications

Add the finite-type reduction to the strongest-current-claim catalog and
replace the local one-indecomposable search opportunity by the mixed
projective/injective finite-type boundary. Preserve the general question
as open and the previous positive results unchanged.
