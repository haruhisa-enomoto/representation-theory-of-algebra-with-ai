# Finite reflexive type and the size of a reflexive equivalence class

Date: 2026-09-27T21:30:26+09:00
Agent: /root (Codex, GPT-6)
Status: proved/agent; direct consequences of the recorded enlargement,
idempotence and minimum theorems; not independently audited or owner-checked

## Scope

All algebras are finite-dimensional over a field k, modules are finite right
modules, and equivalences are k-linear. Write E=ref A and let s(B) denote the
number of isomorphism classes of simple B-modules. An algebra is ref-rigid
when ref B=proj B. This note isolates consequences of the existing theory;
it makes no claim of novelty in the literature or of an effective recognition
algorithm for arbitrary input algebras.

The inputs are the enlargement theorem, idempotence of reflexive completion,
the canonical reflexive-minimum theorem, and the
[automorphism-orbit classification](2026-09-13-194110-symmetries-realizations-and-next-questions.md).

## Equivalent finiteness conditions

**Proposition.** The following conditions are equivalent.

(1) E has finitely many indecomposable isomorphism classes.

(2) The finite-dimensional algebras reflexively equivalent to A form finitely
many Morita equivalence classes.

(3) The numbers s(B), for finite-dimensional B reflexively equivalent to A,
are bounded.

(4) A is reflexively equivalent to a ref-rigid finite-dimensional algebra.

When these conditions hold, the algebra in (4) is unique up to Morita
equivalence and is End_A(M) for an additive generator M of E.

**Proof.** (1) implies (2): fix one object from each indecomposable class of
E. For any equivalence ref B≃E, the image of proj B is the additive closure
of a subset of this finite set. Its additive equivalence type determines the
Morita class of B. There are only finitely many subsets.

(2) implies (3), since s(B) is Morita invariant.

For the contrapositive of (3) implies (1), suppose E has infinite type. For
each m choose pairwise nonisomorphic indecomposable nonprojective objects
X_1,...,X_m of E. The enlargement theorem gives

B_m=End_A(A⊕X_1⊕...⊕X_m),   ref B_m≃E.

The indecomposable projectives of B_m correspond to the distinct
indecomposable summands of A⊕X_1⊕...⊕X_m. Thus s(B_m)=s(A)+m, contradicting
boundedness.

(1) implies (4): choose an additive generator M of E and put Γ=End_A(M).
Then proj Γ≃E. Idempotence identifies the inclusion proj Γ→ref Γ with
the Yoneda equivalence E→ref E, so ref Γ=proj Γ. Conversely (4) implies
(1) because proj B has finitely many indecomposable isomorphism classes.
If B and Γ are both ref-rigid and reflexively equivalent to A, then
proj B≃E≃proj Γ, proving their Morita equivalence. ∎

## Minimum, maximum and possible numbers of simple modules

Let Λ=A_min be the basic reflexive-minimal algebra. If E has finite type,
put n=|ind E| and r=s(Λ). The minimum and reconstruction theorems say that
every algebra in the class is Morita equivalent to

End_Λ(Λ⊕X),

where X is a basic direct sum of nonprojective indecomposable reflexive
Λ-modules. Conversely every such X gives an algebra in the class. It follows
that the possible numbers of simple modules are exactly

r,r+1,...,n.

The compatible additive subcategories range over all subsets of the n−r
nonprojective indecomposables. Abstract basic algebra isomorphism classes
are the Out_k(Λ)-orbits on these subsets; one must not identify their number
with 2^(n−r) without accounting for that action.

In particular the class is a single Morita class exactly when n=r, or
equivalently when Λ is ref-rigid. Ref-rigidity of an arbitrary A alone does
not imply that its reflexive equivalence class is a single Morita class.

## Which algebras occur at the finite maximum?

For a finite-dimensional algebra Γ, the following are equivalent:

- Γ≅End_A(M) for some finite-dimensional A with add M=ref A;
- Γ is ref-rigid.

Necessity follows from the idempotence argument above. For sufficiency one
can take A=Γ and M=Γ. One can also insist that A be reflexive-minimal: put
A=Γ_min, and transport the regular Γ-module across ref Γ≃ref A. Its image
M generates ref A and has endomorphism algebra Γ.

Consequently finite-reflexive-type equivalence classes are in bijection with
Morita classes of ref-rigid algebras, and also with isomorphism classes of
basic reflexive-minimal algebras of finite reflexive type. This is an exact
classification by other algebraic objects, not a general structural test
for ref-rigidity or finite reflexive type.

## Canonical implications

Extend the existing symmetry-and-realization catalog entry by the equivalent
finiteness conditions and the unique ref-rigid algebra at the finite maximum.
Include the relation in the ledger's recognition-and-finiteness summary.
No manuscript change or new research campaign follows from this note.
