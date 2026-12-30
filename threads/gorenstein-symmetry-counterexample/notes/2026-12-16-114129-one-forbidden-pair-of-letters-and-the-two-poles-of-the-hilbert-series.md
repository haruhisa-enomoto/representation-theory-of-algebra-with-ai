# One forbidden pair of letters and the two poles of the Hilbert series

Date: 2026-12-16T11:41:29+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Consider the [coherent category 𝓗 obtained by inverting the embedding](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md).
Write A for the ordinary five-level algebra, F for its exact embedding,
p for the source and e_p for its idempotent. Let B=T_A(F A) in internal
degree one, so 𝓗=qgr B, using finitely presented graded **left**
modules modulo finite-dimensional ones. Put

    D = e_p B e_p,          τ = σ+2,        λ+1/λ = τ,        λ>1,

where σ is the sum of the common multiplicities away from p. Thus
D₀=k. Put b=dimₖ(Ae_p)−τ.

**Theorem.** D is a connected graded left coherent Koszul algebra.
It has a quadratic Gröbner basis and is finite free on the left over
the subalgebra

    S = k⟨u,c₁,…,c_σ,e⟩/(e u).

There are τ displayed letters and b further letters. All have degree
one. The following words, including the empty word, form a basis of D.

* The adjacent pair e u is forbidden.
* A further letter, if present, can occur only as the last letter.

The product of a further letter with any letter is a linear combination
of the allowed words of length two. These coefficients carry the
matrix data. In particular

    H_D(t) = (1+b t)/(1−τ t+t²),             qgr D ≃ 𝓗.               (1)

The equivalence respects the shift (1). For any finitely presented
graded left D-module M its Hilbert series is rational and the Laurent
polynomial

    P_M(t) = (t⁻¹−τ+t) H_M(t)

determines its [Bridgeland central charge](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md) by

    Z(M) = P_M(λ) + i P_M(λ⁻¹).                                     (2)

For an object of 𝓗 different from zero both poles of H_M are genuine.
The pole seen by positive growth gives rank. The reciprocal pole outside
the disc of convergence gives the other coordinate needed for stability.

The one forbidden pair is related to the noncommutative projective
line for the τ-Kronecker quiver by a flat specialization of a single
relation. There is also a restriction on this connection. In every
Veronese of D, any degree-one subalgebra over which that Veronese is
finite on the left has only degenerate quadratic relations in its
generating space, with a common nonzero left contraction killing them
all. We give both statements precisely in §5.

## 1. The source and its path operators

A degree-one element of D is a path combination in
e_p(F A)e_p=⊕_i e_i A e_p=Ae_p. The p-coordinate of F is the sum
of the input spaces. For any finite A-module X put

    M_X = e_p(B ⊗_A X),       (M_X)_j = (F^j X)_p       (j≥0).

Multiplication by a degree-one element acts at that step by the
corresponding column of paths from p into the various vertices on
F^j X. Indeed the identification C⊗_A Y=F Y, C=F A, sends the
degree-one element tensored with y∈Y_p to precisely these evaluations.

Choose u the identity path at p. For each common position at a vertex
different from p, take c_i the sum over all input labels of the units
from p to that position. Finally take e the sum of all units from p
to the extra position at each vertex other than p, on its own label.
These are the units before any exchange of coordinates in Part 3 of
the [simplified proof](2026-12-12-gorenstein-symmetry-simplified-proof.md).
They are independent: evaluate on the F-images of the simples where
the common positions are separate, the extra term is visible, and u
keeps the p-position. For every Y, their maps on F Y from the common
source ⊕Y_i to ⊕(F Y)_i are as follows:

    u             identity into the source summand,
    c₁,…,c_σ      identities into the separate common summands,
    e             projection onto ⊕_{i≠p}Y_i in the extra summands.

Thus e u=0, since u on Y has image exactly Y_p in ⊕Y_i. Apply to
X=Ae_p to see the relation in D itself. From degree j≥1 to degree
j+1 in M_X the images of the τ maps sum directly to the target,
u and the c_i act injectively, and the kernel of e is exactly the
image of u from the preceding degree. This proves the recursion

    m_{j+1} = τ m_j − m_{j−1},          m_j=dim (M_X)_j,     j≥1.    (3)

The same argument proves a basis statement with no dimension estimates.
For X=Ae_p, M_X=D. Complete the displayed degree-one elements to a
basis with b further elements. If the permitted words are a basis in
degree j≥1, the words beginning with u form the basis of the image
of u from degree j−1. Prepending a displayed letter now gives a basis
in degree j+1 exactly when we leave out e on that image. This proves
the asserted normal words by induction. In particular the displayed
subalgebra has precisely the one defining relation and

    D ≃ S ⊕ S(−1)^b                         as left S-modules.

Here M(1)_i=M_{i+1}. Formula (1) for H_D follows. In this construction
b>0. For instance the separate label units from p already give more
independent paths than the displayed sums.

