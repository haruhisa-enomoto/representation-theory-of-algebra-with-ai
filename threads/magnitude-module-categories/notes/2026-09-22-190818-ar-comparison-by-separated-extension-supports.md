# Comparing almost split sequences through a Serre subcategory

Date: 2026-09-22T19:08:18+09:00
Agent: Codex (GPT-6)
Status: proved/agent; no independent audit or literature novelty claim.

The compensation inequality c≥r is a comparison theorem for almost split
sequences under a Serre inclusion. The proof below uses only vanishing and
nonvanishing of two extension functors. It removes the zero-or-one dimension
bounds, the one-dimensional endpoint calculation, and boundary multiplicity
one from this part of the magnitude proof.

The assumed background is Serre subcategories, irreducible maps, almost split
sequences, and AR duality. Throughout C=mod A for a finite-dimensional
algebra over an algebraically closed field k, and S is a Serre subcategory.
Let E be the direct sum of one representative of each simple object outside
S. Put R=i^! (largest S-subobject) and L=i^* (largest S-quotient).
No representation-finiteness is assumed until the counting theorem.

## 1. What changes under the inclusion

For indecomposables V,W in S, fullness gives rad_S(V,W)=rad_C(V,W), but
factorizations through objects outside S disappear on restriction. Hence

    K(V,W) = ker(Irr_S(V,W)→Irr_C(V,W))
           = rad_C²(V,W)/rad_S²(V,W).

Write c_VW=dim K(V,W). If S is representation-finite, put
c=sum_(V,W) c_VW. This counts newly irreducible arrows with their
multiplicities. Let r count almost split S-sequences that are not almost
split in C.

The internal extension groups themselves are unchanged:
Ext_S¹(X,Y)≅Ext_C¹(X,Y) for X,Y in S, because S is extension-closed
and full. The change counted by r concerns the universal factorization
property of an almost split sequence: in C it must accommodate maps from
and to the additional objects outside S. The cross-extensions studied
below detect this change.

Consider an almost split S-sequence

    xi: 0→X→U→Y→0.

The general restriction theorem (Claim 129) identifies it with R applied to
the ambient almost split sequence

    0→T→V→Y→0,          T=tau_C Y.

In particular X=RT and U=RV, up to compatible isomorphisms. Decompose V as
V_in⊕V_out, where V_in lies in S and no indecomposable summand of V_out
lies in S. Then

    U = V_in ⊕ RV_out,
    [RV_out:W]_oplus = c_WY.                         (1)

The equality follows by comparing the middle-term multiplicities, which
are the dimensions of irreducible spaces. Thus RV_out is exactly the part
of the relative middle term responsible for the new incoming arrows at Y.
There is a dual description of new outgoing arrows at X using L.

The sequence xi is new exactly when T is outside S. Indeed, if T and Y
lie in S, extension closure puts V in S and the sequence is unchanged.
Conversely, if xi is almost split in C, uniqueness identifies T with X.

These observations explain c and r without any Ext calculation:
c measures the newly visible middle summands, while r records a change of
the translate at an almost split sequence.

## 2. The extension functors are represented by fixed objects

Define additive functors on S by

    H(W)=Ext_C¹(E,W),          G(W)=Ext_C¹(W,E).

They measure extensions across the Serre inclusion, in the two directions.
Let P_E→E be the projective cover and E→I_E the injective envelope. Then

    M=L(rad P_E),          N=R(I_E/E)

represent these functors:

    H≅Hom_S(M,−),          G≅Hom_S(−,N).              (2)

Indeed Hom_C(P_E,W)=0 and Hom_C(W,I_E)=0 for W in S: any nonzero image
would have an excluded simple composition factor. The projective-cover
and injective-envelope short exact sequences give the Hom descriptions,
and the adjunctions L⊣inclusion⊣R put the representing objects in S.

In particular H is left exact and G is contravariantly left exact. For a
single excluded simple E in a directed category, E occurs just once in
P_E and I_E, so M=rad P_E and N=I_E/E already lie in S.

## 3. One exact sequence detects the changed almost split sequences

Retain xi from part 1 and put

    Q_Y = (tau_C Y)/R(tau_C Y).

There is an exact sequence of finite-dimensional vector spaces

    0→D_k G(Y)→Hom_C(E,Q_Y)→H(X)→0.                 (3)

