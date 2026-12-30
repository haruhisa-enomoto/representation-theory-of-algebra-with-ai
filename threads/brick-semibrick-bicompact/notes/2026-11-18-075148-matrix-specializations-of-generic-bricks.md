# Matrix specializations of generic bricks

Date: 2026-11-18T07:51:48+09:00
Agent: OpenAI Codex
Status: proved/agent, not independently audited or owner-checked

Let A be a finite-dimensional algebra over an algebraically closed field k of
any characteristic. Use left modules. A generic brick G is infinite-dimensional
over k, with D = End_A(G)^op a division algebra and r = dim_D G finite.
Write F_g for the free skew field on g noncommuting generators over k.

**Theorem.** If D embeds as a unital k-algebra in Mat_q(F_g) for finite q,g,
then A has an infinite semibrick of one finite dimension. More generally, an
embedding of D in an ordinary ring ultraproduct of matrix algebras over k
implies the existence of an infinite semibrick, with no dimension bound
asserted. The embeddings preserve the given copy of k.

**Strict wildness criterion.** A is strictly wild if and only if it has a
generic brick with D isomorphic over k to F₂, the free skew field on two
generators. More generally, D isomorphic to F_g for any finite g ≥ 2
suffices. Here strict wildness means a k-linear fully faithful exact
representation embedding of the finite-dimensional modules over k⟨u,v⟩.
The embedding built below is given by a bimodule of finite free right rank.

## Finite identities controlling homomorphisms

Choose a right D-basis of G, write S = End_D(G) = Mat_r(D), and let ρ:A → S
be the action. Restriction from left S-modules to left A-modules is fully
faithful. Indeed, all left S-modules are sums of G, and End_S(G) = End_A(G)
consists of the right multiplications. Every map G → G^(J) has finite support:
all its nonzero coordinates are invertible, so each is nonzero on one fixed
nonzero vector of G. Taking products over source summands proves full
faithfulness on arbitrary sums. In particular S ⊗_A S → S is an isomorphism
(the counit of extension and restriction on S).

For any finite list of elements b in S, choose finite expressions witnessing

    b ⊗ 1 − 1 ⊗ b = Σ (uρ(a) ⊗ v − u ⊗ ρ(a)v)                 (1)

in S ⊗_k S. Such expressions exist by the presentation of S ⊗_A S as a
quotient, absorbing scalar coefficients into u. Only finitely many u,v
and a occur. This gives a finite system of polynomial identities over k
as follows. Include the matrices of a basis of A, its multiplication table
and unit, the selected b, and the matrices occurring in (1). In the finite
k-span of all factors on either side of (1), choose a basis. Express each
factor in that basis, including the indicated products and 1. Impose those
linear identities and product identities as matrix equations on unknown
entries. Expansion in the tensor square of the chosen basis gives identical
scalar coefficients on both sides of (1).

A solution in matrices of scalar size m gives a representation of A on
k^(rm). For any two solutions i,j, even of different sizes, every
A-homomorphism H from the first module to the second satisfies

    b_j H = H b_i.                                              (2)

Indeed, send each pure tensor of basis elements p⊗q to p_j H q_i.
The terms on the right of (1) cancel by A-linearity. This argument
specializes only finite identities. It requires no homomorphism from
the whole division algebra D to a finite matrix ring.

Take b = s I_r, where s belongs to D outside k. Such an s exists because G
has infinite k-dimension. For every λ in k the element s−λ is invertible.
Solutions in which the evaluated b have disjoint spectra give A-modules
orthogonal in both directions, by (2) and the coprimeness of their
characteristic polynomials. An infinite pairwise orthogonal collection of
nonzero finite modules yields an infinite semibrick. For each X take the
image B of a nonzero endomorphism of least rank. For a nonzero endomorphism
f of B, composing the quotient X → B, then f, then the inclusion B → X
shows that f has full rank. Thus B is a brick. Since B is both a submodule
and a quotient of X, every cross-map between the chosen bricks would give
a cross-map between the original modules. If the dimensions of the X are
bounded, infinitely many of these bricks have the same dimension.

## Two specializations of the identities

