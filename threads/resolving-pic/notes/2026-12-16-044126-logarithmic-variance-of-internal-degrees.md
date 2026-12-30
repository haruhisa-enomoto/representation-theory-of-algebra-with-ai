# Logarithmic variance of the internal degree on bar tensors

Date: 2026-12-16T04:41:26+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Take a split basic finite-dimensional ℤ-graded algebra over ℂ of finite
global dimension, with vertex algebra S in degree zero. Let J be its
radical, Vₙ its n-th tensor power over S, m the multiplication on J and
dₙ the open bar differential starting with +m. Use product metrics from
any inner products on J orthogonal by weight and corner. Put

    Δₙ = dₙ* dₙ + d_{n+1} d_{n+1}*.

Write a for the self-adjoint operator on J that acts on a homogeneous
letter by its weight. Number positions from 0. Write aᵢ for the
single-letter operator in position i and Aⱼ for a₀+⋯+a_{j−1}.

## Statement

Suppose there are unit eigenvectors of Δₙ of bounded eigenvalue along
some sequence of lengths tending to infinity. For a fixed local observable,
average its expectations on these vectors over all possible positions.
In every simultaneous subsequential limit φ of these averages,

    φ(Aₖ) = 0,               φ(Aₖ²) ≤ C log(1+k).                 (1)

Here and below C can change from line to line and is independent of
the lengths. Thus the degrees of consecutive blocks in the limiting
state have at most logarithmic variance.

By the [winding formula](2026-12-14-152412-the-graded-cartan-exponent-and-a-circle-of-bar-comparisons.md),
a nonzero exponent of the graded Cartan determinant forces such
eigenvectors in all sufficiently large lengths. Indeed the small
singular value there is on the orthogonal complement of the boundaries
and one can take a right singular vector there, of fixed corner and
weight in each length. In particular (1) is a necessary condition
on the algebra from a [failure of resolving PIC](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md)
over ℂ.

## Local identities and estimates

Use the [prefix contraction](../../cartan-determinant-proof/notes/2026-12-12-201556-local-contractions-and-cyclic-rotation.md)
and the [stationary Hilbert space](../../cartan-determinant-proof/notes/2026-12-12-205312-fixed-vectors-and-bar-correlations.md)
at proved/agent level. Recall their notation. Local maps act on an initial
block and are extended by identities on the right. Degree in the formulas
below is the change in length. Write σ for extension by one identity
on the left, V f=(−1)^{deg f} σ f and

    ∂ f = d f − (−1)^{deg f} f d,         D f = ∂ f + m V f.

There is an h of degree 1 on r letters with ∂ h=1 and P=h m=m σ h.
Left multiplication by h contracts D. The derivation rule for a gives

    D a=0,         D(a²)=−2m a σ a.
    b=h a,         D b=a,         D(h a²)=a²+2P a σ a.             (2)

For any fixed odd local map the sum of N consecutive signed translates
has norm O(√N), using cancellation of disjoint operations in the two
products with the adjoint as in the linked notes.

First we need two finite-length bounds. We use the nearest-neighbor
formula for Δ, a sum of one-letter and two-letter terms. Each term
preserves the total weight on its support. For any block I write A_I
for its total weight and Δ_I for the open Laplacian just on that
block. For k letters,

    Aₖ² ≤ C k (1+Δₖ).                                             (3)

Indeed the anticommutator of d with the sum of all signed translates
of b is the sum of the translates of D b apart from a bounded end
term, by the calculation giving (5) in the prefix contraction note.
There are at most r missing single-letter terms when comparing with Aₖ.
For any unit vector x this gives

    |⟨x,Aₖ x⟩| ≤ C + C √k ⟨x,Δₖ x⟩^{1/2}.

Apply this on the joint eigenspaces of Aₖ and Δₖ. The finitely many
small lengths are absorbed in C.

Deleting the at most two interactions across the ends of I turns Δₙ
into a sum of commuting nonnegative block Laplacians. In particular

    ||Δ_I x|| ≤ ||Δₙ x|| + C ||x||.

