# Compatible filtration terms and refinement across self-extensions

Date: 2026-09-05T10:15:36+09:00
Agent: Codex (GPT-6)

Status: proved/agent, using Ringel's complete-chain theorem as identified
literature input. The explicit finite checks have only their stated scope.

## Scope and conventions

Let A be an Artin algebra and M a finite-length module. A submodule U is
solid when Hom_A(U,M/U)=0; write Sol(M) for the set of solid submodules.
These are exactly the torsion parts t_T(M) as T varies over torsion
classes. A brick chain filtration has proper inclusions and homogeneous
factors F_i in E(B_i)=Filt(B_i), with Hom(B_i,B_j)=0 for i<j.

The owner authorized structural theory development and natural continuations
of the field finiteness theorem, including the factorial conjecture.
This note studies which filtration terms can coexist, and when a
refinement of a brick propagates to its self-extensions.

## 1. Pairwise compatibility determines simultaneous occurrence

**Theorem.** A finite family of proper nonzero submodules of M can occur
together as terms of one brick chain filtration if and only if it can be
ordered as

    U_1 < ... < U_s

with

    Hom(U_i,M/U_j)=0 for every i<=j.                     (1)

In particular, every solid submodule occurs in some brick chain filtration.
For a finite collection of solid submodules, pairwise occurrence in brick
chain filtrations implies simultaneous occurrence in one filtration.

**Necessity.** If F_1,...,F_r are the factors of a brick chain filtration,
then Hom(F_a,F_b)=0 for a<b. Each earlier term is filtered by earlier
factors and each quotient by a later term is filtered by later factors.
Extension closure of Hom orthogonality in both variables proves (1).

**Sufficiency.** Put U_0=0, U_{s+1}=M and define

    T_i = T(U_1,...,U_i)    (1<=i<=s),
    T_0 = 0,   T_{s+1}=mod A.

Condition (1) implies Hom(T_i,M/U_i)=0: the vanishing extends from the
generators U_h, h<=i, to their quotients, sums, and extensions. Since
U_i belongs to T_i, it follows that t_{T_i}(M)=U_i.

Extend this finite chain of torsion classes to a maximal chain. Ringel,
*Brick chain filtrations*, arXiv:2411.18427v4, Section 11.1(2) and
Theorem 11.2 (source bricks5.tex, lines 1607--1655), identifies its
ordered cover labels with a complete brick chain and gives M a compatible
brick chain filtration.

To see explicitly that its terms include U_i, fix a torsion class T_i in
that maximal chain. For any labeled cover L<H, either H<=T_i or T_i<=L.
Its label belongs to T_i in the former case; in the latter case
Hom(T_i,B)=0. Thus the factors of M's compatible filtration split into
an initial group in T_i and a final group in T_i-perp. The boundary
submodule is t_{T_i}(M)=U_i, as required.

For the pairwise assertion, any two co-occurring submodules are comparable.
The family is therefore a chain. Each pair supplies the corresponding
cross-Hom vanishing, and individual solidity supplies the diagonal cases
in (1). Apply the theorem.

## 2. Every solid filtration has a compatible brick refinement

A flag 0=M_0<...<M_r=M is solid in Ringel's terminology when
Hom(M_i/M_{i-1},M_j/M_{j-1})=0 for i<j. It is solid if and only if

    Hom(M_i,M/M_j)=0 for every i<=j.

One implication follows by extension closure. Conversely, for a<b, a map
M_a/M_{a-1} -> M_b/M_{b-1} would give a map
M_a -> M/M_{b-1} by precomposing an epimorphism and postcomposing a
monomorphism. The assumed vanishing rules it out.

The theorem in Section 1 therefore shows that every solid filtration
admits a brick chain refinement. This does not say that arbitrary
refinements of its factors remain compatible: the complete-chain
construction chooses the refinements together.

Define a graph with vertices the proper nonzero members of Sol(M). Two
vertices are adjacent if, after ordering them as U<V,

    Hom(U,M/V)=0.

