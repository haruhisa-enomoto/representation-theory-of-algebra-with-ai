# Two isolated syzygy rates and a uniform estimate for every resolution

Date: 2027-01-01T01:40:40+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. The statements

Let A be the
[16-dimensional split basic algebra](2027-01-01-012459-a-sixteen-dimensional-algebra-with-little-one-and-infinite-big-dimension.md)
with two simples, little finitistic dimension one on both
sides and infinite big left dimension. Over an arbitrary
field put

    φ=(1+√5)/2,                    λ=φ²=(3+√5)/2.

The positive syzygy spectra for the cones of all finite
modules are

    Σ_left(A) = {λ⁻¹,λ},           Σ_right(A) = {λ}.                      (1)

In particular a positive rate strictly below one can be
isolated even in the presence of infinite big dimension.
The finite-pd spectra on both sides are empty.

In fact let B be any finite-dimensional algebra receiving a
k-linear triangle functor T_A→T_B of ordinary right singularity
categories with thickly generating image. For finite left
B-modules X put

    b_X(n)=|Ω_B^n X|,               D_X=limsup_n λ^{−n} b_X(n).

There are uniform constants N,C with

    b_X(n+t) ≍ λ^{−t} b_X(n) + λ^{n+t} D_X            (n≥N, t≥0).        (2)

Here ≍ means inequalities in both directions up to a factor
C independent of X,n,t. In particular D_X is finite and
strictly positive for every module of infinite pd.
For B=A one can take N=2, and D_X is an actual limit.

Every positive eigenvalue here uses outgoing Hom profiles
and the positive continuous linear extension of syzygy as in
[the profile-cone theorem](2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md).
All dimensions in the proof pertain to finite modules.
Throughout, ≲ also denotes a uniform upper bound up to a
constant.

## 2. The recurrences

Recall A=G⋉I with G the three-arrow Kronecker algebra,
P_i=G e_i, and T=I⊗ᴸ_G−. The left module I is projective
and the action of T on projective classes has matrix

    M = ( 1  1 )
        ( 1  2 ).

The positive row ℓ=(1,φ) has eigenvalue λ, and the row
r=(φ,−1) has eigenvalue λ⁻¹. The dual use of these rows will
distinguish projective and nonprojective summands.

First take B=A. For a finite module X write Z_n=H_n(G⊗ᴸ_A X)
on the left or H_n(X⊗ᴸ_A G) on the right. By the ideal
sequence, as in §2 of the example,

    Z_n ≃ H₀(T Z_{n−1}) ⊕ H₁(T Z_{n−2})                 (n≥2)            (3)

on the left. On the right this reduces to Z_n≃Z_{n−1}⊗_G I
since that tensor is exact. These formulas apply to infinite
pd as well. Over G each bounded-below complex splits as the
sum of its shifted homologies. For example lift projective
presentations of the homologies to the cycles and boundaries,
using projectivity in degrees zero and one of each presentation.
The resulting direct sum of shifted maps induces isomorphisms
in all degrees.

In either orientation write b(n)=|Ω_A^n X|. Then

    |Z_n| ≲ b(n) ≲ |Z_n|+|Z_{n−1}|                       (n≥1).          (4)

Indeed the n-th term of a minimal A-projective resolution is
bounded by |A| b(n), giving the first inequality. To compute
its top, tensor the reduced complex with S=G/rad G over G.
The result in degree n has dimension the sum of the dimensions
of the top of Z_n and the first Tor from Z_{n−1}. This proves
the second inequality.

For right X the dimension vector of Z_{n+1} is M times that of
Z_n for n≥1 by the left projective decompositions of I e_i.
Thus

    b(n+t) ≍ λ^t b(n)                                  (n≥2, t≥0).     (5)

This is nontrivial for example on the inflated right module G,
where Z₁=I. One can compute this by the triangle from the ideal
sequence, since the ideal acts trivially on the inflated module.
It follows from (5) and the profile-cone theorem that the
right spectrum is {λ}. It also follows that for all finite
left X,

    b(n+t) ≲ λ^t b(n)                                  (n,t≥0).         (6)