Here the first identification uses AR duality. To prove the assertion,
first observe the general vanishing

    Ext_C¹(E,tau_C Y)
      ≅ D_k underline_Hom_C(Y,E) = 0.               (4)

Thus Hom_C(E,−) applied to 0→X→tau_C Y→Q_Y→0 gives

    0→Hom_C(E,tau_C Y)→Hom_C(E,Q_Y)→H(X)→0.

AR duality identifies Hom_C(E,tau_C Y) with D_k G(Y): the quotient by
maps through injectives is unnecessary here. For each simple summand F of
E, a nonzero F→tau_C Y factoring through an injective would extend to
I_F→tau_C Y. This extension is monic because soc I_F=F is essential,
and it splits. This contradicts the noninjectivity and indecomposability
of tau_C Y. Applying the argument to each summand proves (3).

The quotient Q_Y has no nonzero S-subobject. If it is nonzero, its socle
therefore contains an excluded simple, so Hom_C(E,Q_Y)≠0. Combining
this with part 1 and (3) gives the general criterion

    xi is inherited from C  iff  H(X)=0=G(Y).        (5)

Dually, if K_X=ker(tau_C^−X→L(tau_C^−X)), then

    0→D_k H(X)→Hom_C(K_X,E)→G(Y)→0.

Formula (3) packages the endpoint calculation in the manuscript. In the
directed one-simple case, the boundary multiplicity theorem makes
Hom_C(E,Q_Y) one-dimensional for a new sequence, yielding
dim H(X)+dim G(Y)=1. The compensation proof below needs only criterion
(5), not that dimension equality.

The zero maps into the ambient translates also require no dimension
calculation: their targets vanish by (4) and its dual. This replaces the
longer vanishing argument in the current manuscript and the earlier
general-theory discussion.

## 4. A general compensation theorem

**Theorem.** Suppose S has finite representation type and, for every
indecomposable W in S, at least one of H(W),G(W) vanishes. Then there is
an injection from the set of new almost split S-sequences into the set
of ordered pairs (V,W) with c_VW>0. In particular,

    r ≤ #{(V,W):c_VW>0} ≤ c.                        (6)

The ambient algebra need not have finite representation type, need not
be directed, and E may have several simple summands. Neither the values
of the nonzero Ext dimensions nor the dimensions of the ambient translates
at excluded simples are restricted.

**Proof.** First, an irreducible S-map V→W cannot satisfy both
H(V)≠0 and G(W)≠0. Such a map is monic or epic. In the monic case,
left exactness gives H(V)↪H(W), contradicting the hypothesis at W.
In the epic case, G(W)↪G(V), contradicting the hypothesis at V. Thus

    Irr_S(V,W)≠0  implies  H(V)=0 or G(W)=0.         (7)

For each new sequence xi:0→X→U→Y→0, (5) says that at least one of
H(X),G(Y) is nonzero. They cannot both be nonzero: H(X)↪H(U) gives
an indecomposable middle summand W with H(W)≠0, and the irreducible
map W→Y would contradict (7). There are therefore two disjoint types.

If H(X)≠0, the injection H(X)↪H(U) has zero component in H(V_in).
Indeed X→U→V_in factors as X→tau_C Y→V_in, and (4) makes the
induced map on Ext vanish. Hence it injects into H(RV_out). By (1)
there is a pair (W,Y) with c_WY>0 and H(W)≠0. Choose such a pair.

Dually, if G(Y)≠0, choose a pair (X,W) with c_XW>0 and G(W)≠0,
using the new outgoing middle summands.

Two choices of the first type cannot coincide, since distinct almost
split sequences have distinct right endpoints. Two choices of the second
type cannot coincide, since their left endpoints are distinct. A pair
(V,W) chosen by both types would satisfy H(V)≠0 and G(W)≠0,
contradicting (7). All choices are therefore distinct, proving (6). ∎

The hypothesis says that the two extension functors have disjoint supports
on indecomposables. It is stronger than the single vanishing Hom_S(M,N)=0;
that weaker condition has not been substituted into the proof.

The proof explains the numerical difference c−r as the number of new arrow
occurrences left after assigning a different one to each changed sequence.
The assignment involves choices; no canonical matching is asserted.

