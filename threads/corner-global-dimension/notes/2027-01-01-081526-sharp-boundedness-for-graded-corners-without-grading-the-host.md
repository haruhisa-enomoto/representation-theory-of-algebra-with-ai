# Sharp Boundedness for graded corners without a grading on the host

Date: 2027-01-01T08:15:26+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R be a split basic finite-dimensional algebra over any
field, with corner global dimension at most two. Suppose R has
a ℤ-grading, homogeneous radical and degree-zero vertex
idempotents. Suppose also that

    det C(t) ≠ 0,       C(t)ᵢⱼ = Σₐ dim(eⱼ Rₐ eᵢ) tᵃ.

For every finite basic self-orthogonal right module M, the
graded dimension columns of its indecomposable summands, with
any graded lifts, are independent over ℚ(t). In particular

    |M| ≤ n(R).

No grading on the ambient algebra is required. This proves
the sharp bound in particular for **all positively graded
split level-two corners** with degree zero the vertex ring,
including **all split level-two corners with radical cube
zero**. In the last case pass to basic representatives, take
a vertexwise complement of the radical square in the radical
in degree one, and put the radical square in degree two.

The result removes both extra hypotheses from the
[graded count for corner algebras](2027-01-01-013327-cyclic-covers-and-a-relative-kernel-test.md)
when the corner dimension is at most two. We first prove a
specialization result for exact Grothendieck groups.

## Forgetting degrees in a resolving subcategory

Suppose R is graded as above, and let C be any full resolving
subcategory of mod R closed under summands. For this step the
determinant and corner conditions are unnecessary. Suppose for
some m≥0 the indecomposable summands of m-th syzygies in C
are gradable and of finite type. This refers to minimal
syzygies, and the projectives may always be included.

