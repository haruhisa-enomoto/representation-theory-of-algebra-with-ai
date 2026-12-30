# Rigidity of all positive Tor terms for the growing construction

Date: 2026-12-26T18:56:44+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Use either algebra A of [the growing construction](2026-12-26-185644-growing-crossed-marks.md).
The idea of examining the truncation triangle of the derived
quotient and high Tor terms comes from the lead agent /root.
The pencil and bounded-rank arguments here are by /root/fresh.

**Theorem.** Let X=X₁⊕X₂. If a finite A-module Y satisfies
Ext_A^{>0}(Y,X)=0, then for every n≥1,

    Tor_n^A(B,Y) ∈ add X.

Here B is the old quotient and the assertions hold over every
field. The theorem is necessary for every object of a left class
whose right class contains both marks.

## The three pencils

A B-module Z has four successive spaces Z₀,Z₁,Z₂,Z₃, with arrows

    Z₀  —a₁,a₂,z→  Z₁  —t₁,t₂→  Z₂  —b₁,b₂→  Z₃.

The tᵢ are the two elementary crossings from the target vertex of
H_a to the source vertex of H_b. The relations are

    tᵢ a₍₃₋ᵢ₎ = 0,       tᵢ z = 0,       b₍₃₋ᵢ₎ tᵢ = 0.

The presentation follows immediately from the two outer products.
Write Z_a,Z_b for the two Kronecker parts, and use r_a,r_t,r_b
for the generic ranks of the three pencils, meaning the rank of
the sum of the first arrow and an indeterminate times the second,
over the rational function field. The arrow z does not enter r_a.

The action of Φ on the first and third pencils is the matrix rule
F of the construction. On the middle one it is the transpose of
that rule on the transposed input. Indeed for each input label
and each matched basis pair of its image, the action on that
pair copies its old tᵢ from the target position on the a side to
the corresponding source position on the b side. Thus

    Φ(t₁) = [[t₁,0,0],       Φ(t₂) = [[0,0,t₂],
             [t₂,t₁,0],               [0,0,0],
             [0,0,0]],                [0,t₂,t₁]].

**Pencil estimate.** For a pencil x,y of generic rank r the rank
of either arrow of Fⁿ is 3ⁿr/2+O(1), with error bounded in n.
The same applies to the transposed rule.

Let J_l(x,y) be the l-by-l upper bidiagonal block matrix with
diagonal x and superdiagonal y. By row and column permutations
J_l(Fx,Fy) is J_{3l−1}(x,y) with one extra zero block row and column.
The nonzero chain uses the successive column indices

    (1,1),(1,2),(2,3),(2,1),(2,2),(3,3),(3,1),(3,2),…,(l,2),

where the first index is the original block index and the second
the index inside its triple. For J_l(Fy,Fx) the corresponding chain
for J_{3l−1}(y,x) is

    (1,1),(1,3),(2,2),(2,1),(2,3),(3,2),(3,1),(3,3),…,(l,3).

Consequently the rank after n steps is that of J_l on the original
arrows, with l=(3ⁿ+1)/2. The latter is multiplication by x+t y
modulo tˡ, up to reversal of bases. Over the power series ring
its r nonzero Smith entries have fixed finite valuations. The
rank modulo tˡ is therefore lr+O(1), as required.

## The Tor recursion and the first two possible differentials

Put C=B ⊗ᴸ_A Y and T_n=H^{−n}C. In the derived category **over A**
there is a morphism

    C → Φ C[2]

inducing isomorphisms T_{n+2} ≅ Φ T_n for n≥1. To see this use
an A-projective resolution P of Y and the two-term cone Q(P) of
Ae ⊗_{eAe} eP → P where e is the full auxiliary idempotent.
On each projective column the cokernel is B ⊗_A P and the kernel
is U ⊗_B (B ⊗_A P), by the product defining A. Taking totals gives
the triangle Φ C[1] → Q(P) → C → Φ C[2]. The functor Φ is exact.
The right projectivity of Ae over the corner gives cohomology of
Q(P) only in degrees −1,0. This proves the assertion.

