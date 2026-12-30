# Unbounded ranks in the tangent equation near the strict separator

Date: 2026-12-20T09:05:27+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.
Provenance: The faithfully flat pair of the matrix discovery agent suggested
retaining bounded ranks in an ordinary algebraic ultraproduct. The proof
uses the simple target of Claim 95 and the sign tests in 2026-12-20-052134.
It applies both at escape and at stabilization.

## Result

Use the basic minimum model B over algebraically closed k. Let
g_j/s_j → θ in projective coordinates with g_j integral, s_j → ∞
and θ the strict separator for (t,f). Let r_j be positive integers
with r_j/s_j → 0. Take the minimal presilting differentials

    d_j : P_{1,j} → P_{0,j}

of class g_j. These exist eventually by local integral coverage.
For each sufficiently large j take general B-maps

    u_j : B^{r_j} → P_{0,j},          v_j : P_{1,j} → B^{r_j}.

There is a nonempty open set of such choices, specified below, with
the following property for **every** sequence of choices from these
sets. Fix any stage A in F, allowing A=B. Suppress j and extend
d,u,v and both projectives to A. Every equation

    a₀ d − d a₁ = u z v,          0 ≠ z ∈ End_A(A^r),             (1)

has a solution with aᵢ ∈ End_A(Pᵢ) for all sufficiently large j.
But the minimum of rankₖ a₀ + rankₖ a₁ over all such z and solutions
tends to infinity. In particular for A=B and r=1 a right side of
rank at most dimₖ B forces arbitrarily high ranks in the tangent
equation. For growing r the assertion is simultaneous on a subspace
of dimension r² dimₖ A.

## The open choices

For any sequence l_j/s_j → θ, the minimal presilting differential of
class l_j and its projective dual are eventually injective. Indeed
write M for the cokernel and N for the k-dual of the cokernel of the
projective dual. Every nonzero quotient of M has strictly positive
l_j-weight and every nonzero submodule of N has strictly negative
l_j-weight by the presilting tests. There is no map M→B or DB→N
other than zero eventually, since B∈f and DB∈t and only finitely many
dimension vectors are involved in either image. This gives the two
injections. The same argument with the two regular modules of any
fixed stage A works after extension to A. Also (A/B)⊗_B M=0 and
Hom_B(A/B,N)=0 by the two signs on the increment, so extension
preserves presilting as in the cited transfer proof. Thus the tangent
map in (1) is surjective.

Require that the augmented differentials [d u] and the column with
entries d,v be presilting. Their classes are g_j−r_j[B] and g_j+r_j[B]
with [B] the regular projective class. These are covered eventually.
A presilting differential on the required terms exists by adding
identity summands. Its orbit is open by the tangent criterion.
Projection to d gives an open set meeting the prescribed open orbit,
and both conditions are invariant under changes of basis. This proves
nonemptiness for the specified d. Write M_j=coker d_j and
M′_j=coker d_j^∨ for projective duality (−)^∨. We obtain

    0 → B^{r_j} → M_j   → L_j   → 0,
    0 → B^{r_j} → M′_j  → L′_j  → 0                              (2)

on the left and right via u_j and v_j^∨. Here L_j and L′_j are the
augmented cokernel and the dual augmented cokernel, respectively.
Injectivity follows from the augmented tests, also after extension
to any fixed stage on passing to a tail.

## Scalar extension and pure injections

Use any nonprincipal ultrafilter on the sequence. Let K be the field
ultrapower of k, use subscript K for extension of scalars and denote
ordinary algebraic ultraproducts by a star. Finite B-projectives give
projective B_K-modules on taking ultraproducts by writing their
multiplicity spaces separately at the finitely many vertices.

We claim that F_K ⊗_{B_K} L* is flat on the left and that the
presentations of L* and M* stay monic after tensoring with every
right F_K-module. The opposite claims hold for L′* and M′*.

Define f_K on finite B_K-modules by requiring strictly negative θ
on each nonzero submodule, and t_K dually on quotients. These tests
describe the original pair over k by strict separation and torsion
decomposition. In each fixed dimension they are finite constructible
tests by the submodule Grassmannians. They again give a torsion pair
over K by transfer of decomposition and orthogonality in fixed
dimensions.

For each X∈f one has DX⊗_B F=0 by dualizing to Hom_B(F,X) and
using Claim 95. The vanishing holds at a finite stage since finitely
many generators suffice over that stage and each one dies eventually.
For X of bounded dimension one stage suffices by the increasing open
conditions DX⊗_B A=0 and Noetherianity on each representation space.
The same vanishing holds over K on f_K by the fixed dimension tests.
Consequently each finite right B_K-submodule W of a right F_K-module
has dual in t_K, since it receives no map from the dual of f_K.

Represent W in coordinates as an ultraproduct of W_j of fixed
dimension. For almost all j every nonzero quotient of D W_j has
strictly positive weight at both g_j and g_j−r_j[B], since only
finitely many dimension vectors occur. The presilting tests give
injectivity of W_j⊗_B d_j and W_j⊗_B [d_j u_j] by applying Hom into
D W_j and dualizing. These calculations pass to the ultraproduct
by the projective term decompositions. Passing to the union over W
proves the claims, using the resulting resolution by F_K-projectives
for flatness. The opposite argument uses separator −θ.

Thus the first sequence of (2) induces a pure injection

    F_K ⊗_K (k^{r_j})* → F_K ⊗_{B_K} M*.

The second gives a pure injection on the right. Indeed the induced
sequences remain exact and their cokernels are flat. Tensoring these
injections over F_K gives an injection on the tensor product of their
sources.

## Bounded ranks would kill an element in the tensor product

Assume (1) has solutions with bounded ranks along a subsequence and
take the ultrafilter there. Then z has bounded rank as well. Indeed
u and v^∨ are injective over A by (2), so

    rank z^∨ = rank (zv)^∨ ≤ (dimₖ A) rank(zv)
                             = (dimₖ A) rank(uzv).

The inequality follows by restriction to the image. Applying it also
to the dual bounds rank z by (dimₖ A) rank z^∨.

For sequences of finite left A-projectives X_j,Y_j the ultraproduct
classes of bounded-rank maps X_j→Y_j identify naturally with

    (X_j^∨)* ⊗_{A_K} Y*.

Indeed in each projective block use a fixed basis of the corresponding
corner of A. A bound on the ordinary ranks bounds the ranks of all
coefficient matrices by taking fixed vector-space entries and their
linear combinations. Bounded-rank scalar matrices are precisely finite
sums of column times row in the ultraproduct. The tensor description
is injective by testing independent rows on columns. This description
commutes with precomposition and postcomposition by arbitrary sequences
of maps.

Send (1) in this tensor description to

    (M′* ⊗_{B_K} F_K) ⊗_{F_K} (F_K ⊗_{B_K} M*)

by inclusion of the stage and the two cokernel maps. The left side
maps to zero. On the right z represents a nonzero element of

    (D(k^{r_j}))* ⊗_K A_K ⊗_K (k^{r_j})*.

This maps injectively by A_K⊆F_K followed by the tensor product of
the two pure injections. The right side therefore survives, a
contradiction. This also rules out any nonzero z with uzv=0 along
a subsequence and proves the dimension assertion.
