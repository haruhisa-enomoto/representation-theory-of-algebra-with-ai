# One injective-copresentation mechanism for both recoveries

Date: 2026-09-13T23:50:08+09:00
Agent: /root
Status: proved/agent

## Reconstruction lemma

Let M be a locally small k-linear abelian category, I an injective object,
and B=End_M(I) finite-dimensional over k. Let copres(I) be the full
subcategory of objects F admitting an exact sequence

    0 → F → I⁰ → I¹,             I⁰,I¹ ∈ add I.

Then H=Hom_M(−,I) gives a duality from copres(I) to finite-dimensional
left B-modules. Consequently

    D Hom_M(−,I): copres(I) ≃ mod B.                    (1)

No projectivity of I is required. The exact sequence is not required to
be surjective at I¹. The abelian structure transported to copres(I)
need not be inherited from M.

Here is a direct proof. Injectivity of I turns each displayed
copresentation into a projective presentation

    H(I¹) → H(I⁰) → H(F) → 0.

On add I, H is a duality onto finite projective left B-modules. For
arbitrary F and J∈add I the natural map

    Hom_M(F,J) → Hom_B(H(J),H(F))

is an isomorphism: first take J=I and then sums and summands. Applying
this observation to a copresentation of G identifies both Hom_M(F,G)
and Hom_B(H(G),H(F)) with the same kernel. Thus H is fully faithful
on copres(I). Conversely, realize a finite projective presentation of
any finite left B-module by a map I⁰→I¹ and take its kernel. Exactness
of H gives the prescribed module. This proves (1).

## Category modules and the relative double dual

Now let E be essentially small, Hom-finite, additive and idempotent
complete, and work in M=Mod E. For G∈E set

    I=D P^G=D E(G,−),       B=End_E(G).

This I is injective. Dual Yoneda identifies End_E(I) with B, with
the endomorphism multiplication and right-module convention of the
ledger. In particular the algebra in (1) is B, without an opposite.
For F∈copres(I), dual Yoneda gives

    D Hom_E(F,I) ≅ F(G).

An explicit inverse to (1) is

    R(N)(X)=Hom_B(E(G,X),N).                            (2)

Indeed evaluation at G is exact, R is its fully faithful right adjoint,
and R(DB)=I. Applying R to an injective copresentation of N gives a
copresentation by I. Every such copresentation arises this way, since
R is fully faithful on add DB and preserves kernels.

The same reconstruction has a double-dual form. Regarding I as a
left B, right E bimodule, the evaluation map is an isomorphism

    F → Hom_B(Hom_E(F,I),I)        for F∈copres(I).     (3)

The Hom on the right is calculated pointwise as a right E-module.
Apply it to the projective presentation of H(F): it recovers the
original kernel F. Thus (1) is a relative double-dual reconstruction,
and the two injective terms are exactly what makes the argument work.

## Auslander recovery inside Mod(mod A)

Take E=mod A for a finite-dimensional algebra A. Its distinguished
injective can be selected intrinsically: take an additive generator I
of the finitely generated projective objects which are also injective
in Mod E. Under the given realization one may take

    I=P_{DA}=Hom_A(−,DA) ≅ D Hom_A(A,−).

To justify the intrinsic selection, a finitely generated projective
E-module is P_X. If P_X is injective, extension along P_L→P_M for
every monomorphism L→M in mod A shows that X is injective. Conversely,
for injective X, P_X is a summand of a finite sum of P_{DA}, which is
injective by dual Yoneda. Therefore these projective-injectives are
exactly add P_{DA}.

Every P_X has a copresentation by add P_{DA}, obtained from an
injective copresentation of X over A. Conversely a map between these
representables has representable kernel P_{ker f}, since mod A has
kernels. Therefore

    copres(I)=proj E ≃ mod A,       End_E(I)≅A.        (4)

Choosing a basic generator gives Morita recovery. Everything displayed
in (4) already lies in mod₁(mod A). If A is representation-finite,
identifying mod₁ E with modules over the classical Auslander algebra
turns I into its projective-injective generator. This is the usual
Morita–Tachikawa recovery, expressed without requiring a finite
additive generator of E itself.

## Reflexive recovery inside Mod(ref A)

Take E=ref A and G=A. Formula (2) reconstructs all finite A-modules:

    copres(D E(A,−)) ≃ mod A.

For X∈E, full faithfulness of E⊆mod A gives R(X)=P_X. Thus the
representables correspond exactly to ref A inside the reconstructed
module category. The conjugacy transport proved in the
[finite-support note](2026-09-13-203841-finite-injective-support-and-realization.md#conjugacy-after-finite-restriction)
also gives

    proj E = {F∈copres(I) : F → F** is invertible}.    (5)

The I used here need not be projective or finitely presented as an
E-module. For that reason Mod E is the safe ambient abelian category.

For intrinsic recovery from E alone, take the canonical minimum
representative, rather than an unspecified member of its reflexive
equivalence class. Under the established realization criterion, the
finite union Σ of the two-sided degree-0,1 injective-support labels
determines

    G=⊕_{U∈Σ} U,       I=⊕_{U∈Σ} D P^U.

Thus End_E(I)≅End_E(G) is the minimum algebra and copres(I) is its
whole module category. This makes the recovered ambient module
category intrinsic as well, up to the choices inherent in equivalence.

The common reconstruction in (4) and (5) is exactly (1). The ways of
selecting I differ: projective-injectives in the Auslander case, the
canonical two-sided finite support in the reflexive case. In the former
case every I-copresented object is representable; in the latter the
reflexive I-copresented objects are the representables.

## Literature relationship

The relative double-dual description belongs to the established
cogen¹ and faithfully balanced framework. Ma–Sauter, *On faithfully
balanced modules, F-cotilting and F-Auslander algebras*,
[arXiv:1901.07855v2](https://arxiv.org/abs/1901.07855v2), lemma
`cogen-k`, local source `Correspondences.tex` lines 623–637,
characterizes cogen¹ by the relative double-dual evaluation map in
their finite-algebra setting. Injectivity of I makes their Hom
exactness condition automatic here. The abelian-category formulation
and its application to our canonical reflexive minimum are proved
directly above; no claim is made that this assembled application or
its canonical selection is stated in that paper.

## Canonical implications

This supplies the requested common reconstruction mechanism, including
recovery of the entire ambient module category from the selected
injective. It supplements the preceding comparison of algebra outputs;
it does not change the minimum theorem or the realization criterion.
