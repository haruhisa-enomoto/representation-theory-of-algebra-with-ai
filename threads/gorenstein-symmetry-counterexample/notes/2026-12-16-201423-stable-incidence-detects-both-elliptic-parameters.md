# The two parameters of the elliptic family are visible in ranks on stable modules

Date: 2026-12-16T20:14:23+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use any elliptic curve E in [the functor construction](2026-12-16-200714-an-exact-faithful-functor-to-an-irrational-tilt-of-any-elliptic-curve.md)
over an algebraically closed field. Let z=(x,y)∈E², with
M_y=O(y−0), Ψ_z=t_{−x}^*(−)⊗M_y. Use the family K_z representing

    (X,Y) ↦ RHom_E(B₀ X, Ψ_z B₀ Y)

on the initial A-mod, as in [the Szegő kernel calculation](2026-12-16-201006-elliptic-szego-kernels-give-periodic-blocks-for-the-fully-faithful-lift.md).

**Theorem.** There is a choice in the construction of B for
which the numbers

    h_z(X,Y) = dim Hom_E(B₀ X, Ψ_z B₀ Y)                              (1)

on pairs of stable modules of dimension (1,1) at p,o and zero
elsewhere determine z uniquely. In fact two projective planes
of such modules suffice. In particular the parameter action

    Γ K_z ≃ K_{g⁻¹ z}

is faithful on isomorphism classes of kernels, and the exact
period is the point period. The periodic kernels are precisely
those at torsion pairs. This includes special parameters where
one may need more terms than the two in the Szegő matrix.

The chosen functor does **not** preserve semistability in
general. The stable objects used in the proof have the same
class, yet their images include a varying unordered triple of
line bundles together with factors of different phases.

## 1. A freedom in the common matrices