Indeed the right resolution of S has term sizes O(λ^t).
Tensor with Ω_A^n X to bound the top of the next t-th
projective, and use the bound by |A| times the top.
The left maximum is λ by the same theorem, since the top
dimensions of the two minimal resolutions of S coincide
degree by degree by Tor over A. The right resolution of S has
infinite pd by the right example and a composition series.

## 3. A sharp lower estimate and an estimate between two indices

On the left, T preserves projectives. Hence T^t Y has homology
only in degrees zero and one for every finite left G-module Y.
Its Euler class in projective coordinates is M^t[Y]. The
norm of [Y] is comparable to |Y| by the invertible Cartan
matrix. Since the inverse of M^t has norm O(λ^t),

    |Y| ≲ λ^t (|H₀(T^t Y)|+|H₁(T^t Y)|).

For n≥1 the two homologies of T^t Z_n occur as summands of
Z_{n+t} and Z_{n+t+1}, respectively, by iterating (3) and
splitting in the hereditary category. For n≥2 use this also
at n−1 with t+1, and then apply (4) and (6). We get

    λ^{−t} b(n) ≲ b(n+t)                               (n≥2, t≥0).      (7)

We next prove for 2≤a≤j≤b the uniform inequality

    b_X(j) ≲ λ^{a−j} b_X(a) + λ^{j−b} b_X(b).                            (8)

Split Z_i into its projective part and a summand N_i having
no nonzero projective summand. Denote their respective classes
in projective coordinates by p_i and x_i. The vector p_i is
nonnegative, whereas x_i=(v_i,−u_i) with v_i,u_i≥0. Indeed
the top of N_i is supported at vertex 0. A simple quotient at
vertex 1 would split. A projective presentation thus has
source P₁^{u_i} and target P₀^{v_i}. In particular

    |Z_i| ≍ ℓ p_i + r x_i.

Write e_i for the vector of the projective part of H₀(T N_i)
and f_i for that of H₁(T N_i). The latter module is entirely
projective because T preserves projectives and G is hereditary.
Equation (3) and the Euler classes give, for i≥1,

    x_{i+1}=M x_i − e_i + f_i,
    p_{i+1}=M p_i + e_i + f_{i−1}.

Here e_i and f_i are nonnegative. For π_i=ℓ p_i this gives
π_{i+1}≥λπ_i, ℓ e_i≤π_{i+1} and ℓ f_i≤π_{i+2}. In particular

    r x_{i+1} ≤ λ⁻¹ r x_i + C π_{i+2}.

Iterate from a to j and bound π_{i+2} by
λ^{i+1−b} π_{b+1} for i≤j−1. Summing the geometric series gives

    |Z_j| ≲ λ^{a−j} |Z_a| + λ^{j−b} |Z_{b+1}|.

For j>a apply this also at j−1 and use (4),(6), obtaining
(8). For j=a it is automatic.

Sending b to infinity in (8) and using (6),(7) proves (2)
for A. The limit assertion can also be seen explicitly.
The sequence λ^{−i} π_i increases and is bounded by (4),(6).
Thus λ^{−i} e_i and λ^{−i} f_i tend to zero by the formula
for p_{i+1}. The recurrences for r x_i and r p_i, after
normalization by λ^i, have scalar coefficient λ⁻² and errors
tending to zero. Both normalized quantities tend to zero.
Thus λ^{−i}p_i converges and λ^{−i}|N_i| tends to zero.
By the top and Tor formula of (4), the vector of multiplicities
of the i-th minimal A-projective, divided by λ^i, converges
as well. Its total dimension divided by λ^i therefore has a
limit. Since this dimension before normalization equals
b(i)+b(i+1), the recurrence for λ^{−i} b(i) has coefficient
−λ⁻¹ and convergent forcing term, proving convergence.

## 4. A finite family of arbitrarily long decreasing segments

