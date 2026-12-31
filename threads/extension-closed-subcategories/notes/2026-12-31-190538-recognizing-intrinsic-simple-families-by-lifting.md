# Recognizing intrinsic simple families by lifting against the input presentations

Date: 2026-12-31T19:05:38+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.
Question: input-simple-families

Serves: the owner's recognition question for arbitrary Artin algebras using the proposed objects and ambient morphisms. A successful test must propagate past the three-factor obstruction. A failure would indicate where additional data on longer extensions enter.

Let A be an Artin algebra over a commutative Artin ring R. Use finite left modules. Let B be a set of representatives of nonzero indecomposables. All categories to be classified are full, additive, isomorphism-, summand- and extension-closed, with the inherited exact structure.

## An input-only criterion

For each b∈B fix a projective presentation in the form

    0 → K_b --i_b→ P_b → b → 0.

Call a finite module X **separated** if there exists a nonempty family of maps f:D→X between finite modules satisfying the following two properties.

* None of the maps f has a right inverse.
* Given any f in the family, b∈B and maps a:K_b→D and c:P_b→X with fa=ci_b, there are a member f′:D′→X of the family and maps h:D→D′ and d:P_b→D′ such that

      f′h=f,     f′d=c,     d i_b=h a.                       (1)

This definition refers only to maps. For representation-finite A one can take a single f with h the identity, using a finite list of maps fixed independently of B as explained below.

**Theorem.** B is exactly the set of intrinsic simples of such a subcategory if and only if both conditions hold.

1. Every proper monomorphism between members of B has separated cokernel.
2. If X is an indecomposable outside B and every proper monomorphism b→X from a member of B has separated cokernel, then X is separated. This includes X admitting no such monomorphisms.

Only the presentations of the input objects and actual maps are used. There is no prior construction of a filtered category, no simplicity test in a computed support and no brick hypothesis.

## Why the test works

Write C for the smallest subcategory of the stated kind containing B. The proof uses the familiar equality C=add Filt(B). Indeed an extension of summands of filtered modules becomes an extension of the filtered modules themselves after adjoining split summands at both ends.

We claim

    X is separated   ⇔   X ∉ C.                               (2)

If X∉C, take all maps D→X from B-filtered modules D, using a skeleton. The zero source is allowed and no such map splits onto X. To achieve (1) form the pushout D′ of i_b along a. This is an extension of b by D, so D′ is again filtered. The pushout gives h,d,f′ as required.

Conversely fix a family witnessing separation. We show that every map g:L→X from a B-filtered module factors through some member of the family. For L=0 use nonemptiness. Write the last step of a filtration as

    0 → H --j→ L → b → 0.

By induction gj=fu with u:H→D. Lift P_b→b to s:P_b→L. Then s i_b=jv for v:K_b→H and L is the pushout of i_b along v. Apply (1) to a=uv and c=gs. The maps hu and d agree on K_b and hence give a map L→D′ through which g factors as required. If X were a summand of L, taking g a split projection would give a right inverse for f′. This proves (2), including all filtration lengths.

Every nonzero object of C contains an intrinsic simple as a subobject with quotient in C. Indeed descend through proper nonzero admissible subobjects and use extension closure for the successive quotients. Every intrinsic simple is indecomposable. If B is the simple family of any subcategory as in the theorem, the same finite-length argument shows that this subcategory is C. Its simples satisfy both tests by (2). Conversely the second test puts every simple of C in B. Any nonsimple member of B would then have a proper monomorphism from a member of B with quotient in C, contradicting the first test.

## Functor formulation

Equivalently X is separated if an additive contravariant functor F from mod A to abelian groups exists such that F(X)≠0 and

    F(E) → F(H) is injective whenever H ↪ E has cokernel in B.     (3)

Such a functor vanishes on filtered objects by induction and on their summands by additivity. For X∉C use

    F=Hom(−,X)/[C](−,X),

where [C] denotes maps factoring through an object of C. The identity of X survives. If a map E→X factors on H through some D in C, push out H↪E along H→D. The resulting extension of a member of B by D lies in C and provides a factorization of the entire map. This proves (3). One can equivalently use additive subfunctors of Hom(−,X) avoiding the identity and satisfying the corresponding implication on restrictions.

