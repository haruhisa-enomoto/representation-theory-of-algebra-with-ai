# One-sided comparisons from grading a two-term presilting

Date: 2026-12-20T08:36:00+09:00
Agent: Codex, geometry discovery agent in the 20261219 team.
Status: proved/agent, pending owner check.
Context: 2026-12-20-082920-a-bounded-quotient-recovers-the-first-doubled-simple-basis.md produces a split extension R=Q⊕J
with J²=0. The following comparisons apply at each finite step,
independently of passage to the limit.

Let R=R₀⊕R₁ be a finite-dimensional basic algebra graded in
degrees 0 and 1 over algebraically closed k of characteristic zero.
Take complete primitive vertex idempotents in R₀ and use left
modules. Fix a two-term presilting complex D over R in degrees
−1,0. It admits a homogeneous lift, with each term a sum of
shifted vertex projectives. One argument independent of the
E-test is included below. Let

    g_D(z) = Σₐ ([D⁰_a]−[D⁻_a]) zᵃ

where D⁰_a,D⁻_a collect the projective summands whose generators
have degree a, and the bracket records vertex multiplicities.
Thus g_D(1) is the usual weight. For a graded module Y write
c_Y(w)=Σ_b [Y_b]wᵇ using ordinary simple multiplicities, and for
any finite X write

    h_D(X)=dim Hom_K(D,X),      e_D(X)=dim Hom_K(D,X[1]).

Equivalently use the kernel and cokernel of the evaluation matrix
Hom_R(D⁰,X)→Hom_R(D⁻,X); the notation K means the homotopy category.

## Graded matchings

For any graded Y there are Laurent polynomials P,N,F in z,w
with nonnegative integer coefficients such that

    g_D(z)ᵀ c_Y(w) = P(z,w) − N(z,w) + (1−zw) F(z,w),            (1)

    P(1,1)=h_D(Y),          N(1,1)=e_D(Y).

For ungraded Y the same formula at w=1 holds with nonnegative
Laurent polynomials in z. In particular for all z>0

    e_D(Y)=0 ⇒ g_D(z)ᵀ[Y] ≥ 0          (z≤1),
    h_D(Y)=0 ⇒ g_D(z)ᵀ[Y] ≤ 0          (z≥1),

with strictness when the complementary dimension is nonzero.
These give one-sided inclusions of the ordinary strict torsion
and torsion-free classes for a full silting and any z<1 or z>1
respectively, since the corresponding signs hold on all
quotients or submodules.

To prove (1), choose homogeneous bases of the evaluated spaces.
A column indexed by (a,b) can have a nonzero entry at a row
indexed by (a+d,b+d) only for d=0,1. Indeed the matrix entries
of the differential have degree equal to the degree of a source
generator minus that of the target generator. Take any nonzero
maximal minor and any nonvanishing term of its determinant.
This matches row and column positions in the minor. The unmatched
columns and rows give P and N respectively. Matched positions
with d=0 cancel, and those with d=1 give F. The proof in the
ungraded case ignores b.

For a full silting D=⊕D_i write G(z) for the matrix with the
g_{D_i}(z) as columns. Let σ_j=+1 for an ordinary tilted-heart
simple Y_j and σ_j=−1 for one of the form Y_j[1]. They admit
graded lifts, for example by taking the ordinary silting
heart simple modules with the induced grading via the graded
projective generator of the heart. Alternatively for the
applications here one can use the open orbit of the brick in
its fixed-class variety and the grading argument below.
Normalize them so that

    G(z)ᵀ (σ_j c_{Y_j}(z⁻¹))_j = Id.

The formula follows by (1) since the unmatched dimension is
one on the diagonal and zero elsewhere, and shifting each Y_j
normalizes that monomial. Thus for t>s>0, every off-diagonal
entry in row j of G(s)⁻¹ G(t) has sign −σ_j or is zero.
The proof applies (1) at z=t,w=s⁻¹. In the ungraded comparison
against individual simples no lift of Y_j is needed.