For fixed i use the hyper-Ext spectral sequence over B from the
cohomology of C into Xᵢ. Its entries Ext_B^p(T_n,Xᵢ) contribute
in degree p+n, and d_j has bidegree (j,1−j) in the order (p,n).
It abuts to Ext_A^*(Y,Xᵢ) by adjunction. Only p=0 through 3
occur, by the diagonal calculation. In particular this is a
first-quadrant calculation with finite diagonals. The differential
d₂ is composition with the neighboring truncation classes

    κ_n ∈ Ext²_B(T_n,T_{n+1}).

For n≥1 we have κ_{n+2}=Φ κ_n under the indicated identifications.
Indeed this holds after inflation to A by naturality of the
two-cohomology truncation triangle, since C→Φ C[2] is an
isomorphism on that window. Inflation is injective on Ext²:
the ordinary B term in column zero and internal degree two in
the crossed bar spectral sequence cannot be hit. The spectral
sequence has internal degrees nonnegative because Φ is exact.
The edge is inflation by the ordinary bar inclusion.

We claim that the ranks of both types of d₂ stay bounded as n
grows. We give details since the dimensions of their domains and
codomains can grow exponentially. For any fixed extension class
over the target block represented by

    0 → N_b → L → S_j → 0,

the connecting map

    Hom(F_b^m N_b,Sᵢ) → Ext¹(F_b^m S_j,Sᵢ)                       (2)

has bounded rank. Its rank is the sum of the two outer Hom
dimensions minus the middle Hom dimension, all into Sᵢ after
applying F_b^m. For any input Z_b such a Hom dimension is
3ᵐ(dim Z₃−r_b/2)+O(1) by the pencil estimate, since the map to
the coordinate label is determined by a functional annihilating
the other arrow. The generic rank is additive in this particular
extension because the quotient pencil is invertible at the
generic point. Thus the leading terms cancel. Likewise, for

    0 → R_j → L → M_a → 0,

the map

    Hom(F_a^m R_j,Rᵢ) → Ext¹(F_a^m M_a,Rᵢ)                       (3)

has bounded rank. For m≥1 the extra arrow z of the image vanishes
and the same estimate applies with dim Z₁ and r_a. This time
the subobject has invertible generic pencil.

Every κ in Ext²_B(M,N) is represented by a sum of crossing terms

    Hom(M_a,R_j) ⊗ Ext¹(S_j,N_b),
    Ext¹(M_a,R_j) ⊗ Hom(S_j,N_b),

by the diagonal sequence and heredity of the blocks. Applying Φ^m
applies F_b^m on the target side and uses the dual-Hom
transformation on the source side. In particular each input
source map to R_j, in either degree, is taken by F_a^m and then
projected to the individual Rᵢ copies of F_a^m R_j. These copies
are paired with the corresponding Sᵢ copies of F_b^m S_j.
This follows either by iteration of the formula defining Φ or
by using the tensor product bases of the multiplicity spaces.

For composition with an ordinary map to Xᵢ only the first type
contributes to Ext². Indeed the other type lands in the
Ext¹(−,Rᵢ) ⊗ Hom(Sᵢ,Sᵢ) component killed by the evaluation
of Xᵢ. The surviving map factors through (2) for each elementary
tensor. For composition with a first extension to Xᵢ only the
second type contributes, since two positive target-block degrees
give zero. The resulting class is in the image of (3) for the
corresponding elementary tensor, tensored with Ext¹(Sᵢ,Sᵢ).
In this computation the first extension to Xᵢ is given on the
target block by a class in Ext¹(−,Sᵢ). This description is
injective by canceling the source evaluation in the diagonal
sequence. Compatibility with composition follows from naturality
of that sequence, or by first applying the target-block morphism
to the crossing term in the derived category. Thus both ranks
are bounded by finite sums of bounds for (2),(3). Apply this
to the two fixed neighboring classes κ₁,κ₂ and their iterates.

## The restriction on the three generic ranks