## A finite list of lifting tests in finite type

Suppose A is representation-finite. For each finite X and each subset L of the ambient indecomposable types, take a minimal right add(L)-approximation

    f_L:D_L→X.

These maps can be prepared without knowing B. Take a direct sum of copies of each Y∈L mapped by R-generators of Hom(Y,X), then remove redundant summands until right minimal. There are at most length_R Hom(Y,X) copies of each Y. Minimality follows by the Fitting decomposition, since a noninvertible endomorphism e with f_L e=f_L would allow discarding its nilpotent summand.

Then X is separated exactly when some f_L has no right inverse and every square against every i_b has a diagonal lift, i.e. (1) holds with f′=f_L and h=1. Sufficiency follows from (2). For necessity take L=ind C in the proof. Its f_L does not split onto X∉C. Push out i_b along a as above. The resulting map D′→X factors through f_L since D′∈C. Write this factorization as f_L r. Then f_L r h=f_L so r h is invertible by right minimality. The map (r h)⁻¹r:D′→D_L restricts to the identity on D_L and commutes with the maps to X. Composing with d gives the diagonal lift.

The lifting test for a given f:D→X and b is surjectivity of the linear map

    Hom(P_b,D) → Hom(K_b,D) ×_{Hom(K_b,X)} Hom(P_b,X),
    d ↦ (d i_b, f d).

Equivalently Hom(b,f) is onto and Ext¹(b,f) is injective, by the presentation. These are ordinary finite-length module calculations. A direct summand is separated only in the sense encoded by (2): a finite direct sum is separated iff at least one of its summands is separated. Thus one needs only the finite list on indecomposable targets. There are at most 2ⁿ maps per target for n ambient types. The recognition theorem additionally uses proper monomorphisms from inputs and their cokernel types. For fixed X and b there are only finitely many possible cokernel types by length, though testing realization of a type can require actual morphism data. No AR-only realization algorithm or polynomial bound is asserted.

## The controls

For the [three-factor obstruction](2026-10-10-075903-binary-input-checks-miss-a-three-factor-obstruction.md), B={R,S₂}. The existing three-factor module S₁⊕X has S₁ as a summand. In any proposed separating family for S₁ the projection factors after at most three applications of (1), forcing a forbidden right inverse. Yet no input embeds in S₁. Condition 2 rejects this family. The monomorphism test between inputs alone would miss it.

Semibricks pass by the known wide-subcategory correspondence. The [four-simple nonbrick example](2026-10-06-230434-simple-families-covers-and-lattice-obstructions.md#a-cover-can-have-two-missing-upper-simples) passes as well. Its four inputs P,Q,M,I exhaust the indecomposables of the extension-closed class where the first vertex is free over the dual numbers and the arrow is injective. Each has first-vertex dimension two, the least possible positive value in that class. Every proper input monomorphism therefore has nonzero cokernel outside the class, and every outsider is separated.

## Literature and method boundary

The local catalog, related monobrick records and a short public search for recognition of simple objects in extension-closed categories located [Enomoto's monobrick correspondence, arXiv:2005.01626v3](https://arxiv.org/abs/2005.01626v3), local TeX lines 334–354, for left Schur categories and the semibrick precedent for wide categories. The [large-module monobrick comparison](../../enomoto-questions/notes/2026-12-25-114250-monobricks-and-exact-simples-in-all-modules.md) also uses a Schur condition. Neither comparison addresses arbitrary nonbrick inputs. The lifting argument uses the familiar pushout and retract mechanism of the [small object argument](https://ncatlab.org/nlab/show/small+object+argument), and the finite-type reduction uses the right-minimality argument of Wakamatsu's lemma. The proofs here include all needed steps, including the case of a non-epic approximation. This short check located no exact unrestricted simple-family criterion of the displayed form. Priority is unverified.

## Canonical implications

The morphism-based simple-family question is answered in Artin scope. In arbitrary representation type the quantifier over families in (1) can be infinite. In finite type the singleton test makes the lifting part finite.