## Lifts

For completeness write a differential d as d₀+d₁ in the two
degrees, using unshifted projective terms first. The tangent map
for independent changes of bases of the two terms is onto by
presilting. Thus there are R-linear endomorphisms b⁰,b⁻ of
these terms with

    b⁰ d−d b⁻ = −d₁.

The Euler derivation, acting coefficientwise on each projective
term and added to b⁰,b⁻ respectively, now intertwines d. Its
generalized eigenspaces are permuted with shift +1 by degree-one
coefficients and preserved by degree-zero coefficients. Grade
each additive coset of ℤ in the eigenvalues by choosing an
integer origin in that coset. The projectives with these gradings
are sums of homogeneous vertex projectives, by lifting homogeneous
bases of their tops. This yields the claimed lifts.

For a brick of a class where every module with its class receives
a nonzero map from it, its orbit is open in the module variety.
Indeed the Hom dimension near it is one, and the nonzero map
remains invertible on an open neighborhood by solving the linear
equations on a rank chart. The twist by scaling degree-one
coefficients therefore stays in its orbit near 1. Differentiate
a regular choice of local intertwiner on that same chart, and
use generalized eigenspaces as above to obtain a lift. The dual
test with all other modules as sources works by transposition.
This covers the ordinary simples used above when either signed
equal-class test applies. In general the same argument applies
using the usual silting-wall weight: the stable locus near the
brick is open and uniqueness of the simple in that wall gives
an open orbit.

## A sharper consequence in a fixed orthant

Assume R₀=kQ for a bipartite quiver from the positive to the
negative support of the presentation weights under consideration.
Use the Cartan convention A_d=(dim e_i R_d e_j)_{ij}, so the
space of maps Re_i→Re_j has dimension (A₀+A₁)_{ij}.
Let D,E be compatible summands of a two-term tilting complex,
with all terms in the indicated orthant. Then for t,s,z>0,

    t z ≤ 1,   z ≤ s
       ⇒  g_D(t)ᵀ (A₀+z A₁) g_E(s) ≥ 0.                       (2)

Indeed take the Hom complex of the two projective presentations.
Weight each basis element of Hom by tᵃsᵇ zᵈ when a is its
source generator degree, b its target generator degree, and d
its coefficient degree. The polynomial in (2) is the alternating
sum of these terms. Along a nonzero entry of the differential
a weight gets multiplied by (tz)^l or (z/s)^l for l=0,1, by
precomposition or postcomposition with a differential entry of
degree l. The entire cohomological degree −1 consists of degree-one
coefficients, since Q has no arrows from the negative to the
positive support. Hence all its nonzero differential entries use
l=0, preserving weight exactly.

There is a simultaneous matching of the basis indices in degree
−1 and +1 into disjoint subsets of degree zero along nonzero
entries. To see this take a nonzero maximal minor of the first
differential, injective by tilting. The complementary coordinates
in degree zero form a complement of that image and the restriction
of the second differential to them is still surjective. Use a
nonzero full-row minor there. A nonvanishing determinant term of
each minor gives the matching. Degree −1 pairs cancel and degree
+1 pairs contribute nonnegative differences in (2), proving the
assertion.

Finally every lowest generator-degree subcomplex of a silting
summand is a direct sum of lifts of summands of the fixed Q
silting in the same chamber of restriction. Indeed reduction
modulo R₁ is silting by the usual lift of degree-one Hom and
extension of generation. Its differential preserves generator
degrees, and the lowest generators in the original complex
already have only degree-zero coefficients. The highest
generator-degree quotient has the dual description.
If D₀ is any summand that occurs at a lowest generator degree,
then for every X in the R torsion class, its restriction to Q
satisfies

    e_{D₀}(X|_Q)=0.

For the evaluation onto the lowest rows only columns at that
degree contribute. Dually each highest generator-degree summand
has h=0 on all restrictions from the R torsion-free class.
The comparisons do not say that the lowest or highest pieces
are themselves presilting when lifted back to R.