The columns p=1,2 are unaffected by d₃ or higher. The vanishing
of positive total cohomology therefore forces both their
dimensions to be bounded by the preceding rank bounds. For an
ordinary B-module Z those dimensions are

    dim Ext¹_B(Z,Xᵢ) = dim Z₂ − rank b₍₃₋ᵢ₎ − rank tᵢ,
    dim Ext²_B(Z,Xᵢ) = dim Z₁ − rank [a₍₃₋ᵢ₎,z] − rank tᵢ.

Indeed the diagonal calculation reduces to the fiber of
RHom(Z_b,Sᵢ) → RHom(Z_a,Rᵢ)[−1]. The map in degree one is
dual to the crossing coker [a₍₃₋ᵢ₎,z]→ker b₍₃₋ᵢ₎,
as follows also from the two short pencil resolutions.

Fix Z=T₁ or T₂. Apply the bounds to Φ^m Z and divide by 3ᵐ.
The pencil estimate gives

    2 dim Z₂ = r_b+r_t,          2 dim Z₁ = r_a+r_t.

Both ranks on each right-hand side are at most the respective
vertex dimension. Hence all three ranks coincide with both
middle vertex dimensions. The first pencil is generically onto,
the last generically one-to-one, and the middle generically
invertible. The images of a₁,a₂ span Z₁ and belong to ker t₂
and ker t₁ respectively. Those two kernels have zero intersection,
so these are precisely the complementary kernels. Also z=0
because both crossings kill it. On these complementary spaces
the two active tᵢ map isomorphically onto complementary spaces
in Z₂, by generic invertibility. The bᵢ on those images are
injective with disjoint images by the generic injection of the
last pencil. Since the first pencil is generically onto, the
combined map into the two source summands is onto. Thus every
T_n for n≥1 is a sum of copies of X₁,X₂ and of the two endpoint
simples L at a0 and R at b1.

## Removing the two endpoints

Between any two of these four labels Ext²_B is zero. This follows
from the diagonal sequence, using that L is injective, R projective,
Hom(L,R_j)=0 and Hom(S_j,R)=0. Thus in every consecutive
three-term cohomology window starting with T_n for n≥1, the
remaining truncation class is

    ξ_n ∈ Ext³_B(T_n,T_{n+2}).

Explicitly the negative two-cohomology part splits, and the
map from the top cohomology to its shift by one has zero
component into the adjacent cohomology. Its lift to the last
cohomology is unique since the lower triangle splits. This
description shows both that d₃ acts by composition with ξ_n
and that the class is natural in morphisms of these windows.
The latter assertion also applies after inflation, where the
two triangles still split. Consequently after inflation
ξ_{n+2}=Φ ξ_n for n≥1. Only the restrictions to source copies
of L are needed before inflation. On those restrictions inflation
on Ext³ is injective. The only possible incoming differential
in the crossed bar is precomposition with η_L, and η_L=0:
the target component of ΦL is zero and the blocks are hereditary.
Thus on L inputs the third classes themselves iterate by Φ.

The d₃ map

    Hom_B(T_{n+2},Xᵢ) → Ext³_B(T_n,Xᵢ)

is an isomorphism for n≥1. All entries have positive total degree,
there are no d₂ terms involving these entries because Ext¹,Ext²
from the four labels to a mark vanish, and there are no subsequent
possible differentials. The rank of the projection of this map
to the L-input summands of the target is bounded in n. Indeed
the restricted third classes at n=1,2 have representatives in

    ⊕ⱼ Ext¹(L,R_j) ⊗ Ext¹(S_j,(T_{n+2})_b).

On iterating and composing to Xᵢ they factor, term by term,
through (2), just as for the ordinary-map case of d₂.
But each copy of L contributes dimension two to Ext³_B(−,Xᵢ)
and Φ triples its multiplicity. The bound and surjectivity
force that multiplicity to vanish. Finally, if the multiplicities
in T_n are m₁,m₂ for the marks and v for R, those in T_{n+2}
are obtained by D and by tripling v. The displayed isomorphism
then reads

    Σⱼ mⱼ Dⱼᵢ + 3v = Σⱼ mⱼ Dⱼᵢ.

Hence v=0. This proves the theorem.