Order the letters with the b further ones largest. For degree-lexicographic
order the relations replacing a further letter followed by any letter,
together with e u=0, strictly decrease the word. The surviving words
are already independent in D. This proves the quadratic Gröbner
assertion, including confluence.

For a direct Koszul check filter the reduced bar complex in each
internal degree by the concatenated word in this order. The associated
graded differential removes a cut exactly when the merged word is
permitted. For a fixed nonempty word a cut is compulsory at every
forbidden adjacency, and optional at the others. The complex of subsets
of the optional cuts, with signed removal, is contractible if there
is any optional cut, by insertion of a fixed such cut. Otherwise it is
a single term in homological degree the word length. The filtration
is finite in each internal degree. This proves diagonal Tor, hence
Koszulness. In fact the series of the Betti numbers of k is

    (1+τ t+t²)/(1−b t),

by the same count of words with every adjacency forbidden. Thus D has
infinite global dimension although B in the larger presentation has
finite global dimension.

## 2. Coherence and the idempotent

First S is graded left coherent. For a degree-preserving map between
finite sums of graded free shifts, take a kernel element of degree
larger than the largest source generator degree plus one. In each
coordinate group the normal words by their first letter. Removing
that letter gives a tuple of words of positive lengths. Under the
given map the products append fixed words on the right, so each
nonzero term in the image of this tuple keeps its first letter.
In particular restoring the removed letter creates no new forbidden
pair. Terms with different removed letters could not have cancelled
one another. Thus each tuple after removal is itself in the kernel.
The kernel is generated in bounded degrees and the graded pieces are
finite. This proves the claim. Since D is finite graded free as a left
S-module, the kernels of finite graded free maps over D are finitely
generated already over S, and D too is graded left coherent.

Here is the useful tail formula over S. In (3), let V=X_p and
W=⊕_{i≠p} X_i. As graded S-modules,

    (M_X)_{≥1} ≃ ((S/S e) ⊗ₖ V ⊕ S ⊗ₖ W)(−1).                      (4)

Indeed at the first step e kills exactly V, and subsequent steps have
the direct image and kernel description of §1. Thus M_X is finitely
presented over S. The discarded finite-dimensional module is finitely
presented since the positive ideal of S has finitely many generators.
In particular e_p B=M_A is finitely presented on the left over S,
hence also over D: a finite graded free D-presentation through the
first surjection has kernel finitely generated over S by coherence.

On the other side B e_p is finitely generated as a right D-module by
Ae_p. Indeed F Y is generated over A at p, by the individual incoming
units. Apply this to F^j(Ae_p) at each j≥1. Also B/B e_p B is finite-
dimensional, since B₁ is generated at p and B is generated by A,B₁.
Now restriction by e_p takes finitely presented modules to finitely
presented modules and is exact. Its left adjoint B e_p ⊗_D− preserves
finite presentations and takes finite-dimensional objects to finite-
dimensional ones. The unit is invertible. The kernel and cokernel of
the counit are finitely presented and killed by e_p, hence finite-
dimensional. In particular after applying the quotient on the B-side,
the left adjoint is exact: its failure of exactness is finitely presented
and killed by e_p. These functors descend to inverse equivalences of
the two qgr categories, proving (1).

## 3. Two evaluations on a single Hilbert series

In (3) the initial values are m₀=p(X), m₁=r(X), where p(X)=dim X_p
and r(X)=dim X. Consequently

    (1−τt+t²) H_{M_X}(t) = p(X) + (r(X)−τp(X)) t.

Multiplying by t⁻¹ and evaluating at λ and λ⁻¹ gives r(X)−λp(X)
and r(X)−p(X)/λ respectively. The projective category calculation and
§2 say that every object in qgr D is represented by some M_X(−j).
A grading shift by one multiplies the Hilbert series by t⁻¹ and the
two evaluations by λ⁻¹ and λ respectively. Isomorphic objects in
the quotient change the series only by a Laurent polynomial. Such an
error gives zero after multiplication by t⁻¹−τ+t and evaluation at
either root. This proves rationality and (2). The imaginary coordinate
is strictly positive for a nonzero object, and the two evaluations are
algebraic conjugates. Hence neither pole cancels.

