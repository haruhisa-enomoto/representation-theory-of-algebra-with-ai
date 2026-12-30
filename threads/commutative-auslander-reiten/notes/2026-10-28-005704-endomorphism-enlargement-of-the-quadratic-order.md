# Taking the endomorphism ring of the quadratic Segre module

Date: 2026-10-28 00:57:04 JST
Agent: /root
Status: proved/agent for the general extension and its consequences;
verified-computationally for the specified rational centralizer calculation.
Not independently audited or owner-checked. Novelty is unassessed.

## 1. The self-extension theorem allows any conductor inside the lattice defect

Keep S₀,I₀,N₀,H₀ from
[the quadratic-action note](2026-10-28-004530-quadratic-actions-and-segre-self-extensions.md).
In particular

    ann_S₀(H₀/N₀)=J₀=(a,e,cf).

Let L₀ be any homogeneous ideal contained in J₀ and containing an
S₀-regular sequence of length two. For d≥1, α∈(S₀)_d and
β∈(S₀)_{2d}, form

    R_L=S₀+L₀u ⊂ S₀[u]/(u²−αu−β),    deg u=d.

Every graded compatible action on a shift of N₀ has

    dim_k Ext¹_R_L(N₀,N₀)_d ≥ δ_d,
    δ_2=7,   δ_d=6 for d≠2.                       (1)

Over the homogeneous localization or completion of this ring, every
ungraded compatible action on N has nonzero first self-Ext.

Indeed L₀H₀⊂N₀ is precisely what the construction of the S₀-split
self-extensions in the earlier note needs. The regular pair gives the
same unique extension of each action to a quadratic endomorphism of H₀.
For a nonscalar action, every G with tr G=tr(DG)=0 still acts on the
middle lattice by the blocks iG, now for all i∈L₀. Equivalence of
extensions is still the commutator by End_S₀(N₀)_d; a regular element
of L₀ cancels when identifying these commutators. The vector spaces
and their full Hilbert identities are unchanged, giving exactly the
same count. Scalar actions still inflate the nonzero S₀-self-extensions.
The rigid gradability and indecomposable graded-model argument then
gives the ungraded assertion, just as before.

Thus the theorem depends on the lattice condition, not on the special
choice L₀=(a,e). In particular it applies to the largest permissible
ideal J₀, as well as to every other homogeneous ideal in the stated
range. It does not assert that every possible commutative enlargement
is of this form.

## 2. The complete endomorphism ring is a strict commutative enlargement

Now take the explicit rational action from Section 5 of the preceding
note:

    β=−ac−ef,    F²=β·id_H₀,    πFj=b+d,
    R₀=S₀+I₀u,  M|_S₀=N₀,     iu acts by iF.

Its full endomorphism ring is

    End_R₀(M)=S₀+J₀u,
    J₀=(a,e,cf),                                 (2)

inside S₀[u]/(u²−β). The inclusion from R₀ is strict and its quotient
is k(−3). Thus this operation really changes the final ring.

Here is the exact identification used by the
[native certificate](../../../results/commutative-auslander-reiten/segre-gluing-coefficients.md).
Extend S₀-endomorphisms of N₀ to H₀, set E=End_S₀(H₀), and let
q:H₀→H₀/N₀. The required endomorphisms are the intersection of
the two submodules of E

    ker([F,−]) ∩ ker(E→Hom_S₀(N₀,H₀/N₀)),        (3)

where the second map restricts to N₀ and then applies q. Commuting
with aF,eF is equivalent to commuting with F, since a is regular.
Macaulay2 computes this whole intersection, not only initial degrees,
and verifies that it is exactly the S₀-span of

    id, aF, eF, cfF.

The generator degrees are 0,2,2,3. The quotient of this span by
the span of id,aF,eF has Hilbert series t³ and annihilator the
homogeneous maximal ideal.

The endomorphism F is nonscalar over the fraction field: πj=0 but
πFj=b+d≠0. Hence id,F are linearly independent there. Sending
u to F embeds the quadratic algebra, and the displayed span is
exactly its subring S₀+J₀u, with multiplication inherited from F²=β.
This proves (2) as a ring identification, not just a Hilbert-series
coincidence. In particular the endomorphism ring is commutative.
The exact rational computation transports by flat field extension
to any characteristic-zero field and by localization and completion.

## 3. The operation stabilizes without removing the obstruction

Put R₁=End_R₀(M), with its natural action on the unchanged module M.
Since R₁ is commutative,

    R₁ ⊂ End_R₁(M) ⊂ End_R₀(M)=R₁.

Therefore End_R₁(M)=R₁. Repeating the endomorphism-ring operation
with this same module makes no further change.

Section 1 applies with L₀=J₀ and d=1, so

    dim_k Ext¹_R₁(M,M)_1 ≥ 6.

No direct Ext computation over R₁ is being claimed; this is the
proved trace-and-Hilbert lower bound. The coefficient module N₀
is indecomposable after localization and completion, because its
S-endomorphism ring is local. Therefore a further direct-summand
extraction from this unchanged M cannot evade the conclusion either.

The initial ring and module had first regular-target Ext zero and
a length-16 second regular Ext. Taking End changes the ring, and
no preservation of those regular-target Ext groups is inferred.
The surviving first self-Ext already excludes the resulting pair.

## Canonical implications

The single-copy quadratic exclusion now covers every homogeneous
conductor ideal inside ann(H₀/N₀) that contains a regular pair.
The explicit chain

    coefficient module → quadratic action → End_R(M)

produces a strict commutative ring enlargement, but its endomorphism
closure stabilizes and leaves actual first self-extensions. Continuing
this chain requires a module change, a different lattice or a ring
operation outside the proved conductor scope. This is a construction
obstruction, not a resolution of ARC for all modules over these rings.