The simplicial complex whose faces are the cliques in this graph consists
exactly of the sets of terms that can be included in a brick chain
filtration. Equivalently, its faces are the solid flags of M. It is a
flag complex, and each maximal face is itself a brick chain filtration,
after adjoining 0 and M. A brick chain filtration need not be a maximal
face: a homogeneous factor may admit a compatible ambient refinement.

For a finite-dimensional algebra over a field, claim 8 makes this graph
and complex finite. They encode compatibility that the inclusion poset
Sol(M) alone does not record. For arbitrary Artin algebras, the theorem
still holds, but finiteness is not established here.

As a consequence, for a fixed M the following finiteness statements are
equivalent: finitely many solid submodules; finitely many actual brick
chain filtrations; and finitely many brick isomorphism classes occurring
in their types. The first implies the second because the length is bounded.
The second implies the first by Section 1, and implies the third.
The third implies the second because types have length at most length(M)
and each type determines at most one actual filtration (Ringel, Section 2.2).

## 3. The obstruction to lifting a cut through a self-extension

Fix a solid cut

    0 -> U --i--> B --q--> V -> 0,

where B is a brick and U,V are nonzero. Define the natural linear map
(or additive map in general Artin scope)

    rho_U = q_* i^* : Ext^1(B,B) -> Ext^1(U,V).           (2)

For a self-extension xi represented by

    0 -> B --j--> X --p--> B -> 0,

a lift of the cut means a submodule W of X with

    W intersect j(B)=j(U),     p(W)=U.

**Proposition.** Such a lift exists if and only if rho_U(xi)=0, and is
unique when it exists. It has W in Filt(U) and X/W in Filt(V), each with
two specified factors, and it is solid in X.

**Proof.** Let X_U=p^{-1}(U). Quotienting its extension by j(U) gives

    0 -> V -> X_U/j(U) -> U -> 0.

Its class is rho_U(xi). A lift W is precisely the inverse image of the
image of a section of this sequence. Sections exist exactly when the
class vanishes, and form a torsor under Hom(U,V)=0, so are unique.
The asserted filtrations of W and X/W follow from the resulting exact
diagram. Finally Hom(Filt(U),Filt(V))=0 by extension closure, proving
solidity.

Thus the tangent-space vanishing used in our finiteness theorem controls
uniqueness of a lifted cut, while Ext^1(U,V) contains its obstruction to
existence. The vanishing of rho_U on all self-extension classes settles
this two-copy lifting problem only; no claim about all higher iterated
extensions follows merely from that vanishing.

## 4. A sufficient condition for all iterated self-extensions

**Theorem.** If additionally Ext^1(U,V)=0, then every X in E(B) has a
unique submodule U_X such that

    U_X in Filt(U),     X/U_X in Filt(V).

These submodules are functorial in X. The submodule and quotient functors
are exact on E(B). If U and V are homogeneous of types C and D, this is
a functorial brick chain filtration of type (C,D) on every nonzero
object of E(B).

**Proof.** Set A_0=Filt(U), A_1=Filt(V). By the long exact Hom/Ext
sequences, Hom(A_0,A_1)=0 and Ext^1(A_0,A_1)=0.

Let D be the class of modules admitting a short exact sequence with
submodule in A_0 and quotient in A_1. Such a submodule is unique:
each candidate maps trivially to the quotient by the other, giving
both inclusions. The same vanishing shows that every map between
objects of D preserves their submodules.

The class D is extension-closed, and its decomposition is exact.
Indeed, for an extension 0->X->Y->Z->0 with X,Z in D, write their
parts as X_0,X_1 and Z_0,Z_1. In the preimage Y_0 of Z_0, the sequence

    0 -> X_1 -> Y_0/X_0 -> Z_0 -> 0

splits, uniquely. The inverse image of its section is a submodule of Y
which is an extension of Z_0 by X_0; its quotient in Y is an extension
of Z_1 by X_1. Uniqueness identifies it with Y's decomposition.
This also proves exactness of both functors on every such short exact
sequence.