Equivalently, consider the homomorphism recording the eventual Hilbert
series, with Laurent polynomials discarded. Its image is the full
integral lattice of numerators modulo the denominator, since the
degree-zero labels give p=1,r=1 and p=0,r=1, and its kernel on
K₀(𝓗) is the group of infinitesimals for rank. In the original Euler
case it is also the radical of the Euler pairing of 𝒱.
The [periodic point zeta function](2026-12-16-111717-periodic-points-torsion-linking-and-entropy-in-the-ordinary-cartan-group.md#4-three-growth-calculations)
of the torus automorphism is just (1−t)² H_S(t).

## 4. Forgetting the coefficients destroys Harder–Narasimhan filtrations

There is an exact faithful functor

    qgr D → qgr S

given by restriction. It preserves finite presentations by left
freeness of finite rank, and detects finite total dimension. The target
has a simple description. Take finite-dimensional pairs (U,W), with
all pairs of linear maps as morphisms, and form their direct limit under

    (U,W) ↦ (U⊕W, (U⊕W)^σ ⊕ W).                                   (5)

Here the functors on maps are the same direct sums. Equivalently take
pairs at all stages, identify an object with its next image, and take
the direct limit of the Hom spaces at common stages. The transition
has dimension matrix

    g = [ 1   1 ] .
        [ σ  σ+1]

This is qgr S. To see this, use

    ((S/S e) ⊗ U ⊕ S ⊗ W)(−m−1)

at stage m≥0, starting in degree m+1. Discarding that first degree
gives the object for (5) at the next stage, by the normal words. The
image of u gives the first component. A degree-preserving S-map at
a common start is a linear map on U⊕W preserving U, the kernel of e
in that degree. After one step its map at the new start is block
diagonal, since it respects the images of u, the c_i and e separately.
A block diagonal map then induces (5) at every further step. Maps in
the quotient are computed on tails as for B. Finally the tails of free
modules have this description. Restrict a finite free presentation to
late degrees and go one step further to make the map block diagonal.
Its cokernel has the required form. This proves the description.

Every short exact sequence there splits, since this is true for pairs
and kernels and cokernels are computed at a common stage. The endomorphisms
of each nonzero object have infinite dimension, since the maps on Hom
are injective and both dimensions in (5) grow without bound. On K₀ the
restriction from 𝓗 is exactly the map to the two torus coordinates

    X ↦ (p(X), r(X)−p(X))

by (4), using the integral inverse of g to identify all stages. The
twist acts by g. The same two evaluations (2) are defined on qgr S
by the tail description, and the imaginary part is again strictly
positive on nonzero objects. But **no nonzero object admits a
Harder–Narasimhan filtration for this charge**. Indeed at each sufficiently
late stage m it has a direct summand (k,0). In the initial coordinates
the real and imaginary parts of its charge are

    (1−λ) λ^m,                    (1−1/λ) λ^(−m).

Their phases tend to 1, which is never attained. In a Harder–Narasimhan
filtration the phase of the first factor bounds all subobject phases
from above. This shows precisely where information is lost by keeping
just the multiplicities.

## 5. A degeneration from the Kronecker quiver, and a limit on lifting it

For comparison put a single relation on the same τ letters over k[s]:

    e u + s (u e + Σ_i c_i²) = 0.

In degree-lexicographic order with e largest, the leading word e u has
no self-overlap. Normal words avoiding it are a free k[s]-basis, since
all disjoint reductions commute. At s=0 we have S. At s=1 over an
algebraically closed field of characteristic different from two this
is the relation Σ x_i² under a linear change of basis. The bounded
derived category of qgr of this latter algebra is equivalent to that
of finite-dimensional representations of the τ-Kronecker quiver by
[Minamoto](https://arxiv.org/abs/math/0702861v2), local TeX
`arxiv-source.tex` lines 151–170. The relation is invariant under
reversal, so the module side causes no change. See also
[Piontkovski](https://arxiv.org/abs/math/0606279v2), local TeX
`arxiv-source.tex` lines 378–406, for the noncommutative projective line.
The flat family here concerns the homogeneous algebra S. It makes no
flatness assertion for the projective categories or deformation claim
for D.

In fact the degeneration in the displayed subalgebra is forced in
the following sense. Let m≥1. For **any** vector subspace V of D_m
generating a subalgebra over which the m-th Veronese of D is finite
as a left module, there exists a nonzero functional χ on V with

    ker(V ⊗ V → D_{2m}) ⊂ ker(χ ⊗ id_V).

In particular no nondegenerate quadratic form on such a generating
space can be a relation, even after passing to a Veronese.

Write U_p for evaluation at p on A-mod. Each x∈D_m gives by left
multiplication a natural map U_p→U_p F^m. There is also a natural
projection U_p F→U_p selecting the old p-component. Iterate it on
the outside m times to obtain a retraction U_p F^m→U_p split by u^m.
After projection the map given by x is a scalar χ_m(x), since U_p is
represented by Ae_p and e_p A e_p=k. On evaluating at F^j(Ae_p), this
says that the projection D_{m+j}→D_j sends x y to χ_m(x)y for every
y∈D_j. Composing the projections gives a graded surjection

    D → k[t],             x ↦ χ_m(x)t^m      (x∈D_m),

since χ₁(u)=1. On V the functional χ_m cannot vanish, for then the
polynomial quotient of the Veronese would be finite over k. The
projection D_{2m}→D_m gives the claimed annihilation with χ=χ_m|_V.

The same quotient gives a cyclic graded left module of dimension one
in every nonnegative degree. It is not finitely presented by §3. Thus
it supplies a point module in the graded module sense, without giving
a simple object in the coherent category.
