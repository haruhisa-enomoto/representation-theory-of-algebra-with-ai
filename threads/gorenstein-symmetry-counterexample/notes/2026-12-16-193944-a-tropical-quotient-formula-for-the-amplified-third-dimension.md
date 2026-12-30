# A tropical quotient formula for the amplified third dimension

Date: 2026-12-16T19:39:44+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Fix the setup and notation of [the least third dimensions](2026-12-16-193753-the-least-third-extension-dimensions-of-a-union-heart.md).
For one finite stage define the truncated Euler characteristic

    δ_A(Z) = ∑_{i=0}² (−1)^i dim Ext^i_{Aᵉ}(A,Z).

Use the same complex X(D)=[W→Q₂⊕H→Q₁→Q₀], with D arbitrary
into L⊕H, L=ker(Q₂→Q₁). Take n copies of all the terms and
the two fixed differentials, allowing an arbitrary matrix of
n² differentials D in the last position. In particular H₀ is
now Aⁿ. Let h_{A,n}(M) be the least third dimension for this
family, with h_{A,1}=h_A. Use χ(Z) for the chosen Euler weight.

**Theorem.** One has

    p_A(M) := min_{n≥1} h_{A,n}(M)/n
            = lim_{n→∞} h_{A,n}(M)/n
            = max_{M ↠ Z} (δ_A(Z) − χ(Z)).                            (1)

The maximum uses ordinary bimodule quotients, including zero.
The weight is a **truncated** Euler characteristic. It need
not be linear on dimension vectors. In particular (1) is a
convex piecewise linear function of χ, using a finite set
of integral affine functions at any fixed stage and M.

For the pair category 𝓗₂ of the union take

    δ(Z) = dim Hom(Δ,Z) − dim Ext¹(Δ,Z) + dim Ext²(Δ,Z),

where Δ is the pro-diagonal and maps are in Pro 𝓗₂. The
last dimension may be infinite. Then

    pᵡ(M) := sup_{t≥s} p_{A_t}(M_t)
           = sup_{M ↠ Z in 𝓗₂} (δ(Z) − χ(Z)) ≤ hᵡ(M).                 (2)

In the finite case the supremum on the right is a maximum.
In particular for M=[U,V] it dominates the truncated Yoneda
Euler characteristic from U to V in 𝓗 minus χ(U,V), with
the same assertion after restricting U to a subobject and
passing from V to a quotient. There can be other bimodule
quotients.

Equations (1)–(2) give necessary inequalities for a lift with
no auxiliary generators or matrix variables left in them.
They do not exchange the supremum over stages with the minimum
over n, or show that n=1 suffices.

## 1. Matrix spaces and modules

Write P=Q₂⊕H, B=L⊕H, R=Aᵉ and take the matrix space

    𝓛 ⊂ Homₖ(X,Y),          X=Hom_R(P,M),          Y=Hom_R(W,M)

of precompositions by W→B⊂P. For any matrix space over our
algebraically closed field the least normalized kernel dimension
of all square block substitutions is

    c = max_{U⊂X} (dim U − dim 𝓛 U),                                   (3)

where 𝓛 U means the sum of the images. The lower bound follows
by testing Uⁿ. For the upper bound add c unrestricted rows.
Every subspace has image span of dimension at least its own.
In particular the new codomain is at least as large as the
domain. Complete by unrestricted columns to a square space.
Subspaces projecting nontrivially on the added coordinates
span the whole codomain under this space. Thus there is no
shrunk subspace. Some matrix blow-up is invertible by the
noncommutative rank theorem. Removing the columns gives
injectivity and removing the rows costs at most nc dimensions.
This proves (3), including finite attainment. Direct sums give
attainment for multiples, and by taking a bounded remainder
the same value in the limit.

