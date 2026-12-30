# Periodic points, torsion linking and entropy in the ordinary Cartan group

Date: 2026-12-16T11:17:17+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [simplified GSC construction](2026-12-12-gorenstein-symmetry-simplified-proof.md)
over any field. Let n be the number of vertices of H⁰L, with n=17 for
the original simplified choice. As in the [projective category](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md),
use π(x)=(x_p,Σ_{i≠p}x_i) on the simple lattice. The matrix T₀ of the
self-embedding satisfies πT₀=gπ, where

    g = [ 1    1  ],      σ=3+(n−4)a,       λ+λ⁻¹=τ=σ+2,     λ>1.
        [ σ   σ+1 ]

Here a is the common multiplicity on the line. View g also as an
automorphism of the real two-torus. This is exactly the rank-two
action governing the [pseudo-Anosov twist](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md), written
in the coordinates (p,r−p) in place of (p,r).

**Theorem.** Fix N≥1. There is one choice of L and its self-embedding f,
and a family of ordinary connected split basic finite-dimensional
algebras R_m, m≥1, all with finite left and infinite right regular
injective dimensions, for which

    K₀(D_sg(left R_m)) ≃ ℤ^{n−2} ⊕ ℤ² / N(g^m−I)ℤ².                 (1)

Take the ordinary Verdier singularity category. The two-torus
description of the finite group is the inverse image under multiplication
by N of the fixed points of g^m. For the original degree-three
construction N is the number of auxiliary copies in the elimination.
With one additional degree one may take N=1.

There is also a pairing statement. Use the Cartan matrix C with columns
the classes of left projectives. For torsion classes represented by x,y
in its cokernel define

    b_C(x,y) = zᵗy mod ℤ,        C z=x,        z rational.              (2)

This is a perfect bilinear pairing with values in ℚ/ℤ. For N=1 it
is precisely the linking pairing of the oriented mapping torus of g^m
on the torsion in its first integral homology. For general N the form
N b_C is the pullback of this topological linking pairing. In particular
for N=1 the whole group (1) is ℤ^{n−3} plus the first homology of the
mapping torus.

The logarithmic growth rate per iterate of the torsion order is log λ.
It equals the categorical entropy at t=0 of f on D_fd(L), the entropy
of the unshifted Serre action on the finite stage D_fd(T), and the
translation length on the stability line after inverting that action.
The equality is also explicit in every finite degree m.

## 1. Iteration inside a fixed compactification

Choose Euler matrix E=NπᵗJπ, where

    J = [ 0  −1 ].
        [ 1   0 ]

This is exactly the [original form and its variable version](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md).
In the latter construction E is available for any N by invariance of
J under g. Fix L,f and the corrected adjunction G₀ ⊣ F₀ on the window.
For m use the m-fold adjunction. Its right adjoint still preserves all
local objects, acts there by f^m and misses each simple. The composite
counit on local objects is invertible, by applying the one-step counit
repeatedly to local objects. Thus Part 5 works directly. No additional
matrix presentation or list of tests for f^m is required.