For an ultraproduct embedding, lift all entries in the finite system to
sequences of matrices. Each finite set of required identities holds
simultaneously on a set in the ultrafilter. Inductively add to the system
two-sided inverses for s−λ for each eigenvalue λ of the finitely many
previously chosen b. All these inverses exist in D. Choosing an index
in the new intersection gives another solution disjoint in spectrum
from every previous one. This proves the semibrick assertion in this case.

For an embedding in Mat_q(F_g), express the finitely many entries of the
construction, now q-by-q matrices over F_g, by noncommutative rational
expressions. On their common domain they satisfy all the finite identities.
We use the matrix-evaluation description of F_g over k, including equality
on common domains and nonempty open domains at sufficiently large sizes.
See Kaliuzhnyi-Verbovetskyi and Vinnikov,
[arXiv:1003.0695v2](https://arxiv.org/abs/1003.0695v2), Section 2,
source lines 250–275 and Proposition 2.2. The argument below needs only
that each expression has a nonempty domain: block repetitions and finite
intersections of dense open subsets give a common size. Evaluation respects
direct sums by the rules for addition, multiplication and inversion.

Make one evaluation at size m and let E be the finite spectrum of b there.
At a possibly different size evaluate the system together with rational
expressions for the entries of (s−λ)^(-1), for all λ in E. This second
evaluation has spectrum disjoint from E. Pass to a common multiple n of
the two sizes by repeating the two tuples as diagonal blocks. They belong
to the same irreducible open domain U in Mat_n(k)^g of the original
expressions. The evaluated b is a regular matrix function on U.

The characteristic polynomials of the two b-values are coprime. Consequently
no λ in k is an eigenvalue at every point of U. For each finite set of
eigenvalues the subset avoiding them all is nonempty open by irreducibility,
and has a k-point. Induction gives an infinite sequence of tuples in U with
pairwise disjoint spectra. This argument works over countable algebraically
closed fields as well. The resulting A-modules have common dimension rqn.
The least-rank construction above proves the first assertion.

There is also a division-algebra version. If D embeds in an ultraproduct
of division k-algebras finite over their centres, the fixed-dimension
conclusion holds. For commutative D this is the earlier [Claim 14](../CLAIMS.md#14-brick-continuity-and-commutative-generic-bricks).
Otherwise select s,t with nonzero commutator. At a single index impose
the finite system (1) for b=sI_r together with an inverse to [s,t].
In that centrally finite division algebra the value of s is outside k.
In a matrix splitting over an algebraic closure of its centre its spectrum
therefore avoids *every* λ in k, since s−λ is a unit already in the division
algebra. The finitely many matrix entries of this solution generate an
integral finite type commutative k-algebra C. Its k-points give finite
matrix models of the same size. For every λ the determinant of b−λ is
nonzero in C. The complement of finitely many such determinant zero sets
contains a k-point. The same induction gives the required bounded family.

## The free division algebra itself

Suppose D = F_g, g ≥ 2. Include in (1) all matrix units of S and the scalar
matrices z_i I_r for the g free generators. Let U consist, in all finite
sizes, of tuples where every expression in this finite construction is
defined. A tuple represents a k⟨z₁,…,z_g⟩-module V. Map it to the
A-module on V^r obtained by evaluating ρ. This is a fully faithful functor
on U. A homomorphism between evaluated A-modules must commute with the
matrix units in the sense of (2), so is diag(h,…,h). Applying (2) to the
z_i forces h to be a tuple intertwiner. Conversely these intertwiners
commute with evaluation of all expressions, by induction including the
inverse step. The functor is exact on short exact sequences with terms in U.
The domain contains extensions of its objects, since rational evaluation on
simultaneously block triangular inputs has the evaluated diagonal blocks at
every step, and inversion is allowed whenever both diagonal blocks are units.

Choose a common size m ≥ 2 at which U is nonempty (repetition suffices).
It contains two nonisomorphic simple tuples V,W. Generating Mat_m(k) is
an open condition, tested by a basis of words, and occurs for a diagonal
matrix with distinct entries and a cyclic permutation matrix. Each orbit
has dimension at most m²−1, whereas the open domain has dimension gm².
Distinct simples are Hom-orthogonal. For the free algebra, extensions
of V by W are parametrized by g arbitrary upper off-diagonal blocks
modulo the changes of splitting h:V → W. The kernel of the change-of-
splitting map is Hom(V,W)=0. Thus Ext¹(V,W) has dimension (g−1)m² ≥ 3.

Fix three independent extension classes, represented by g-tuples η₁,η₂,η₃
of maps V → W. A three-Kronecker representation with arrows a_i:P → Q
gives a tuple on (W ⊗ Q) ⊕ (V ⊗ P) whose diagonal blocks are the old tuples
and whose upper off-diagonal tuple is Σ η_i ⊗ a_i. This belongs to U:
direct sums and extensions preserve the domain. Every morphism preserves
W ⊗ Q since Hom(W,V)=0. Its diagonal parts are 1_W ⊗ f_Q and 1_V ⊗ f_P.
The off-diagonal intertwining equations modulo changes of splitting give
f_Q a_i = a'_i f_P for each i, by independence of the η_i. Once those
hold, the off-diagonal part is zero since Hom(V,W)=0. This proves full
faithfulness and exactness follows on the two vertex spaces. Composing
with (1,u,v) from finite k⟨u,v⟩-modules to three-Kronecker representations
gives strict wildness. In these triangular matrices the evaluated
off-diagonal part is linear in the a_i: sums and products preserve this
form, and inversion replaces an off-diagonal block B by −D₁⁻¹BD₂⁻¹ for
fixed diagonal blocks D₁,D₂. Thus the composite is indeed tensor with a
bimodule free of finite rank on the parameter side.

For the converse let A be strictly wild. There is a fully faithful exact
functor from finite three-Kronecker modules to finite A-modules. To see
this from the free-algebra definition, embed the three-Kronecker category
in the category of pairs of endomorphisms. Use P₁⊕P₂⊕P₃⊕Q, with the P_i
copies of P. The first endomorphism takes four distinct scalar values on
the four summands. The second has identity blocks P₁ → P₂,P₃ and the
three arrow blocks P_i → Q, all other blocks zero. Intertwining the two
endomorphisms gives exactly the three-Kronecker morphisms. Compose with
the strict embedding for A.

Put H equal to the three-Kronecker path algebra. The resulting functor on
finite H-modules is tensor with a finite-dimensional A,H-bimodule T: use
the value on H and right multiplication on H, then finite presentations and
right exactness. Its extension to all modules remains fully faithful.
Indeed all modules over the finite-dimensional H are directed unions of
finite modules. Hom out of any such finite module commutes with these
direct limits, and the same holds for its finite-dimensional image over A.
Writing the source as a union as well identifies both Hom groups by the
same inverse limit of direct limits.

Take the H-module on F₂ ⇉ F₂ with three arrows 1, left multiplication by
z₁ and left multiplication by z₂. An endomorphism is the same k-linear
map at both vertices and commutes with the two left multiplications. It
then commutes with left multiplication by their division closure F₂
(the commuting multipliers form a division-closed subalgebra), so it
is right multiplication. Its image under T ⊗_H − has the same endomorphism
ring by full faithfulness. It is a nonzero right F₂-space of finite rank,
being a quotient of T ⊗_k (F₂ ⊕ F₂). This is a generic A-brick with
opposite endomorphism ring F₂.

## Scope

The strict wildness criterion answers the recognition question for this
specific endomorphism ring. The folklore implication from failure of
brick-tameness to strict wildness would still require producing such a
brick. The first theorem applies more widely, for instance to the generic
brick in the [free-field scalar model](2026-09-24-064742-scalar-models-for-extracted-generic-bricks.md),
where only a matrix embedding of the opposite endomorphism ring is known.
It gives orthogonal subquotients of finite evaluations. It leaves open
whether the evaluated modules themselves can always be chosen to be bricks.

The matrix hypotheses have a genuine limitation. In characteristic zero
the quotient division ring of the first Weyl algebra has no embedding
in an ordinary ultraproduct of finite matrix k-algebras: its commutator
relation would hold at one finite size and contradict trace. The same
trace argument after common evaluation excludes an embedding in matrices
over F_g. Such division rings really do occur for generic bricks: in the
three-Kronecker construction replace F₂ and its generators by the Weyl
division ring and its two Weyl generators. This algebra already has brick
families. It demonstrates why the matrix hypothesis cannot be deduced
from endofiniteness alone. The general generic-brick implication and
second brick Brauer–Thrall remain open here.