We use the notation of [§3 of the elliptic construction](2026-12-16-200714-an-exact-faithful-functor-to-an-irrational-tilt-of-any-elliptic-curve.md#3-the-divisors-and-the-linear-algebra-proving-5).
Take three indices t₁,t₂,t₃ in one block of the four-group
partition. Their divisors D_t coincide. Choose nine different
points q₁,…,q₉ of this common divisor away from the matched
partners of the three indices. These numbers are small compared
with the original σ.

Write u for the common position physically at o on all labels.
We may vary the common row u of the map φ independently on
each old label i≠p by adding any fixed matrix supported on
these nine rows q and three columns t, times a suitable nonzero
scalar. The extra component stays fixed. Here the matrix is a
map U→T. We justify the assertion including compatibility with
the feedback equation.

In choosing the inverse coefficients B^y_{tq} at q impose

    B^y_{tq}=0         on those three by nine positions
                       for y=b₀ and y in the sixteen positions.

The specified b₀ column already has this property. In the
matching argument each target row loses at most nine pairs,
so the same proof works with

    16 · (2⌊σ/8⌋−9) ≥ 2σ,

which holds for the five levels. The open conditions of
invertibility remain nonempty individually because the sixteen
columns can be completed freely inside a subspace of codimension
at most three containing the nonzero b₀ column. After making
these choices, the proposed changes of the forward coefficient
row u leave the indicated seventeen inverse columns fixed by
matrix multiplication. Avoid the finitely many forbidden
scalars to retain invertibility. The surjections on individual
old labels still have the same kernels and identifications.
The operators R_y for the seventeen positions are unchanged.
Consequently the solution of (5) and the construction of d
work with these individual maps φ_i in place of φ, one per
summand of X_off, using their individual coefficients for the
unit paths. In particular the same naturality holds.

Recall that at p,o there is an independent arrow g_{u,i} for
each of the n=17 labels. All the added paths ℓ end at c, hence
vanish on modules supported at p,o. Set the arrow to the extra
coordinate of o to zero as well as the arrow on old label p.
Keep one of the other sixteen common coefficients unchanged
and use it to cancel their common part, by choosing the sum
of these arrow values zero. Thus for any linear space of
dimension at most fifteen in the nine-by-three matrices, we
can arrange that its projectivization occurs in (6) there.
Use one modified coefficient per basis vector and absorb the
nonzero scalars in the chosen arrow values. Every resulting
nonzero projective point gives a stable module in 𝓗. Indeed
at stage zero the only possible proper nonzero subobject is
at o, and the [two-vertex stability argument](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md#4-stable-objects-from-the-finite-stages)
applies.

## 2. Two small linear systems of modifications

For m=2,3 put Q_m=q₁+⋯+q_{3m}. Consider matrices of maps

    O³ → ⊕_{q∈Q_m} k(q).

We claim there is a three-dimensional space of these matrices
on which the surjective members have among their kernels a
general triple

    A₁⊕A₂⊕A₃,     A_i ∈ Pic^{−m} E,       A₁ A₂ A₃ ≃ O(−Q_m).         (2)

General here means every ordered triple in a dense open of the
irreducible surface of triples with this product.

To see this, first fix pairwise distinct lines as in (2).
For the first two columns of an embedding of the triple in
O³ take any maps from A₁ and A₂ independent in every fibre.
They form a nonempty open of dimension 6m. Indeed the dual
lines are generated by sections, and dependence in a fixed
fibre has codimension two, whereas the point varies in a
curve. The quotient is a line of degree 2m. Maps from A₃
to O³ map isomorphically onto maps from A₃ to this quotient
by acyclicity of A₃⁻¹ A_i for i=1,2. Choose the last column
to have determinant a nonzero multiple of the given section
cutting out Q_m. Thus the choices have dimension 6m+1. The
cokernel is a single point sheaf at each point of Q_m by
the simple zeros.

Taking the isomorphisms of this cokernel with the stated
target adds 3m parameters. Passing to the quotient map forgets
the identification of the kernel, of dimension three since
the lines are pairwise distinct. The independence condition
is invariant under this group. Thus in the projective space
of matrices of dimension 9m−1 the maps obtained form a
constructible subset of dimension 9m−3. Its closure has
codimension two, and a general projective plane meets it
away from the boundary by the projective dimension theorem
and avoidance of the smaller closed subsets. This works
for a general triple with a **single** plane. Indeed the
incidence is constructible in the product of the parameter
surface and the Grassmannian, by the same construction in
families using the Poincaré line bundles. Each fibre over
a distinct triple contains a dense open, so the incidence
contains a dense open of the product. A general plane
therefore works on a dense open of the surface.

Use the sum of the two three-dimensional spaces from this
argument in §1, extending the smaller by zero at the other
three points. They use only six of the available directions.
For the corresponding modules X from the open for m, the
image B₀ X is the direct sum of

    (A₁⊕A₂⊕A₃)[1],         O^{N−3}[1],          ⊕_{q∉Q_m} k(q),        (3)

with q ranging in Ω. This also proves failure of preservation
of semistability. The last two terms have distinct phases.

## 3. Detecting the parameter

For both X,Y in (3) with the same m, the terms of (1)
involving a fixed summand have constant total dimension as
the two triples vary, for each fixed z. This follows from
disjoint degrees for the line bundles, Riemann–Roch and
the fixed point supports. The varying contribution is

    # { (i,j) | A_i(X) ≃ A_j(Y) ⊗ M_{y−mx} },                           (4)

since translation by −x changes a line of degree −m by
tensoring with M_{−mx}. The generic value of (4) is zero.

For any two different values h,h′ of y−mx there exist two
triples in the specified opens giving a coincidence for h
and none for h′. Indeed impose just A₁(X)=A₁(Y)⊗M_h on the
product of the two triple surfaces. This is an irreducible
three-dimensional translate of E³ projecting onto each
surface. None of the nine coincidences for h′ contains it,
as the second line of each triple can still be varied
independently. Avoiding the finitely many proper closed
subsets gives the assertion. Thus subtracting the generic
constant from (1) detects y−mx. The two detected values
y−2x and y−3x recover x and y over every field in the
statement, without a separability issue.

Finally g^l−1 on E² is an isogeny for every l>0 since the
integer matrix has nonzero determinant. Every periodic pair
is therefore torsion, and every torsion pair is periodic
by the invertible action on a finite group. The kernel
comparison and (1) prove the period assertion.