Let C' consist of the finite graded modules whose underlying
objects are in C. Use the inherited exact structures,
degree-zero maps upstairs, and rational coefficients throughout.
Put

    A=ℚ[t,t⁻¹],      H=K₀(C')⊗ℚ,       K=K₀(C)⊗ℚ,

where t shifts every degree up by one. Then H is a finite
A-module and forgetting degrees induces an isomorphism

    H/(t−1)H  ≅  K.                                               (1)

Indeed finite graded indecomposables remain indecomposable
upon forgetting, by the
[graded endomorphism-ring argument](../../self-orthogonal-pathologies/notes/2026-12-04-144842-positive-gradings-torsionless-finiteness-and-monomial-covers.md#gradings-over-the-given-field).
Two lifts of an indecomposable differ by translation up to
isomorphism. Decompose an ungraded isomorphism and its inverse
into homogeneous parts. Some degree-zero product contributing
to the identity is a unit by locality. Graded projective covers
are ordinary covers upon forgetting, by homogeneity of the
radical. Partial graded projective resolutions therefore
generate H over A by a finite list of projectives and m-th
syzygy types. Moreover the images in H/(t−1)H of graded
objects of bounded dimension form a finite set. Indeed over
the fixed algebra the dimensions in a fixed number of steps
of a minimal resolution are bounded in terms of the starting
dimension, so only bounded multiplicities from this finite
list are used.

For any gradable X in C write ⟨X⟩ for the class of a graded
lift in H/(t−1)H. The key point is additivity on **ungraded**
short exact sequences with gradable terms. Fix such a sequence

    0 → X → Y → Z → 0

and arbitrary gradings on the three terms. Replace each term
by the sum of all its translates indexed by ℤ. Each ordinary
map induces a graded map of these sums, sending its homogeneous
part of degree a on translate i to translate i−a. This gives
an exact sequence, since at each fixed degree it identifies
with the given one.

Keep just translates 1 through L in Y and Z, and project
the output to these translates in Z. Call the two sums
Y_L and Z_L. The resulting map Y_L→Z_L has cokernel of
bounded dimension independently of L. Only boundedly many
discarded translates of Y can reach this interval, as the
degrees of all components are fixed. Add a graded projective
P_L of bounded dimension to obtain a surjection

    Y_L ⊕ P_L → Z_L

with kernel K_L in C'. The translates of X at a fixed
sufficient distance from the two endpoints map injectively
into K_L, by the original map into Y_L with zero P_L
component. Their sum X'_L omits only boundedly many
translates from 1 through L. Since

    dim K_L = L dim X + dim P_L,

the injection has cokernel of bounded dimension. Add another
graded projective Q_L of bounded dimension to get an epimorphism

    X'_L ⊕ Q_L → K_L.

Its kernel T_L belongs to C' by resolvingness, and has
bounded dimension. Both projective additions are possible
by lifting graded projective covers of the indicated
cokernels. No membership of these cokernels in C is needed.

It follows that L(⟨Y⟩−⟨X⟩−⟨Z⟩) lies in a fixed finite set
as L increases, by the bounded-dimension observation applied
to the three error terms and the omitted copies of X. This
proves additivity over ℚ.

Finally assign to any X in C the alternating sum of ⟨−⟩
on a projective resolution stopped at the m-th syzygy,
including that syzygy. These terms are gradable. This
assignment is independent of the resolution since redundant
projective summands cancel, and is additive by the horseshoe
lemma and the additivity just proved on the three terminal
syzygies. It is inverse to forgetting, as seen on gradable
objects by using graded resolutions. This proves (1).

## Gradability of second syzygies

For R as in the theorem, the second syzygies have finite
type by lifting projective presentations to a host of
global dimension at most two. We explain why the types
are gradable even over finite fields.

Extend scalars to k(u) for an indeterminate u. The host
still has global dimension at most two. Indeed a
finite-dimensional division algebra over k remains a
division algebra after this extension, since polynomials in
a central variable over it have no zero divisors. Thus the
semisimple quotient remains semisimple with the same simple
types, and the extended simple resolutions give the bound.
The same observation on residue division algebras shows
that an indecomposable module stays indecomposable.

Now let X be one of the second syzygy types. Over k(u)
its twists by the integral powers of the grading
automorphism acting in degree a by uᵃ range through only
finitely many types, again by the corner bound. Consequently
there is an invertible operator h on the extended X
satisfying, for some integer b>0,

    h(xr) = u^{b·a} h(x)r                  (r homogeneous of degree a).

Here the exponent is the product b·a. Over an algebraic
closure use the generalized eigenspaces of h. Degree a
moves eigenvalue λ to λu^{b·a}. In each orbit of
multiplication by uᵇ choose an origin and use the integer
exponents as degrees. This grades X over that extension.
A grading with this fixed finite degree list is given by
polynomial equations over k on projection matrices. Hence
there is one over a finite extension of k by taking a
closed point of the nonempty affine scheme. Restricting
scalars grades a finite direct sum of copies of X, and
the indecomposability argument used in (1) gives a grading
on X itself.

## Applying both sides of the pairing

Write M=⊕ᵢMᵢ. Each Mᵢ is gradable by rigidity, by the
[graded lifting and descent argument](../../self-orthogonal-pathologies/notes/2026-12-04-144842-positive-gradings-torsionless-finiteness-and-monomial-covers.md#gradings-over-the-given-field).
Take C to consist of the X with Ext_R^{>0}(X,M)=0. This
is resolving and contains the Mᵢ. Put n=n(R). The
[exact group calculation for a level-two corner](2026-12-31-194250-resolving-subcategories-of-level-two-corners.md#the-exact-group)
gives dim K=n. By (1), H localized at the prime (t−1)
has residue dimension n. Its generic rank is at least n
because the graded dimension map to Aⁿ sends the n
projective classes to the columns of C(t). It follows
by the structure theorem over this local principal ideal
domain that this localization is free of rank n. In
particular

* the projectives form a basis after tensoring with ℚ(t),
* any class with graded dimension zero vanishes modulo t−1.

Suppose the graded columns of the Mᵢ are dependent. Clear
denominators and cancel common powers of t−1, giving
coefficients fᵢ∈A with aᵢ=fᵢ(1) not all zero. The second
observation gives

    Σᵢ aᵢ[Mᵢ] = 0  in K.                                         (2)

The first observation gives another identity. Fix the
graded lifts and use as a function of graded X in C' the
Laurent polynomial

    Σᵢ fᵢ(t) Σ_d dim Hom_R^d(X,Mᵢ) tᵈ,

where d denotes the degree of the homogeneous map. This
is additive on conflations by Ext¹_R(X,Mᵢ)=0, and is
semilinear with t acting by t⁻¹ in the input. It vanishes
on the projectives by the given graded relation, so is
identically zero by the generic basis property. Evaluation
at 1 and (1) therefore give

    Σᵢ aᵢ dim Hom_R(X,Mᵢ) = 0   for every X in C.                  (3)

To see the contradiction we recall the relevant part of
the [corner argument](2027-01-01-005206-two-orthogonality-conditions-for-corner-summands.md#the-two-restrictions).
Choose R=eBe with gl.dim B≤2. Retain e and the projective
types U with Ue in C, giving Γ. Equivalently use an
additive generator of these projectives with eB included.
The coinductions Nᵢ=Hom_R(Γe,Mᵢ) have projective dimension
at most two and are distinct mutually self-orthogonal
indecomposables. Hence their perfect classes are independent
by the [projective-dimension-two theorem](../../self-orthogonal-pathologies/notes/2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md).
The map from the rational perfect group of Γ to K kills
precisely the span of the classes of the simple Γ-modules
killed by e, by the exact group calculation. These simple
classes are perfect and remain independent in the ordinary
module group.

By (2) the class Σᵢ aᵢ[Nᵢ] belongs to this span. By (3)
it is zero in the ordinary group, since evaluation on each
projective over Γ gives exactly the Hom dimensions at
the corresponding Ue in C. It is therefore zero in the
perfect group, contradicting independence. This proves
the theorem.

## Canonical implications

CGD-020 holds for every split level-two corner with the
indicated graded Cartan determinant, including the radical-
cube-zero case. The proof uses the ungraded host only.
The general case without such a grading remains open.
