# Recognition by completeness and dense–codense maximality

Date: 2026-10-18T22:04:11+09:00
Agent: Codex /root
Status: proved/agent; not independently audited or owner-checked

## Scope

This note gives a categorical reformulation of the existing recognition
theorem in response to the request for a more natural replacement for
its selected four-term kernel condition. It does not simplify the
condition into a finite algorithm or claim literature novelty.
No manuscript changes are made.

Throughout, categories are essentially small, Hom-finite, additive,
idempotent complete and k-linear. Write P_X=C(−,X), P^X=C(X,−), and
F*(X)=Nat(F,P_X), with the opposite formula for covariant functors.
All natural transformations are k-linear.

## The representability formulation

Use the finite injective support condition from the
[recognition theorem](2026-09-13-203841-finite-injective-support-and-realization.md).
It requires the first two minimal injective terms of every representable
on both sides to be finite sums of standard injectives, with one common
finite set Σ of indecomposable labels across all representables.

The second condition can be written as follows:

> Every functor F:C^op→Vect_k such that F and F* are pointwise
> finite-dimensional and the canonical map F→F** is invertible
> is representable.

Equivalently, Yoneda C→ref_lf C is an equivalence. The existing theorem
says precisely that this condition together with finite injective
support is equivalent to C≃ref A for a finite-dimensional k-algebra A.
The minimum algebra is End_C(⊕Σ).

The change from ref_fp to ref_lf is essential. Finite presentation is
not built into this representability axiom. A locally finite reflexive
functor with non-finitely-presented conjugate can detect an omitted
object even when C is already fixed by ref_fp. The
[Kronecker example](2026-09-13-225050-algebra-representatives-and-finite-injective-support-obstruction.md)
has finite injective support and is fixed by ref_fp, but fails this
stronger axiom.

## An equivalent maximality formulation

For a fully faithful k-linear functor i:C→E, say that i is dense and
codense if both restricted Hom functors

    E→Mod C,          Y↦E(i−,Y),
    E^op→Mod(C^op),   Y↦E(Y,i−)

are fully faithful. No finite-presentation requirement is imposed.

**Proposition.** Suppose C has finite injective support. The following
are equivalent:

1. C≃ref A for a finite-dimensional k-algebra A.
2. Every pointwise finite-dimensional reflexive functor whose conjugate
   is pointwise finite-dimensional is representable.
3. Every fully faithful dense and codense k-linear functor C→E into
   another category with the standing hypotheses is an equivalence.

Thus the diagram condition can be replaced by: C admits no proper
Hom-finite enlargement in which it remains both dense and codense.

**Proof.** The equivalence of (1) and (2) is the existing finite-support
recognition theorem. We prove the maximality interpretation directly.

Assume (2), and take i as in (3). For Y∈E put
F_Y=E(i−,Y) and H_Y=E(Y,i−). Density identifies, by composition,

    F_Y*(X)=Nat(F_Y,P_X) ≅ E(Y,iX)=H_Y(X).

Codensity similarly identifies H_Y* with F_Y. These identifications
are the composition pairings, so the resulting map F_Y→F_Y** is
the canonical evaluation. Hom-finiteness of E makes both functors
pointwise finite-dimensional. By (2), F_Y≅P_X for some X∈C.
Full faithfulness of the nerve then gives Y≅iX. Hence i is an
equivalence. This implication does not need finite injective support.

Conversely, finite injective support gives

    L=ref_lf C ≃ ref End_C(⊕Σ).

In particular L is Hom-finite and satisfies the standing hypotheses.
The Yoneda embedding j:C→L is dense: its nerve identifies an object
F of L with F itself in Mod C. It is also codense: its conerve is
F*, and conjugation is a fully faithful duality on reflexive functors.
Apply (3) to j. Its essential surjectivity says exactly (2). ∎

## Relation to existing terminology and the manuscript

Full, faithful, dense and codense functors are called adequate in
Avery–Leinster, *Isbell conjugacy and the reflexive completion*,
Theory Appl. Categ. 36 (2021), 306–347. Checked source:
`references/items/arxiv/2102.08290v2/source/icrc6_bis.tex`,
lines 1430–1437 and 1582–1586. Their treatment there is explicitly
unenriched (1423–1428); the k-linear argument above is supplied
directly, rather than attributed to that theorem without qualification.

The manuscript's maximality statement requires finite presentation
of both restricted Hom functors. Dropping that requirement while
retaining Hom-finiteness is a stronger condition. This is why the
proposition is not another expression of ordinary ref_fp-rigidity.

Finite injective support is used to ensure that L itself is Hom-finite
in the converse. It must not be suppressed: ref_lf need not preserve
Hom-finiteness on arbitrary Hom-finite categories, as shown in the
[iteration note](2026-09-13-211653-locally-finite-reflexivity-without-finite-support.md).

The representability or maximality formulation is conceptually simpler
than the selected-kernel test, but has equivalent strength. A simpler
criterion involving only familiar finiteness or homological conditions,
without a completeness or maximality requirement, is not established here.

## Canonical implications

Claim 12 gains the equivalent dense–codense maximality characterization.
Its realization scope, minimum algebra, and evidence status are unchanged.
The four-term condition remains a concrete way to test the completeness
requirement. No computation or data output is involved.