For the diagonal operator Rₙ=max_{0≤j≤n}|Aⱼ| we obtain

    ||Rₙ x|| ≤ C √n ||(1+Δₙ)x||^{1/2}                           (4)

on unit vectors. In fact (3) and commutation on the block give
||A_I² x|| ≤ C |I| ||(1+Δₙ)x||. Take the probability measure given
by the squared coordinates of x in a homogeneous tensor basis.
At each dyadic size l, the fourth moment of the maximum absolute
charge of the disjoint aligned l-blocks is at most the sum of their
fourth moments, bounded by C n l ||(1+Δₙ)x||². Each prefix is a union
of at most one such block of each size. Summing the fourth roots
over the sizes gives (4), since the fourth moment norm bounds the
second moment norm.

## Differentiating a twist

Write mᵢ=(−1)ⁱ σⁱ m and set

    Fₙ = A₁+⋯+A_{n−1},
    Lₙ = dₙ Fₙ − F_{n−1} dₙ = ∑_{j=1}^{n−1} m_{j−1} Aⱼ.

The second formula holds because a merge deletes exactly one prefix
weight. We prove the uniform estimate

    ||Lₙ x|| ≤ C √n ||(1+Δₙ)² x||.                              (5)

First, Δ_{n−1} Lₙ−Lₙ Δₙ has norm at most C √n. Indeed d intertwines
the Laplacians by d²=0, so the difference is

    dₙ [Δₙ,Fₙ] − [Δ_{n−1},F_{n−1}] dₙ.

The bracket is a sum of ordinary translates of a fixed two-letter
operator. Single-letter terms commute with Fₙ, and at each pair
only the prefix ending inside the pair matters. In the displayed
difference, disjoint operations cancel. The overlaps are signed
translates of fixed maps on at most three letters, with at most bounded
end terms. The odd sum estimate gives the assertion.

Fix E≥0. Let q be the norm of Lₙ on the spectral subspace Δₙ≤E.
We claim q≤C √n (1+E). Suppose q>√n, take a unit maximizer x and
put y=Lₙ x/q. The commutator estimate gives

    ||Δ_{n−1} y|| ≤ E+C,

since Δₙ x stays in the same spectral subspace. By (4) the projection
Π onto R_{n−1}≤K retains at least half the norm of y if K is the
ceiling of a sufficiently large constant times √(n(1+E)).

Consider for real θ the conjugated differential

    dₙ(θ) = exp(−iθ F_{n−1}) dₙ exp(iθ Fₙ)
           = ∑_{j=1}^{n−1} m_{j−1} exp(iθ Aⱼ).

Its Laplacian is the conjugate of Δₙ by exp(iθ Fₙ). Its second
derivative in θ has norm at most C n by the same two-letter
observation used for the bracket. Consequently

    ||dₙ(θ)x|| ≤ C (√(1+E) + √n |θ|).

Indeed the expectation of that Laplacian is a nonnegative function
bounded by E at zero. Its derivative there is at most C √(n E)
in absolute value, by minimizing the quadratic Taylor upper bound.

The function Π dₙ(θ)x is a vector trigonometric polynomial of degree
at most K+||a||. Every retained output tensor has all prefix weights
bounded by K. The additional input prefix can differ from the preceding
one by at most ||a||. Multiply the function by

    (1+exp(iθ)+⋯+exp(i K θ))/(K+1).

On [−π,π] this factor is bounded by min(1,C/(K |θ|)), so the product
has supremum norm at most C √(1+E). A trigonometric polynomial of
degree l≥1 has derivative norm at zero at most C l times the supremum
norm. To see this, pair with a unit vector and multiply by zˡ to get
a polynomial of degree ≤2l in z=exp(iθ). The maximum principle,
also applied to its reverse, bounds it on |z−1|≤1/l by (1+1/l)^{2l}
times the circle norm. Use Cauchy's estimate and undo zˡ.
Removing the averaging factor thus gives
||Π Lₙ x||≤C K √(1+E). This proves the claim about q. Decomposing
into the spectral bands 2ʲ≤1+Δₙ<2^{j+1}, summing and using
Cauchy–Schwarz with the factors 2^{−j} gives (5).

## Bounds in the stationary space

