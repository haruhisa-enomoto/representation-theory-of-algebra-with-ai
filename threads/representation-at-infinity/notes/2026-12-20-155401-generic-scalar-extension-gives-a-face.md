# Generic scalar extension gives a face

Date: 2026-12-20T15:54:01+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use [the spaces M_k(R) of ranks from matrix ultraproducts](./2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md).
Write λ(P) for the rank of a rectangular matrix P in such a
realization, normalized at the underlying space. For this part
k is any field and R any unital k-algebra. Put R(t)=k(t)⊗_k R,
with t central.

**Theorem.** The natural transcendental extension

    λ ↦ λ^gen,            M_k(R) → M_k(R(t))

is a continuous affine homeomorphism onto a closed face. Restriction
is its left inverse. Among extensions of λ the value λ^gen(P) is
simultaneously the largest possible for every matrix P over R(t).

The natural extension and its continuity have a history in the
theory of Sylvester ranks. See Jiang and Li,
[Sylvester rank functions for amenable normal extensions](https://arxiv.org/abs/2002.12522v2),
arxiv-source.tex lines 1166–1172 and 1468–1534, in particular
their identification with Jaikin-Zapirain's construction by reduction
modulo t^n. Here we give the matrix approximation, error and maximality
arguments for the ranks used in this thread.

## 1. The extension and a uniform error

For a p-by-q polynomial matrix P of degree at most a put

    λ^gen(P)=lim_{n→∞} λ(P(J_n))/n,

where J_n is the shift on the basis 1,t,…,t^(n−1) modulo tⁿ.
In fact the error at n is bounded by a min(p,q)/n. To see this
choose representatives of the coefficient matrices of P on finite
spaces of size b in a realization of λ. At each index the resulting
matrix over k[t] has rank r≤b min(p,q) over k(t). After reduction
modulo tⁿ the ordinary rank lies between nr−ar and nr. Indeed the
sum of the t-orders of the nonzero Smith factors is bounded by
the degree of a nonzero r-minor. Pass to the ultralimit on b,
dividing by nb. All approximants therefore differ by at most
the stated error from the ultralimit of r/b, proving the formula.

This is a rank in M_k(R(t)). Use n copies of the initial spaces,
let R act diagonally and t act by J_n, and take the iterated
ultralimit, first along the original indices, then along n→∞.
Equivalently use the product ultrafilter in that order.
Multiplicativity errors for R stay negligible. Each nonzero
polynomial in t becomes invertible since its kernel and cokernel
are negligible. This gives the action of R(t). For rational
matrices clear a common scalar denominator. Thus every coordinate
is a uniform limit of continuous affine functions. Restriction
to R is evidently λ.

## 2. Maximality by changing a cyclic basis

Suppose μ on R(t) restricts to λ. Compute in the realization
category V of μ and let T act as t on its size-one space E.
On E^n consider L=T I_n+J_n. Then P(L) is block triangular
with diagonal P(T), whence

    n μ(P) ≤ rank P(L).

This rank inequality follows by projection onto the first
diagonal block and induction, or by the componentwise matrix
inequality. In the cyclic basis given by the first copy and its
images under L,…,L^(n−1), the operator L is a companion matrix
differing from J_n only in the last block column. This basis
change is triangular with identity diagonal. Its entries are
polynomials in T and hence commute with all R-coefficients
in V. Each power of degree j therefore differs from J_n^j in
rank at most j, by telescoping. Alternatively on the first n−a
input copies all powers up to a agree. Applying the basis change
to each variable and each output gives, for n>a,

    n μ(P) ≤ λ(P(J_n)) + aq.

Divide by n and pass to the limit. Clearing denominators again
proves maximality. The image is defined by simultaneous equality
in the nonnegative continuous affine differences

    (μ|_R)^gen(P) − μ(P).

This proves the face assertion. If desired, compact convexity
of the matrix-approximable rank spaces follows directly by
approximating any finite set of ring relations and tested ranks
on finite matrices, taking weighted block sums by repetition
and using an ultrafilter on the finite requirements. In the
applications below it also follows from the ring epimorphism
theorem and restriction.

## 3. Universality on every negative-square stable ray

Now take k algebraically closed and Q,θ,d as in the
[universal faces theorem](./2026-12-20-155054-universal-faces-on-every-negative-square-stable-ray.md).
For any finitely generated k-algebra R the map R_m→R(t)
sending the m extra generators to generators of R is surjective.
Thus M_k(R(t)) is realized as a closed face of C(kQ) inside
the θ-stable limits on the ray d, whenever M_k(R) is nonempty.
Taking its closed face above gives a closed face of C(kQ)
affinely homeomorphic to M_k(R). The same reasoning works if R
is a ring epimorphic image of a finitely generated k-algebra,
by composing and extending scalars.

In particular **C(A) for every finite-dimensional k-algebra A is
a closed face inside the stable limits on every such ray**.
Each original coordinate is recovered by finite linear formulas
by restricting first to the original coefficient matrices.
The copy stays embedded after passage to translation orbits off
the endpoints, by the constant height argument of the
[original stable-ray construction](./2026-12-20-150052-universality-on-one-stable-ray.md#5-what-remains-after-identifying-translates)
when Q is connected. The same result puts the whole of C(kQ)
inside its own stable limits as a closed face.

For a finite A-module X the extension is exactly evaluation at
k(t)⊗_k X measured over k(t), by the Smith calculation. Its new
test category is the category of left modules over
k(t)⊗_k End_A(X), by the [evaluation equivalence](./2026-12-20-155218-which-module-categories-occur-at-a-stable-limit.md).
In general the categorical equivalence of the universal faces
theorem applies to the extended size λ^gen. Scalar restriction
gives a faithful exact functor from D_λ to D_{λ^gen} by sending
the original underlying object to the new one, since the sizes
agree on all original tests. We do not identify the two categories.
A finite point already exhibits a change of coefficients.