We still need the eigenvalue λ⁻¹. Use the notation of
[§3 of the example](2027-01-01-012459-a-sixteen-dimensional-algebra-with-little-one-and-infinite-big-dimension.md#3-an-arbitrary-map-between-countable-sums-can-be-lifted).
A radical presentation P₁⊗U→P₀⊗V is given by three maps
X,Y,Z:U→V. If X is injective and (Y,Z) is surjective then
after applying T and cancelling identity disks one gets a
presentation on K=ker(Y,Z) and L=coker X. Its three maps
on (u,v) in K are Zu,Yu,Yv modulo im X.

Suppose three maps A₁,B₁,C₁:K→L are given with joint image
spanning L, and 0<k₀=|K|≤l₀=|L|. Choose U of dimension
k₀+l₀ and embeddings r₀,s₀:K→U with disjoint images. Put

    V=(U⊕U)/{(r₀ z,s₀ z) | z∈K},

and take (Y,Z) to be the quotient map. The three embeddings
Zr₀,Yr₀,Ys₀ have independent images. A relation would lift to
an element (r₀z,s₀z), and comparison in the second component
forces z=0, then all coefficients vanish. Thus there is a
surjection π:V→L taking the three embeddings to A₁,B₁,C₁ in
that order. Its kernel has dimension k₀+l₀, so choose X an
isomorphism of U onto that kernel. The new triple has joint
image spanning V since (Y,Z) is onto.

Start with K=L the ground field and one map an identity,
the other two zero. Repeat this construction. The dimensions
of source and target are multiplied by M at each lift, and
still satisfy the required inequality. Every presentation is
injective since X is injective at each lift and the initial
column is nonzero. Write Y_i for the cokernel at stage i.
The cancellation calculation gives

    T Y_i ≃ Y_{i−1}            (i≥1),           |Y_i| ≍ λ^i.

The size follows from the positive matrix recurrence and
the formula 4|V|−|U| for the cokernel.

Inflate Y_i to A. By the direct-sum computation
[(5) for square-zero extensions](2027-01-01-012459-ordinary-singular-functors-and-finite-windows-over-a-hereditary-factor.md#2-a-positive-step-on-the-hereditary-category),
G⊗ᴸ_A Y_i has homology Y_{i−j} at each degree 0≤j≤i.
By (4), including the same top calculation at zero,

    |Ω_A^j Y_i| ≍ λ^{i−j}                              (0≤j≤i).

Let d_i be the outgoing Hom profile of Y_i, with syzygy
operator S_A. The averages

    (i+1)⁻¹ ∑_{j=0}^i λ^{j−i} S_A^j d_i

have bounded size bounded away from zero. A cluster point
is a λ⁻¹-eigenprofile by telescoping. The two endpoint terms
after division by i+1 tend to zero using the size bounds
and the one-step upper bound. This proves existence.

## 5. Effects of ordinary singular functors

The ideal I is left projective. Thus by
[the entire-resolution comparison](2027-01-01-013707-entire-resolutions-from-ordinary-singular-functors-over-a-hereditary-factor.md)
there are uniform h,C and for each left B-module X an A-module
W with

    b_X(n+h) ≤ C |Ω_A^n W|,          |Ω_A^n W| ≤ C b_X(n).

By the [ordinary lower bound](2027-01-01-013500-a-lower-bound-on-every-high-syzygy-from-ordinary-singularity-data.md)
the two sides b_X(n+h), b_X(n) are comparable on a common
tail. Thus all estimates (6)–(8) pass to B for sufficiently
large indices, giving (2). If D_X=0 that estimate forces the
integer b_X(n+t) eventually to vanish.

Finally (6),(7) on an eigenprofile of rate s>0 force
λ⁻¹≤s≤λ by taking t-th roots. In (8) take j=a+t, b=a+2t,
and divide through by the size at j. For λ⁻¹<s<λ this gives

    1 ≲ (λs)^{−t} + (s/λ)^t,

a contradiction. This proves (1) and the inclusion for B.
