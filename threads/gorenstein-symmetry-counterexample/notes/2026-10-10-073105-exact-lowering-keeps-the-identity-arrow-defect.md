# Exact lowering forces the identity-arrow defect to survive

Date: 2026-10-10T07:31:05+09:00
Agent: /root; constructing agent /root/regular_ext_construction
Constructing agent: /root/regular_ext_construction.
Status: proved/agent; not independently audited or owner-checked.
No algebra-engine computation or new data.

## 1. Scope of the finite-domain theorem

Use the actual D₁₅₀=C₆⊗A₂₅ objects Z_n and the bounded phantom
complex W from
[the explicit object lifts](2026-10-10-072442-explicit-undoubled-phantom-objects-in-the-fixed150-encoder.md).
Write

    V₀=(C₆e₀)⊗W,       V₁=(C₆e₁)⊗W,
    A=a⊗Id_W:V₀→V₁,
    D_a=Cone(A).

Suppose Q is an enhanced exact endofunctor of Perf(D₁₅₀), in
particular a perfect-kernel endofunctor, and there is a fixed shift s
with

    Q(Z_n)≅Z_(n−1)[s]       for every n≥1.                 (1)

Then

    Q^m(D_a)≠0             for every m≥0.                 (2)

No eventual adjunction test is assumed. Even the terminal equation
Q(Z₀)=0 is unnecessary for this conclusion. The theorem concerns
these specified Z_n, with their actual Higman matrices. It does not
assert the same result for arbitrary alternative object preimages,
nor for comparison only after localization or with unspecified
localization remainders.

## 2. A fixed finite detector and unbounded sizes

Let J_C be the radical of the four-arrow Kronecker algebra. Consider
the exact functor

    T=(C₆/J_C)⊗_(C₆)^L−

on Perf(C₆⊗A₂₅), retaining its A₂₅-module structure. Set

    b(Y)=Σ_i dim_k H^i(TY).

This integer is finite for every perfect Y. It is unchanged by a
cohomological shift and satisfies

    b(Cone(f:X→X))≤2b(X).                                 (3)

The inequality follows from the cohomology long exact sequence
after the exact functor T.

Each arrow of C₆ lies in J_C. Therefore T annihilates the cross
matrix Ĥ_n defining Z_n, and the actual projective model gives

    T(Z_n)≅(ke₁⊗W^h_n)⊕(ke₀⊗W^h_n)[1].                 (4)

In particular

    b(Z_n)=2h_n Σ_i dim_k H^i(W).                         (5)

The last factor is positive because W is nonzero.

The chosen matrix sizes h_n are unbounded. In the specified Higman
algorithm, a monomial of length d≥2 creates d−1 auxiliary copies,
so h_n≥deg(1−w_n). If these degrees were uniformly bounded, all
w_n would belong to one finite-dimensional subspace of the free
algebra spanned by words of that bounded length. But their images
r_n in R are linearly independent: evaluating coordinate n detects
the nonzero rank-one r_n and kills every other r_m. This is a
contradiction. Thus h_n, and hence b(Z_n), are unbounded on every
tail of the index set. No expanded polynomial or dimension census
is used.

## 3. Inverting one eventual arrow would bound every later witness

Assume contrary to (2) that Q^m(D_a)=0 for some fixed m. Then
Q^m(A) is an isomorphism. Write V=Q^m(V₀) and identify Q^m(V₁)
with V through that isomorphism.

After this identification, Q^m sends the four arrow blocks
a,b,c,d to Id_V and three endomorphisms U,V',T' of V. The maps
Id⊗N on V₀ and V₁ are intertwined by every arrow. Applying Q^m
and identifying the two objects therefore gives one endomorphism
N' of V, commuting with U,V',T' and satisfying (N')²=0.

The elementary matrix identities in the Higman construction hold
in every endomorphism ring, and all their factors remain invertible
unipotent matrices. They may thus be applied inside the homotopy
category after Q^m. They reduce Q^m(Ĥ_n) to

    diag((1−w_n(U,V',T'))Id_V+N', Id_V,…,Id_V).

Taking cones yields

    Q^m(Z_n)≅Cone((1−w_n(U,V',T'))Id_V+N':V→V).            (6)

Consequently (3) gives the uniform bound

    b(Q^m(Z_n))≤2b(V)       for every n.                   (7)

On the other hand, iterating the exact lowering identity (1) gives

    Q^m(Z_n)≅Z_(n−m)[ms]       for n≥m.

Their b-values are unbounded by (5), contradicting (7). This proves
the theorem. The proof uses the actual polynomial matrix identities
after an actual arrow isomorphism; it does not assume a global
right-adjoint-compatible localization.

## 4. A currently available ordinary realization that is excluded

There is a direct, limited application to the split-inclusion line
realization of canonical claim61. Its source is

[the complete split-inclusion realization](2026-10-10-055129-shifted-kernel-realization-and-complete-seed-obstructions.md),

Section4, with constructing provenance /root/adjoint_construction
and /root. We use its complete seed formula as an inherited result,
not as an independent audit.

Apply that realization to a hypothetical Q satisfying (1), allowing
the global suspension needed to realize its kernel by ordinary
modules. In the notation of that source, its return is K=Q[t],
and the copied-block right seed has, after the displayed projection,
the direct summand

    ν_(D₁₅₀)^2(D₁₅₀)[1].                                (8)

This is a generator of Perf(D₁₅₀). Finite RIGHT regular dimension
forces a power of K to kill (8). Its mortal objects form a thick
subcategory, so the same condition forces a power of K to kill
D_a. Global suspension does not change mortality, contradicting
(2). Thus this particular split-inclusion realization cannot have
a finite right regular dimension for a return satisfying (1).

This application is consistent with the source's stronger general
conclusion that its finite right side forces K to be tensor nilpotent.
The present proof identifies the specific required survivor D_a
within this new object-lift construction.

No analogous inclusion has been established for the nonsplit A₂
attachment or for the later shortcut realizations. The constructing
adjoint strand explicitly reports that their currently available
seeds do not identify this C₆ identity-arrow cone as a required
summand or as an object of their generated seed category. In
particular the nonsplit A₂ attachment removes the copied-block
generator used in (8). We do not extend the conclusion to them.

## 5. Remaining design condition

A finite exact return on these concrete Z_n must retain D_a as a
nonmortal object. A construction that insists on eventually killing
the identity-arrow defect cannot supply such a return. This leaves
open a return with a surviving coupled defect and different complete
ordinary seeds, or one that changes the chosen preimages and controls
its localization remainders explicitly.

No such return is constructed in this note, and no GSC refutation
is claimed.