Use any sufficiently large shift d of specified parity at this stage.
It may depend on m. The [lattice and connectedness calculation](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md#2-the-euler-pairing-on-the-other-side-of-the-gluing)
applies with this adjunction. Briefly, in the ambient unimodular Euler
lattice W the classes of the final perfect left modules form a primitive
sublattice U. The omitted objects on the simples of L form a primitive
sublattice V. Each is the full orthogonal of the other on both sides.
The calculation persists after each exceptional extension: the new
object is orthogonal on both sides to the omitted ones by the defining
maps of the extension. In the tilting basis of U the matrix is C,
since Hom(Re_i,Re_j)=e_i R e_j counts the multiplicity of the i-th
simple in the j-th projective. On V it is

    E + ε (E T₀^m)ᵗ = N πᵗ J(I−A⁻¹) π,        ε=(−1)^d,   A=εg^m.    (3)

Here we used (g^m)ᵗJ=Jg^{-m}. Connectedness uses the old degree-zero
maps and the exceptional extensions, independent of m. The calculation
of (1) uses ε=1. We retain the other sign in the proof.

## 2. Complementary integral pairings

For clarity, (2) makes sense for any integral matrix C with
im_ℤ C=im_ℤ Cᵗ. This holds for any split basic algebra of finite
left regular injective dimension. Every left projective is a bounded
complex of injectives in the derived category, so its vector lies in
im_ℤ Cᵗ. The two images have equal index in their common saturation
by Smith reduction. This is also the [Cartan lattice argument in the
proof thread](../../gorenstein-symmetry-proof/notes/2026-12-04-180257-finite-nakayama-translates-and-the-integral-cartan-kernel.md).

A rational solution in (2) exists by torsion. Varying it by a kernel
vector does not affect the pairing since y is in im_ℚ Cᵗ. Varying x
by C times an integral vector changes the result by an integer, and
one can vary y by Cᵗ times an integral vector with the same conclusion.
The pairing is nonsingular. If z pairs integrally with every y in the
saturation of the image then its restriction there agrees with an
integral functional extended to the ambient lattice, by primitivity.
Thus z differs from an integral vector by an element of ker C, so x
represents zero. Finiteness gives perfection. This pairing need not
be symmetric. It is intrinsic to the lattice with its bilinear form,
and in particular invariant under integral congruence.

In the situation of §1 the two cokernels identify with W/(U+V),
by restricting χ(−,w) to U or V for w∈W. These maps are onto by
primitivity and unimodularity, with the claimed kernel by orthogonality.
The images of the two transposes used in (2) also agree with the
corresponding images. For V this follows immediately from (3) since
its transpose is obtained by the automorphism A on the two-coordinate
quotient, extended by the identity on a chosen complement.

Under this common identification the two torsion forms are negatives.
Indeed for torsion classes choose representatives w=u+v, w'=u'+v'
with components rational in U and V. Then u solves the equation
in (2) for the first restriction, and that pairing is χ(u,u').
The other is χ(v,v'). Their sum is the integer χ(w,w'). This argument
works with a nontrivial common radical.

## 3. The torus and its linking pairing

Split π over ℤ. The pairing on V then has a zero block of size n−2
and the block B=NJ(I−A⁻¹). The quotient for B is identified by
x↦Jx with

    D_N = ℤ² / N(A−I)ℤ²,

since I−A⁻¹=(A−I)A⁻¹. The map x↦(N(A−I))⁻¹x modulo ℤ² identifies
D_N with the kernel of N(A−I) on ℝ²/ℤ². Reduction D_N→D₁ corresponds
to multiplication by N there. Taking A=g^m proves (1). In particular
the free factor is unchanged through all iterations.

Use the fibre orientation with intersection ω(x,y)=x₁y₂−x₂y₁,
so that ω(x,y)=−xᵗJ y. By §2 the ordinary pairing is the negative
of (2) on the block B. Therefore, using the representatives x,y of D_N,

    b_C(x,y) = (1/N) ω( (I + (A−I)⁻¹)x, y )   mod ℤ.                (4)

Indeed (I−A⁻¹)⁻¹=I+(A−I)⁻¹. Upon multiplication by N the integral
summand disappears.

For the mapping torus (t=1,z)∼(t=0,Az) orient by time followed by
the fibre. Its fundamental group is the semidirect product of ℤ²
by ℤ, so abelianization gives ℤ⊕D₁. To compute linking, take a multiple
s x=(A−I)c with c integral. The cylinder on a representative of c has
boundary representing s x in the fibre at zero. Correct by a chain
in that fibre to get equality of cycles. Intersecting with a translate
of y at an intermediate time gives ω(c,y). Dividing by s gives
ω((A−I)⁻¹x,y) modulo ℤ, as in
[Funar, Torus bundles not distinguished by TQFT invariants](https://arxiv.org/abs/1101.0509v2),
local arxiv-source.tex lines 2470–2501. This proves the pairing claim
including the sign convention. For odd d the same statement uses
monodromy −g^m. With even d the bundles are the cyclic covers of a
single mapping torus in the base direction.

## 4. Three growth calculations

The exact torsion order for even d is

    |D_N| = N²(λ^m + λ^{-m} − 2).

For odd d replace −2 by +2. In the even case, as an identity of formal
series one obtains

    exp(Σ_{m≥1} |D_N| t^m / (N²m)) = (1−t)² / (1−τt+t²).

This is the periodic point zeta function of g. The identity follows
by expanding three logarithms. It includes the multiplicities of
periodic points, not just the exponential rate.

For the categorical calculation use the sum G of all the simples
in D_fd(L) or D_fd(T). In the latter case take T for the single-step
embedding with the shift parameter d sufficiently large. Both have
their bounded finite-length heart A-mod, where in this paragraph A
denotes H⁰L. The actions f or v are t-exact, and the length of the
m-th iterate of G is the sum of the entries of T₀^m. This lies between
positive constant multiples of λ^m, by the positive eigenfunctional
ρ of the [rank calculation](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md#3-the-rank-and-the-irrational-half-plane).
For any real t let δ_t be the generator complexity of
[Dimitrov, Haiden, Katzarkov and Kontsevich](https://arxiv.org/abs/1307.8418v1),
local DHKK15.tex lines 449–487 and 551–573. For every heart object X,

    length(X)/length(G) ≤ δ_t(G,X) ≤ length(X).

For the lower bound use the weighted total cohomology length with
weight exp(−it) in cohomological degree i, where i is an integer.
It is subadditive in triangles by the long exact sequence, monotone on
summands and has the prescribed shift factor. For the upper bound use
a composition series, adding complementary summands of G with the
trivial split extensions at each step. Thus at all t

    h_t(f) = h_t(v) = log λ,         h_t(v[d]) = log λ + d t.

Inverting v gives [the stability line](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md#3-the-hyperbolic-action)
with translation length log λ. This last category has no split generator.
The complexity calculation above is on the finitely generated stages.
For the alternate enhancement with E=0 the entropy calculation for f
and v still holds even though both Euler pairings vanish. Formula (1)
requires the stated choice E=NπᵗJπ.

## 5. Every nonsingular symmetric linking pairing

The role of the choice of E can be seen even at the level of (2).

**Realization.** Given a finitely generated abelian group G and any
perfect symmetric bilinear form β on its torsion with values in ℚ/ℤ,
there is a connected split basic example over each field with Cartan
cokernel G and b_C isometric to β. Either determinant sign is possible
when G is finite.

We first need an even integral symmetric matrix X with these data and
with **negative** pairing −β. Here even means even diagonal. One can
use the even lattice realization of finite quadratic modules, see
[Xiao-Jie Zhu, Finite quadratic modules and lattices](https://arxiv.org/abs/2110.06783v1),
local arxiv-source.tex lines 666–685 and 718–725. In fact any finite
symmetric pairing has a homogeneous quadratic refinement. On each
cyclic generator e of order m choose a half q(e) of its self-pairing
with m²q(e)=0. For odd order choose the half in the m-torsion and for
even order either half works. Extend by the quadratic formula using
the cross terms of the prescribed pairing. This is well defined modulo
the orders of the generators. Apply the lattice theorem with the
negative sign and append a zero block for the free part.

Here is also an elementary construction using only the bilinear form,
which avoids quadratic conventions at 2.

* Work separately at each prime. If an element of maximal order l has
  self-pairing a/l with a a unit modulo l, split off that cyclic group
  orthogonally using its perfect restriction. Otherwise pair an element
  of order l with another by a value of denominator l, possible by
  perfection. At odd primes at least one of the two or their sum has
  unit self-pairing numerator. At 2 the remaining case is a pair of
  equal maximal order with numerator matrix of even diagonal and odd
  off-diagonal. It is invertible modulo l, hence the elements are
  independent and again their subgroup splits off orthogonally.
  Induction finishes the splitting.
* For a cyclic a/l choose the representative a of opposite parity to l.
  Apply the Euclidean algorithm to l/a taking nearest even quotients
  and negative remainders: l=q a−r. The absolute value of r is strictly
  smaller than that of a, since the coprime inputs have opposite parity.
  The property persists, giving an even continued fraction with minus
  signs. The tridiagonal matrix of its successive quotients with
  off-diagonals one has determinant ±l by the continuant recurrence.
  Its inverse has first entry a/l, so the first coordinate generates
  the required discriminant group.
* For l a power of two the binary numerator matrix is congruent modulo
  l to either H with off-diagonals one and diagonal zero, or
  B₂ with off-diagonals one and both diagonal entries two. Indeed the
  polynomial q(x)=xᵗB x/2 of an integral lift reduces modulo two to a
  nonsingular binary form. If it has an isotropic nonzero vector choose
  a partner of polar pairing one, adding the first vector if necessary
  to make the partner isotropic too. Otherwise use any basis. These give
  the two claimed models modulo two as polynomials. To lift agreement
  modulo 2^s to agreement modulo 2^{s+1}, change basis by I+2^s D.
  The correction divided by 2^s modulo two is xᵗB D x. It can be any
  binary quadratic polynomial homogeneous of degree two, since B is
  invertible modulo two. Taking polars gives the required matrix
  congruence.
* For H/l take X=lH. For B₂/l take η=±1 so l+η is divisible by 3 and
  use the integral even matrix

      X = [ (l+η)B₂⁻¹     I  ].
          [      I       ηB₂ ]

  Its Schur complement is lB₂⁻¹. Thus its determinant is l² and
  the first two rows and columns of its inverse give B₂/l. The two
  indicated classes generate, by perfection of the restricted pairing.

Now apply [the ordinary realization with the matrix X](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md#4-arbitrary-cartan-group).
There the restriction on V has matrix

    [ 1   0 ],             Q integrally congruent to
    [ l   Q ]              (−I₃) ⊕ H ⊕ X ⊕ (additional copies of H),

where l here denotes the column of ones. Its torsion classes can be
represented with first coordinate zero. Solving (2) on these
representatives gives exactly the form for Q, hence for X. By §2 the
ordinary algebra has the opposite form, β. Varying the number of
hyperbolic planes as in that realization changes the determinant sign
without changing the torsion pairing. This proves the assertion.

## Canonical implications

For one and the same expanding embedding the groups of ordinary
singularities record the periodic point counts of an integral torus
map, with an exact interpretation of their torsion pairing. Varying the
Euler form realizes all perfect symmetric linking pairings. This
uses ordinary K₀ and the pairing presented by the Cartan lattice.
It makes no assertion of an equivalence with a category of sheaves on
the three-manifold or of invariance of the pairing under arbitrary
singularity equivalences.