For the square theorem see [Ivanyos–Qiao–Subrahmanyam,
version 6](https://arxiv.org/abs/1512.03531v6),
witness_accepted.tex lines 147–161, 201–213 and 528–540,
including the credit to Cohn and Fortin–Reutenauer. Compare
[the rectangular argument in the common orthogonal problem](../../asai-bicompact/notes/2026-11-18-124522-two-expansion-inequalities-for-finite-common-orthogonals.md#why-equality-of-the-bounds-suffices).
For the Kronecker representation on X,Y with a basis of
𝓛 as arrows, the least normalized **cokernel** dimension
in (3) is the dual tropical F-polynomial at weight (−1,1).
Indeed it is dim Y−dim X+c. See [Fei, Tropical F-polynomials
and General Presentations](https://arxiv.org/abs/1911.10513v6),
tropical-F-general-P-2-15-2023.tex lines 223–255, for the
definitions and relation with general presentations. See also
[quotient weights in the Cartan problem](../../cartan-determinant-proof/notes/2026-12-12-235306-maximum-weights-of-quotients-at-a-negative-cartan-sign.md).

The point here is to recover a formula on M itself with
the extra diagonal term. Given U⊂X let N⊂M be the sum of
the images of B under all maps in U. Then

    𝓛 U = Hom_R(W,N).

Indeed W is projective, so maps into N lift through the sum
of the maps from B. Take Z=M/N. We can enlarge U to

    U_N = { f:P→M | f(B) ⊂ N }

without changing 𝓛 U. For arbitrary N one has the inclusion
𝓛 U_N⊂Hom_R(W,N), enough for the reverse inequality in maximizing.
By projectivity of P and P/B≃Ω²_R A,

    dim U_N = dim Hom_R(P,N) + dim Hom_R(Ω²_R A,Z).

Add dim Y−dim X in (3) to obtain the maximum of

    dim Hom_R(Ω²_R A,Z) + dim Hom_R(W,Z) − dim Hom_R(P,Z).

But the first term plus dim Hom_R(Q₀,Z)−dim Hom_R(Q₁,Z)
is δ_A(Z), by the first two steps of the projective resolution.
This proves (1).

## 2. Intrinsic passage to the heart

Write G for each stage embedding. The counit Γ_G A_{t+1}→A_t
has fibre in homological degrees ≥2, as in the [finite-stage
comparison](2026-12-16-193753-the-least-third-extension-dimensions-of-a-union-heart.md#1-a-finite-stage). Hence the maps on
diagonal Ext against successive coefficients are isomorphisms
in degrees zero and one and injections in degree two. For
exterior pairs they are the maps on Yoneda Ext by the
derived tensor-Hom formula. In particular δ_{A_t} increases
weakly with t.

The pro-diagonal is the inverse system of the successive
ordinary diagonals inside 𝓗₂, using as transition the map
A_{t+1}→G₂ A_t adjoint to that counit. For a fixed coefficient
the Ext groups out of it are the direct limits of the successive
stage groups. To see this, Yoneda extensions between coherent
objects in the union are calculated at finite stages with
transition by the embeddings. Passage to a pro-source and a
constant target takes the direct limit over the source as
in [the pro-object calculation](2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md). Alternatively,
in the opposite ind-category use exactness of filtered colimits
and that coherent sources have Ext commuting with them, by the
finite-extension argument there. In the resulting double
colimit, for each stage of testing and each diagonal index
no later than that stage one may increase the diagonal index
to the testing stage. This gives precisely the cofinal system
claimed above. Thus δ is the supremum of the finite truncated
Euler characteristics, and on exterior pairs uses ordinary
Yoneda Ext in the union. In the stationary case this is also
[the diagonal formula (3)](2026-12-16-182221-periodic-complexes-in-the-pro-category-and-a-geometric-lift-criterion.md#4-the-diagonal-as-a-geometric-criterion-for-a-lift).

Every coherent quotient occurs at a finite stage and remains
a quotient. Taking suprema in (1) now proves (2), with the
upper bound from n=1. Finiteness gives attainment by integrality.
Like hᵡ the function pᵡ is additive on sums and subadditive on
short exact sequences, by (1), finite simultaneous generic
attainment for each n, and monotone limits. It is the least
quotient-monotone majorant of δ−χ.

## 3. Canonical maximizing kernels

At a finite stage and for fixed M the kernels of maximizing
quotients in (1) form a sublattice with a smallest and a
largest element. Both extremes are functorial submodules
of M. Indeed d=δ_A−χ is subadditive in a short exact sequence,
by the long exact sequence through Ext². Apply this to

    0 → M/(N∩N′) → M/N ⊕ M/N′ → M/(N+N′) → 0.

Both outer dimensions d must be maximal if the middle sum
is twice the maximum. Finite length gives the two extremes.
They commute with direct sums. A sum of maximizers maximizes
by additivity of p_A, and an extremal kernel in a direct sum
is invariant under all automorphisms, hence splits by the
two summands using distinct nonzero scalars. Each piece must
then maximize. Apply invariance to the elementary shear by
an arbitrary morphism to get functoriality. The same lattice
argument works for (2) when finite, without implying existence
of extreme elements in a category of infinite length.
