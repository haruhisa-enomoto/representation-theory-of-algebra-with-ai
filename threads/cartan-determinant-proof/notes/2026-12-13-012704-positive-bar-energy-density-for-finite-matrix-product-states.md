# Positive bar energy density for finite matrix product states

Date: 2026-12-13T01:27:04+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check.

Let A be split basic of finite global dimension over ℂ, or the
complexification of such an algebra over ℝ. Write S for the vertex
algebra, J for the radical and Vₙ for its n-th tensor power over S.
Use orthonormal bases in the individual corners of J. Let dₙ merge
adjacent letters by multiplication m, with signs +,−,+,…, and set

    Δₙ = dₙ* dₙ + d_{n+1} d_{n+1}*.

We use the [acyclicity of signed cyclic tensors](2026-12-12-193748-the-cartan-sign-from-the-two-ends-of-the-bar-resolution.md#cyclic-boundaries-and-a-singular-value-test)
over ℂ. The argument there works over ℂ directly, using the same
relative Hochschild complex and cyclic identities. In detail, on
diagonal tensors let tₙ rotate right by one letter with sign (−1)^{n−1}.
The spaces Wₙ of tₙ-fixed vectors form an exact complex under d in
positive lengths, with d₁=0. In particular there cannot be a nonzero
v in Wₙ with dₙ v=0 and d_{n+1}* v orthogonal to W_{n+1}.

## Statement

Fix a finite-dimensional Hilbert space K with orthogonal vertex
decomposition ⊕ Kᵢ. For a basis letter a in eᵢJeⱼ take a matrix
Bₐ:Kⱼ→Kᵢ, viewed as zero on the other summands. Suppose

    ∑ Bₐ Bₐ* = 1,       ∑ Bₐ* ρ Bₐ = ρ,

where ρ≥0 is block diagonal of trace one. Write Bⁿ for the
matrix-valued tensor with coefficients B_{a₁}⋯B_{aₙ} at words of
length n. For matrix-valued tensors use the squared norm

    ||X||² = ∑_w tr(ρ X_w X_w*).

In particular ||Bⁿ||=1. On a positive operator T on Vₙ, the state
φₙ takes value ||T^{1/2} Bⁿ||², using T on the word factor only.
These are the translation-invariant matrix product states in the
indicated convention. Both end restrictions preserve the state by
the two normalizations.

For each fixed bound on dim K there is a constant ε>0 such that
every such state satisfies

    lim_{n→∞} φₙ(Δₙ)/n ≥ ε.                                    (1)

The constant can depend on A and the inner products. In particular
the zero-density state obtained by averaging low-energy vectors in
[the local contraction note](2026-12-12-201556-local-contractions-and-cyclic-rotation.md#an-obstruction-from-translation-invariant-states)
has no such finite representation, even if equality of the states
is requested only on the S-bimodule endomorphisms of each Vₙ.

## Alternating sums of insertions

We can take ρ faithful. Its kernel is invariant under each Bₐ
by stationarity, so restricting to the orthogonal complement by
compression gives the same state. Products compress to products,
the two normalizations persist, and the vertex projections preserve
this complement.

Let Fᵣ consist of matrix-valued tensors of length r with word
endpoints prescribing the matrix blocks, including block diagonal
matrices at length zero. Let L and R insert B on the left and
right respectively, multiplying the matrices in word order.
These are commuting isometries. At positive lengths L* R=R L*,
since L* removes the first letter by the adjoint on the input
matrix side and R appends at the other end. More explicitly,

    (L* X)_w = ρ⁻¹ ∑ₐ Bₐ* ρ X_{aw}.

For T∈Fᵣ with r≥1 suppose

    || ∑_{j=0}^{N−1} (−1)^j L^j R^{N−1−j} T ||² = o(N).          (2)

Then T=(L+R)U for some U∈F_{r−1}. Indeed L* R on F_{r−1} is a
contraction. Its −1 eigenspace and that of its adjoint coincide,
and consist of X with L X=−R X. For such X, pairing the sum with
R^{N−1} L X gives N times the pairing of T with L X by commutation
and isometry. Thus L* T is perpendicular to this eigenspace.
In finite dimension we may solve

    (1+L* R) U = L* T.

Now V=T−(L+R)U satisfies L* V=0. The alternating sum for (L+R)U
telescopes to two end terms of bounded norm. For V the summands
are pairwise orthogonal, since after removing common left and
right insertions one pairs R^k V with L^k V for k>0, and
L* R^k V=R^k L* V=0. Thus N||V||²=o(N), as required.

## Two identities

Suppose the limit in (1) is zero. Applying (2) to dₙ Bⁿ and
d_{n+1}* Bⁿ separately gives a block diagonal Z∈F₀ and a
matrix-valued letter tensor Y∈F₁ with

    ∑_{a,b} m_{ab}^c Bₐ B_b = Z B_c + B_c Z,
    ∑_c conjugate(m_{ab}^c) B_c = Yₐ B_b + Bₐ Y_b,              (3)

where ab=∑_c m_{ab}^c c in J. The two insertions are m B² and
m* B, respectively, and both squared norms are bounded by
φₙ(Δₙ). The identities come from the two complete alternating
sums. A single identity obtained after summing over letters
would not justify imposing an equation for each letter.

We may pass to an irreducible summand for the matrices Bₐ and
the vertex projections. In fact every invariant subspace reduces
them. If P is its orthogonal projection then ∑ Bₐ P Bₐ*≤P.
The two sides have equal ρ-traces, so faithfulness gives equality.
Using ∑ Bₐ Bₐ*=1 now gives P Bₐ (1−P)=0 for each a. Compressing
Z and Y along with B preserves (3) because each term involving
Z or Y has only one such factor.

The vertex projections and Bₐ now generate all matrices over ℂ.
For completeness, for every independent list v₁,…,vₛ in K the
tuples (T v₁,…,T vₛ) for T in the generated unital algebra span
K^s. Induct on s starting from irreducibility. If projection
onto the first s−1 coordinates has zero kernel on this subspace,
the last coordinate is given by an intertwiner K^{s−1}→K. Each
component is scalar by the eigenvalue argument for endomorphisms
of a simple module. Applying the identity then contradicts
independence. Otherwise the kernel fills the last copy by
irreducibility, proving the induction. Taking a basis proves the
assertion. Moreover positive-length words alone span all matrices
because their span is a nonzero two-sided ideal in this full matrix
algebra.

## A cyclic tensor

If some word of odd length n has nonzero trace, take D=1 and
use that n. Otherwise there is an involution D commuting with
the vertex projections and anticommuting with all Bₐ. Indeed
even and odd words span disjoint subspaces. They are orthogonal
to one another for the bilinear trace pairing, so their intersection
annihilates all matrices under this nondegenerate pairing. The parity
automorphism of the matrix algebra is inner, implemented by D,
which can be scaled to square to one. Here innerness also follows
by applying the automorphism to a system of matrix units and taking
a basis in which the resulting units are standard. Some positive
even length n has a word w with tr(D B_w)≠0, since positive words
span everything and the trace against D vanishes on odd words.
In this even case replace Z by (Z−D Z D)/2 and each Yₐ by
(Yₐ+D Yₐ D)/2. The two equations in (3) are preserved by taking
the appropriate parity components. Thus in both cases, writing
s=(−1)^{n−1}, we have

    D Bₐ=s Bₐ D,       D Z=s Z D,       D Yₐ=Yₐ D.

Form v∈Vₙ with coefficients tr(D B_w). It is nonzero, supported
on diagonal corners and lies in Wₙ by cyclicity of trace. The first
equation of (3) telescopes in dₙ v for n≥2, leaving on a word u of
length n−1

    tr(D Z B_u) + (−1)^{n−2} tr(D B_u Z) = 0.

At length one d₁ v=0 directly. The second equation telescopes in
d_{n+1}* v, leaving on a word a₁⋯a_{n+1} the two terms

    tr(D Y_{a₁} B_{a₂}⋯B_{a_{n+1}})
      + (−1)^{n−1} tr(D B_{a₁}⋯B_{aₙ} Y_{a_{n+1}}).

Moving the final Y to the front leaves D in place. The resulting
pair cancels upon projection to W_{n+1}, because t_{n+1} has sign
(−1)^n. This contradicts exactness as stated at the beginning.

## Uniformity and scope

By the [nearest-neighbor formula](2026-12-12-193748-the-cartan-sign-from-the-two-ends-of-the-bar-resolution.md#a-finite-test-for-unbounded-singular-values),
φₙ(Δₙ) equals n times the expectation of m m* plus n−1 times
the expectation of the two-letter term G. Thus the limit exists
and is continuous in the matrices and ρ. For fixed vertex dimensions
the two normalizations with ρ≥0 define a compact parameter set.
There are only finitely many choices of vertex dimensions at a fixed
bound on dim K. This proves (1).

## Canonical implications

A split real counterexample forces a state of zero density at every
choice of inner products. The theorem rules out every fixed finite
auxiliary dimension, including limits at that bound. It does not
supply a lower bound uniform in the auxiliary dimension, or prove
that a general state of zero density would have a finite representation.
