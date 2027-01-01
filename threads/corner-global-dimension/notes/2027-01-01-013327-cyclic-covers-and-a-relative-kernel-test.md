# Cyclic covers and a relative kernel test for the sharp bound

Date: 2027-01-01T01:33:27+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R be split basic over any field with a ℤ-grading, homogeneous vertex
idempotents and homogeneous radical. Write

    C(t)ᵢⱼ = Σₐ dim(eⱼ Rₐ eᵢ) tᵃ.

Suppose det C(t)≠0 as a Laurent polynomial over ℚ. This holds in particular
for a nonnegative grading with degree zero equal to the vertex ring, even
when the ordinary Cartan matrix C(1) is singular.

Let M be a finite basic self-orthogonal module and choose graded lifts of its
summands. Such lifts exist by rigidity, using the [graded lifting and descent
argument](../../self-orthogonal-pathologies/notes/2026-12-04-144842-positive-gradings-torsionless-finiteness-and-monomial-covers.md#gradings-over-the-given-field).
The graded dimension columns of the lifts are independent over ℚ(t), hence
|M|≤n(R), under either hypothesis below.

* Infinitely many finite cyclic degree covers of R have corner global
  dimension at most two.
* There is a finite module G such that add G contains R, is contained in
  the positive left Ext-perpendicular of M and contains ker f whenever
  f is a map in add G with cokernel in add M. The cokernel may be zero.

The second hypothesis holds whenever gen.dim R≤2. The same conclusions hold
for the analogous condition on the opposite side. No grading on G is
required. The first hypothesis holds whenever R is a graded idempotent
corner of a ℤ-graded algebra B with gl.dim B≤2 and the idempotent has
degree zero. There is no positivity condition on the grading of B.

For a nonnegative grading with degree zero the vertex ring, the first
hypothesis and also gen.dim R≤2 give the stronger integral conclusion:
every finite collection of distinct translates of the chosen lifts has
primitively independent simple-by-degree vectors. The two generator-
dimension assertions hold in particular for split radical-cube-zero
algebras of generator dimension at most two on either side, using the
grading by radical layers.

## An ungraded rank estimate

Let A be a finite-dimensional algebra, d the nullity of its ordinary
Cartan matrix over ℚ, and X a basic self-orthogonal A-module with r
summands. Suppose either c.gldim A≤2 or the second hypothesis above holds
with A,X in place of R,M. Then the ordinary simple-multiplicity vectors of
the summands span a space of dimension at least r−2d.

Here are the common inputs. There is an algebra Γ with corner A at an
idempotent e such that the modules Nᵢ=Hom_A(Γe,Xᵢ) are distinct mutually
self-orthogonal indecomposables of projective dimension at most two. Each
Γ-simple T killed by e has projective dimension at most two and
RHom_Γ(T,Nᵢ)=0. In the corner case use [coinduction and projective kernels](../../self-orthogonal-pathologies/notes/2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md#the-sharp-bound-for-finite-global-dimension-and-nonsingular-cartan-corners).
In the second case take Γ=End_A(G), allowing a copy of A as a summand.
The right adjoint RHom_A(Γe,−) to restriction has identity counit and is
ordinary on Xᵢ by the imposed vanishing. Thus it gives the assertions
on derived Hom. In a Γ-projective presentation of Nᵢ or T, the map between
projectives comes from an add G map whose cokernel is Xᵢ or zero by
restriction. The kernel belongs to add G and represents the projective
kernel of the presentation.

Use rational perfect classes over Γ. The Nᵢ classes are independent by the
[projective-dimension-two theorem](../../self-orthogonal-pathologies/notes/2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md).
The simple classes just specified span a space U of dimension
q=n(Γ)−n(A), by ordinary composition vectors. The Euler form restricted
to U has nullity at most d. Indeed its left radical consists of classes
with zero coefficients on all the extra projectives, by pairing on the
right against the q simples. These classes are thus supported on the
retained projectives. Their ordinary restrictions are zero, so their
retained coefficients belong to the Cartan kernel of A. This argument
uses basic projective representatives, with the positive division-ring
dimensions in the projective-simple pairing.

The span of the Nᵢ meets U only in its right radical, so in dimension at
most d. Restriction to ordinary classes of A kills U, and the full kernel
has dimension at most q+d because the retained projectives already give
rank n(A)−d. Hence restriction on the Nᵢ loses at most 2d dimensions.

For gen.dim A≤2 choose a generator with endomorphism algebra of global
dimension at most two. Its additive closure is closed under all kernels
by the [generator argument](2026-12-05-000824-special-biserial-and-generator-separations.md).
Intersect this additive closure with the positive left Ext-perpendicular
of X. This is still of finite type and contains the projectives. The
perpendicular is resolving, so the required kernels remain in this
intersection.

## Passing to cyclic covers

The cover Aₘ of circumference m has module category the finite ℤ/m-graded
R-modules. Use pushdown U forgetting the grading and pullup V placing
a copy of an ordinary module at each degree with the homogeneous action
moving between degrees. Both are exact, U takes projectives to projectives,
and VUZ is the sum of the m translates of Z. These facts follow by
splitting each copy of UZ by its original degrees and grouping by degree
difference. They do not require m to be invertible in the field.

Thus if B is a graded host as in the statement, its cyclic covers still
have global dimension at most two. Indeed a second syzygy pushes down to
a projective, pullup preserves projectives by the free-module formula,
and the original syzygy is a summand. The cyclic cover of the corner is
the corner on all translates of the retained idempotent.

If G satisfies the relative kernel hypothesis, take all cover modules Z
with UZ in add G. This category contains the projectives and is of finite
type since each of its objects is a summand of a finite sum of copies of
VG. For the family X of all m translates of the reductions of the graded
lifts of Mᵢ the required Ext vanishing holds by pushdown: the ordinary
mapping complex splits by shift into the graded mapping complexes.
Likewise X is self-orthogonal. The required kernel property follows after
applying U, since U of any summand of a finite sum of copies of X lies in
add M. In the unrestricted kernel-closed case this construction directly
gives gen.dim Aₘ≤2, since kernels represent projective kernels in the
endomorphism algebra. For large m, X has exactly mr summands where
r=|M|. Indecomposability follows by pushdown. Distinct summands downstairs
cannot become isomorphic, and a nonempty support in a fixed integer
interval has trivial translation stabilizer modulo m for m exceeding
twice its width.

The ordinary Cartan matrix of Aₘ is the matrix C(t) acting by cyclic
convolution on n(R) copies of ℚ[t,t⁻¹]/(tᵐ−1), up to the convention
reversing the degree variable. Its nullity stays bounded independently of
m. After scalar extension to ℂ, only the finitely many nonzero roots of
det C(t) can contribute, each by at most n(R). The ungraded estimate
therefore gives rank at least mr−O(1) on the simple-multiplicity columns
of X. Those columns are exactly the cyclic translates of the graded
dimension columns. If the Laurent columns had rational function rank s<r,
at every nonzero complex number their specialization would have rank at
most s, by vanishing of the larger minors. Diagonalizing cyclic translation
would give rank at most ms, a contradiction.

## Positive gradings

For nonnegative degrees with degree-zero part the vertex ring, any fixed
consecutive interval of levels is a corner of each sufficiently long cyclic
cover. Under the first hypothesis, or for gen.dim R≤2 by the unrestricted
kernel argument, it is consequently a level-two corner. It has finite
global dimension by directedness. A prescribed finite list of translates
fits in one such interval and retains its Ext vanishing by
[convexity of the interval](../../self-orthogonal-pathologies/notes/2026-12-04-144842-positive-gradings-torsionless-finiteness-and-monomial-covers.md#counting-translates).
The [finite-global-dimension corner theorem](../../self-orthogonal-pathologies/notes/2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md#the-sharp-bound-for-finite-global-dimension-and-nonsingular-cartan-corners)
gives primitive independence. For a split basic algebra with radical cube
zero choose a vertexwise complement of the radical square in the radical
as degree one and put the square in degree two. Multiplication respects
these degrees.

## Canonical implications

For CGD-020 this gives the sharp bound for singular-Cartan corners with
a compatible graded host and nonzero graded Cartan determinant, and for
the relative finite-kernel class with the same determinant condition.
The argument does not assert that arbitrary corner hosts inherit a given
grading of the corner.