Extend φ by zero on local maps changing length. We use the Hilbert
space of local vectors with ⟨fΩ,gΩ⟩=φ(f* g), linear in the second
variable. Left multiplication is bounded for fixed local maps.
Signed translation induces an isometry V, with V fΩ=(V f)Ω.
We have φ(D f)=0 for all f by local averaging, giving φ(a)=0
and hence the mean assertion of (1). Also, as in the stationary
Hilbert space note, there is a degree −1 vector ξ with

    mΩ=(1−V)ξ,          d_{k+1}Ω=ξ−Vᵏ ξ.

One can take a weak limit of averages of the latter left sides,
since they are bounded and their differences telescope.

On each starting unit eigenvector x in the statement the norms
||Δ_I² x|| are bounded uniformly on every block. Indeed
[Δₙ,Δ_I] has bounded norm by the nearest-neighbor formula, so first
apply the block estimate preceding (4) to Δ_I x and then use the
eigenvector equation. Translating (5) and passing to the limit gives

    ||L_{k+1}Ω|| ≤ C √k.

We also have ||Aₖ Vᵏ ξ|| ≤ C √k. Replace ξ first by d_{l+1}Ω.
The two disjoint blocks give a squared norm bounded, by (3), by
C k times the expectation of (1+Δ_I) Δ_{I'} for the consecutive
blocks of lengths k and l+1. This expectation is bounded uniformly
by Cauchy–Schwarz. Pass to the weak limit.

Now set

    η = a ξ − m V aΩ = a V ξ + m aΩ.

The second equality uses a m=m(a+σ a). It gives

    ∑_{j=0}^{k−1} Vʲη = L_{k+1}Ω + Aₖ Vᵏ ξ,                     (6)

since mⱼ A_{j+1}=Aⱼ mⱼ+mⱼ aⱼ and mⱼΩ=Vʲξ−V^{j+1}ξ.
In particular these sums have norm O(√k).

## The correlation cancellation

Put cᵢ=φ(a aᵢ) and sⱼ=∑_{i=0}^{j−1} cᵢ−c₀/2 for j≥1. By (2),

    φ(P σ a a)=−c₀/2.

The local identity ∂ Aⱼ=−d_{j+1} aⱼ follows by comparing prefixes
before and after each merge. Expanding φ(D(b Aⱼ))=0, using D b=a
and m σ b=P σ a, gives

    sⱼ = −φ(b d_{j+1} aⱼ) + φ(P σ a aⱼ).

Here d_{j+1} aⱼ Ω=a_{j−1} ξ−V^{j−1}η. Indeed the last
merge gives the correction in d_{j+1} aⱼ=a_{j−1} d_{j+1}−m_{j−1} a_{j−1}.
For j>r we can move aⱼ past the fixed initial operations, obtaining

    sⱼ = ⟨aⱼΩ,(P σ a)Ω−b ξ⟩ + ⟨b*Ω,V^{j−1}η⟩.                   (7)

For two vectors u,v whose first N translates each sum to norm O(√N),
one has

    |∑_{j=0}^{k−1} ⟨u,Vʲv⟩| ≤ C log(1+k).

In fact multiply the sum by k and write it as the sum over 0≤i,j<k
of ⟨Vⁱu,Vʲv⟩ for i≤j and ⟨Vⁱu,V^{j+k}v⟩ for i>j. Bisect the index
interval recursively. At each split the off-diagonal rectangles
cost at most C times the size of the interval by the sum bounds
and isometry. Thus all rectangles at one depth cost O(k) and the
diagonal costs O(k). Apply this result to the second term in (7)
using the odd sum estimate for b* and (6).

Finally, stationarity and commutation of the aᵢ give

    φ(Aₖ²) = 2 ∑_{j=1}^k sⱼ.

The first terms of (7) sum to at most C (1+||AₖΩ||) in absolute
value. Absorbing this linear term into the square proves (1).

## Canonical implications

A nonzero exponent requires a stationary state with the stated
fluctuation bound for every allowed metric. The bound concerns the
limiting state. It does not give a length-independent bound on the
weight of every prefix of the starting tensors, or prove the
vanishing of the exponent.