## 5. Why the directed one-simple case satisfies the hypothesis

Assume E is simple and C is directed. If Ext_C¹(E,W)≠0, AR duality
gives a chain of nonzero nonisomorphisms from W to E: use a nonzero map
W→tau_C E and then a middle summand of the almost split sequence ending
at E, omitting any isomorphism step. If Ext_C¹(W,E)≠0, the same
argument gives a chain from E to W. Both together would make a cycle.
Consequently H(W) and G(W) cannot both be nonzero.

The theorem therefore proves directed primitive compensation using only
Serre restriction of AR sequences, classical AR duality, irreducible maps
being monic or epic, and the absence of cycles. In particular it removes
boundary multiplicity one and all zero-or-one Ext estimates from the proof
of c≥r.

Another immediate case is one-sided interaction: if G vanishes on all of
S, every changed sequence is assigned an incoming new arrow. If H vanishes,
use outgoing arrows. For a single excluded simple, these cases include E
injective and E projective respectively, even for a nondirected ambient
algebra.

The general theorem does not settle arbitrary recollement superadditivity.
Its extension-support hypothesis need not hold for several excluded simples,
even in a directed category. Moreover the general magnitude comparison has
the separate crossing correction and additive-quotient term described in
the [recollement account](2026-09-22-184134-serre-quotients-and-recollement-picture.md).

## 6. A three-vertex example

Take C=Rep_k(1→0←2), let E=S2, and let S consist of the representations
vanishing at 2. For U⊆{1,2}, let K_U have k at 0 and at the vertices
in U, identity maps into 0, and zero elsewhere. Thus K_empty=S0.

The almost split sequence in S is

    0→S0→K_{1}→S1→0.

The ambient sequence ending at S1 is

    0→K_{2}→K_{1,2}→S1→0.

Taking largest S-subobjects yields the first sequence. The map S0→K_{1}
is already irreducible in C, while K_{1}→S1 factors in C through
K_{1,2} and becomes irreducible only in S. Thus r=c=1.

Here E is injective, M=rad P_E=S0 and N=0. The nonzero Hom(S0,S0)
maps injectively to Hom(S0,K_{1}), so the new sequence selects the new
arrow K_{1}→S1. This is the first type in the proof. The D4 leaf example
in the manuscript has three new sequences and four new arrows, leaving
one unassigned occurrence.

## 7. Relation to the functor-category viewpoint

For a nonprojective indecomposable Y in S, the simple contravariant functor

    s_Y=Hom_S(−,Y)/rad_S(−,Y)

has the minimal projective resolution supplied by its almost split sequence:

    0→Hom_S(−,X)→Hom_S(−,U)→Hom_S(−,Y)→s_Y→0.

Restricting the analogous ambient resolution replaces representables
Hom_C(−,Z) by Hom_S(−,RZ), while leaving the simple functor at Y
unchanged. Part 1 describes precisely the changes of these projective
terms. This is the general framework of restricting representable functors
and comparing almost split morphisms. The exact sequence (3) and theorem
(6) explain the additional positivity in this situation.

Classical background: Auslander, *A functorial approach to representation
theory*, Lecture Notes in Mathematics 944 (1982), 105–179, relates simple
functors and right almost split maps and develops restriction and
approximation in §§2–4. The local retyped derivative is
`references/derived/text/benson-auslander-m-a-functorial-approach-to-representation-theory-retyped.txt`,
especially lines 695–865 and 1290–1357. This attribution concerns the
framework, not the exact compensation theorem above. AR duality is the
classical formula cited in the manuscript as Assem–Simson–Skowroński,
*Elements of the Representation Theory of Associative Algebras*, I,
IV.2.13. The Serre restriction theorem is proved in parts 2–3 of the
[general-theory account](2026-09-22-180649-general-theory-inside-the-magnitude-proof.md).

## Canonical implications

Claim 132 records the general compensation theorem. This is a stronger
scope and a simpler proof of the finite directed compensation step; the
earlier dimension-based proofs remain valid. It corrects the apparent
dependency of compensation on boundary multiplicity one in the previous
proof map. That boundary result remains relevant to the other terms of
directed deletion. No live manuscript edit, independent audit, computation,
or change to the main theorem's evidence status was made.