Since B belongs to D, extension closure gives E(B) contained in D.
For an object with a B-filtration of length r, exactness shows that its
two parts have U-filtration and V-filtration length r respectively.
Both are nonzero when X is nonzero. If U and V have homogeneous types
C,D, the parts belong to E(C),E(D), and Hom(U,V)=0 implies Hom(C,D)=0
by using an epimorphism U->C and a monomorphism D->V.

This is an elementary filtered-extension argument; no novelty claim is
made for the general Hom/Ext splitting principle. Its role here is to
identify an exact sufficient condition for refinement of a rank-one
wide category through other homogeneous categories.

## 5. Explicit failure of self-extension refinement

The following example works over every field. To make the matrix
conventions explicit, use right modules over

    A = k(1 --a--> 2 --b--> 1)/J^4,

where J is the arrow ideal. Equivalently, these are left modules over
A^op. Let B be the uniserial module with top-to-socle sequence (1,2),
and let X have sequence (1,2,1,2). Then

    0 -> B -> X -> B -> 0

is nonsplit. The solid cut of B has U=S_2 and V=S_1.

A lift would have to contain two copies of S_2 as a submodule: it is an
extension of S_2 by S_2, and Ext^1(S_2,S_2)=0 for this loopless
Nakayama algebra. But X has simple socle S_2. Hence no lift exists,
so rho_U(xi) is nonzero.

In fact both Ext^1(B,B) and Ext^1(S_2,S_1) have dimension one.
For the first assertion use Omega B=rad^2 P_1 congruent to B, with
restriction Hom(P_1,B)->Hom(Omega B,B) zero because J^2 B=0.
The second follows from the single arrow 2->1. Thus (2) is an isomorphism
in this example.

The ambient refinement does change its brick types. Let C be the brick
with top-to-socle sequence (2,1). The only brick chain filtrations of X are

    (B)
    (S_2, C, S_1).

To verify completeness, X has precisely one submodule of each length.
Its solid proper submodules have lengths 1 and 3; the length-2 term
has quotient isomorphic to itself, so is not solid. Either of the
single-cut flags has a length-3 factor with equal simple top and socle.
That factor is not a brick and cannot be homogeneous: its length is
three, so a homogeneous type has length one or three; the former
would force all its simple factors equal, and the latter would make
it a brick. The two-cut flag does have the stated homogeneous factors.
The zero-cut flag is homogeneous because X is B-filtered.

This illustrates both mechanisms: a brick's internal two-factor
refinement can be obstructed on its self-extension, while a different
three-factor refinement remains available.

For comparison, the uniserial module Y=(1,2,1) has solid submodules of
lengths 1 and 2, but they cannot coexist in a brick chain filtration:
the earlier submodule and the quotient by the later one are both S_1.
Its compatibility complex is two isolated vertices. For X the two
proper solid terms are compatible, giving one edge.

## Verification and source boundary

The QPA verifier
[verify_ringel_refinement_obstruction.py](../../../experiments/paper-conjecture-resolutions/verify_ringel_refinement_obstruction.py)
checks the explicit self-extension, Hom and Ext dimensions, the complete
submodule sets of X and Y, and the compatible pairs over GF(2) and GF(3).
Its exact command, software version, conventions, and JSON manifest are
in the
[verification summary](../../../results/paper-conjecture-resolutions/ringel-refinement-obstruction.md).
The arbitrary-field assertions above have hand proofs; the finite
computation is a sanity check and does not supply field independence.

The complete-chain theorem and uniqueness by type are checked in Ringel,
*Brick chain filtrations*, arXiv:2411.18427v4, at the locators in Sections
1 and 2 above. Sections 1--4 are the deductions made here; this record
does not claim that they lack precedents elsewhere in the literature.

## Canonical implications

Record the simultaneous-occurrence criterion and its finite flag-complex
consequence as a structural continuation of claim 8. Record the Ext
obstruction and sufficient exact-refinement criterion. Preserve the
full Artin-base finiteness question and general factorial conjecture as
open. The separate distributive-module note strengthens the factorial
partial theorem.
