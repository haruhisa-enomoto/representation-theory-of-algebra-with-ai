# The category seen from an expanding orbit

Date: 2026-12-20T14:58:12+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [wild hereditary setting and notation](./2026-12-20-145636-north-south-dynamics-for-wild-quivers.md).
Write A=kQ and split the finite left modules into the preprojective,
regular and preinjective classes P,R,I. Put N=add(P∪R). Use cohomological
shifts. The abelian category

    H = add(N ∪ I[−1])  inside Dᵇ(mod A)

is the classical hereditary heart in Lenzing, [Hereditary categories](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/tilting.pdf#page=120),
Example 2.9, pp. 111–112. It has Serre duality and no simple objects.
Indeed (I,N) is a split torsion pair and this is its shifted HRS tilt.
The derived translation preserves H in both directions. In particular
projectives go to injectives in shift −1. We use this known category
to describe what a sequence of finite modules measures.

Let F be the abelian category of finitely presented k-linear covariant
functors on finite modules. Put H_M=Hom_A(M,−) in this note.
For any indecomposable preinjective or regular Y put Y_n=τⁿY.
Write Z for the Serre subcategory of functors vanishing on all
sufficiently late Y_n.

**Theorem.** Z is independent of Y and equals the subcategory of
functors G with dim G(Y_n)=o(|Y_n|). There is an exact equivalence

    Hᵒᵖ → F/Z,           L ↦ Hom_{Dᵇ}(L,−)|_{mod A} mod Z.            (1)

Every G has a corresponding L such that, from some index on,

    dim G(Y_n) = ⟨[L],Φⁿy⟩,        lim dim G(Y_n)/|Y_n| = α([L]).      (2)

In particular the numerical test at the attracting point alone recovers
the same quotient, by killing the zero-size functors. The equivalence
identifies its ordered Grothendieck group with

    (ℤ^{Q₀}, {0} ∪ {u : α(u)>0}).

The attracting point therefore determines a unique positive additive
size up to scale. The heart can have distinct classes of the same size.
There is no nonzero integer-valued additive size. Apply the statements to
the opposite quiver and use k-duality for the repelling point with
contravariant tests.

These results extend the [Kronecker calculation](../../brick-semibrick-bicompact/notes/2026-11-27-063452-coherent-ranks-and-nonrealizable-limits-of-endofinite-wild-kronecker-bricks.md)
and relate to [limits of τ-rigid modules](../../brick-semibrick-bicompact/notes/2026-11-28-123022-auslander-functors-at-a-limit-of-tau-rigid-modules.md).
Here the whole abelian quotient is identified, and the orbit can start
at an arbitrary indecomposable regular module.

## 1. Only one degree survives

For any fixed L in H, Hom(L,Y_n[j]) vanishes eventually for all
j≠0, with one threshold. For L in N the only possible extra degree is
one. For regular L and regular Y, (5) of the wild estimate proves the
vanishing. For preprojective L or preinjective Y use the trisection
and hereditary AR duality. For L=I[−1], I preinjective, the only
extra degree is −1, namely maps I→Y_n. These vanish for regular Y
and eventually for preinjective Y by directedness. The bounds also
show the vanishing for any fixed finite list of L.

Thus the functor in (1) is exact after quotienting, by the long exact
sequence. Its values are coherent since the shifted summands give
Ext¹(I,−). The evaluation dimension eventually equals the Euler
pairing. Its normalized limit is α([L]) since the directions of Y_n
converge to v₊. This is strictly positive for L≠0 by the signs on N
and I. Hence (1) is faithful.

## 2. An inverse, including morphisms

Let pM be the canonical quotient of M by its largest preinjective
submodule, so pM belongs to N. Define an additive functor on projectives
of F by H_M ↦ pM in Hᵒᵖ. For any u:N₁→M₁ the sequence

    pN₁ → pM₁ → p(coker u) → 0

is exact in H. Indeed projection p takes ordinary cokernels to
cokernels in N by its adjunction. For a map of N-objects the cokernel
in H is also the N-part of its ordinary cokernel. This follows from
the tilted cohomology of the cone, as its ordinary kernel lies in N.
Equivalently test the cokernel property against all objects of H:
there are no maps from N to I[−1].

The functor on projectives therefore extends to an exact functor
J:F→Hᵒᵖ by taking cokernels. Explicitly every G has a projective
resolution

    0 → H_{coker u} → H_{M₁} → H_{N₁} → G → 0.

The preceding exactness kills positive homology after applying J
on projectives, proving exactness by the horseshoe lemma.

Let B denote (1). The natural inclusions H_{pM}→H_M become isomorphisms
in F/Z by eventual vanishing of maps from fixed preinjectives. Thus BJ
is naturally isomorphic to the quotient functor on projectives and hence
on all objects by presentations. By faithfulness of B, J kills Z and
descends. To see the other composite is naturally the identity, use
the natural map

    Hom_Hᵒᵖ(J H_M,L) = Hom_H(L,pM) ← Hom_{Dᵇ}(L,M)

given by projection. Yoneda and the extension of J by presentations
give a natural map J(Hom_{Dᵇ}(L,−))→L in Hᵒᵖ. For L in N this is
the identity. For L=I[−1] use a projective resolution
0→P₁→P₀→I→0. The presentation H_{P₀}→H_{P₁}→Ext¹(I,−)→0
maps to the cokernel in Hᵒᵖ, which is I[−1] by the triangle
I[−1]→P₁→P₀→I. The map on H_{P₁} is the connecting map
I[−1]→P₁ itself. This proves invertibility on every summand.
It also gives (2), since an isomorphism modulo Z evaluates to
isomorphisms eventually by a roof with kernel and cokernel in Z.
The kernel of J is independent of Y.

## 3. The strict positive cone

The Grothendieck group of the bounded heart identifies with that of
the derived category by alternating cohomology. Its image is thus
the full integer lattice. The signs above give one inclusion for
the cone. Conversely suppose α(u)>0. For n sufficiently large

    z=Φ^(−n)u

is strictly positive integral, with normalized direction tending to
v₋. We find a representation of vector z with no preinjective summand.

There is a uniform ε>0 such that ⟨i,v₋⟩≤−ε|i| for indecomposable
preinjective vectors i. Indeed ⟨i,v₋⟩=−ρ β(i), and their only
limiting direction at unbounded size is v₊, with β(v₊)=D>0.
Thus ⟨i,z⟩<0 for all such i once n is large. If a representation
splits as I⊕W with dim I=i, then

    ⟨i,z−i⟩ < 0

since I is exceptional. It has a nontrivial extension by W. The
locus of such split sums is not dense: in the direct-sum morphism
from GL(z) times the two representation varieties, the fiber contains
the block base changes and the off-diagonal automorphisms of the sum.
More explicitly its dimension is at least
dim GL(i)+dim GL(z−i)+hom(I,W)+hom(W,I), allowing the first summand
to vary among representations isomorphic to I. This follows by
choosing the two block bases and then the two complementary graphs
of maps between the summands on the open where they are complementary.
Subtracting gives codimension at least
dim Ext¹(I,W)+dim Ext¹(W,I)>0. Only finitely many i fit inside z.
A general representation therefore belongs to N. Apply derived τⁿ
in H to realize u by an object.

A nonnegative functional on this ordered lattice is proportional to α
by density of rational vectors in the positive half-space. A nonzero
integral functional of this form would make 1/ρ rational by applying
Φ to a coordinate with nonzero value. A rational eigenvalue of this
unimodular integral matrix would be ±1. This excludes, in particular,
a nonzero endofinite module whose extension of all tests in Z by
filtered colimits is zero: its endomorphism lengths would give such a
functional, nonzero on the underlying-vector-space functor.
