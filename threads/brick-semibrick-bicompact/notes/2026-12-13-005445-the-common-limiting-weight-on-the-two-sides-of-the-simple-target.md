# The common limiting weight on the two sides of the simple target

Date: 2026-12-13T00:54:45+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [minimum model B and simple target F](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over an algebraically closed field, the strict cut (t,f) and a
nonzero separator θ. Let A run over the finite stages of F. Use
the old primitive idempotents e_i of B to write

    L_A = (dim e_i A e_j)_ij,      p_A=−L_Aᵀ θ,      q_A=L_A θ.

The two vectors are strictly positive and decrease coordinatewise
because A belongs to f on the left, D(A_A) restricts into t
and the increments A'/A have the opposite signs. Denote the
limits by p and q, respectively. Thus p_i=b_l(F e_i) and
q_i=b_r(e_i F) in the notation of the
[two length functions](2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.md).
Use D for k-duality. No escape for the original limit R is assumed.

**Theorem.** We have p=q, also in all projective coordinates
of F. Write b_F for this common vector. It is the decreasing
limit of the largest tangent vectors b(A) for the shifted Hom
functions at the finite stages, expressed in old coordinates.
In particular

    θᵀ L_A θ > 0,         θᵀ L_A θ → 0,

and b_F is zero or a positive multiple of a point of the state
simplex J. One always has b_F≤b(B), with b(B) the tangent
from Claim 89. Equality with that first tangent is not asserted.

There are also left and right matrix ranks attached to this
vector. Each is a limit of ranks on finite modules obtained from
two-term silting, with the estimates below. We do not identify
the two ranks on arbitrary matrices.

## Comparing the finite stages

Use weights in B-coordinates. At A their new coordinates are Mᵀx,
where M has columns the simple restrictions. In particular M is
nonnegative unimodular. For x integral and sufficiently near θ
in direction, the two-term presilting U_x over B extends to the
one at A by Claim 95. Write

    U_x^A = A⊗_B U_x,       M_x^A = H⁰U_x^A,       N_x^A = H⁻¹ν_A U_x^A,

where ν_A is the Nakayama functor. The complexes are resolutions
of M_x^A and, after ν_A, shifted coresolutions of N_x^A. For the
first assertion the strict test uses the dual regular module in t
and for the second the regular module in f.

Put E_A(g,h)=dim Hom(U_g^A,U_h^A[1]), in the homotopy category,
and extend by homogeneity and continuity locally. For A⊆A' the map
on these shifted Hom spaces is surjective near θ. Indeed Z=A'/A
has D Z∈f on dualizing its right action. Thus Z⊗_A M_h^A=0 for
all such h by the numerical torsion-free test. The complex
Z⊗_A U_h^A has cohomology only in degree −1. So

    Hom(U_g^A,(Z⊗_A U_h^A)[1]) = 0

in the derived category by amplitude. Use the short exact sequence
of complexes for A→A' and adjunction. This proves E_A'≤E_A in a
neighborhood depending on the two stages.

The [local first-order formula](2026-12-12-164738-the-limiting-weights-of-the-two-regular-modules-and-the-tangent-of-shifted-hom.md#local-first-order-formula)
applies in these coordinates since the cone of integral coverage
at each fixed stage contains a neighborhood in direction. Its
tangent support set P_A is in the nonnegative orthant, by
nonnegativity of M. We have P_A'⊆P_A by the preceding comparison.

To give the bounds on the largest point b(A) of P_A, fix A.
Choose lower and upper full chambers approaching θ strictly from
below and above coordinatewise with nested classes on each side.
These same comparisons work in the new coordinates. Write S_ij
for the natural interval algebras formed over A with the two
chambers. As in Claim 95 these intervals are classical and faithful.
All sufficiently long B-labels lift to A, lie in each fixed
interval and are faithful over A. Restricting the natural actions
to germs on such labels gives a map

    S_ij → F

whose image is a stage containing A. Indeed the two sign tests
on S_ij/A pass to the image and characterize stages in the germ
algebra.

For each fixed upper chamber j, take i sufficiently large. Then
S_ij belongs to f on restriction. Recall why the
[one-endpoint argument](2026-12-12-164738-the-limiting-weights-of-the-two-regular-modules-and-the-tangent-of-shifted-hom.md#one-endpoint-fixed)
works here. In mod A the torsion-free quotient for the lower
chamber of each fixed M_h^A in chamber j stabilizes to the quotient
for the cut, by testing its finite torsion radical. Its class
in the old coordinates is L_{S_ij} h. Use a basis of interior
points for stabilization of the matrix, and the finitely many
unit translations realizing each S_ij e_a as a submodule of
such a quotient, by the
[interval theorem](2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md).
This gives the f assertion. On that chamber the gradient of
E_A(θ,−) is −L_{S_ij}ᵀ θ.

Each coordinate of this gradient satisfies

    p_a ≤ −θ[S_ij e_a] ≤ (p_A)_a.                                (1)

For the first inequality remove the ordinary kernel of the map to
the germ image, which belongs to f as a submodule. The resulting
stage has negative weight on the column bounded below in absolute
value by p_a. The second uses S_ij/A∈t, with signs checked after
restriction. By the opposite proof the negative gradient of
E_A(−,θ) at the lower chambers has analogous bounds q and q_A.

For any strictly positive direction u take the upper chambers
through points θ+s u+o(s) with s decreasing to zero. The gradient
pairings with u tend to the corresponding tangent value H_A(u)
by the subgradient inequalities. The gradients also decrease
coordinatewise along such a nested sequence. Indeed choose the
stabilizing lower indices increasing cofinally. Restriction of
the natural actions between the nested intervals has kernel in f
as just proved, and cokernel in t since it is a quotient of the
later algebra modulo A. This works on each column. To see that
the limit is independent of the sequence, interleave cofinal
subsequences of two choices. The required containment of torsion
classes follows by the fixed generator and cogenerator tests.
Consequently H_A(u)=b(A)·u for one vector b(A) on the positive
orthant. It is the largest point of P_A by the support formula,
and the opposite calculation gives the same vector. We obtain

    p ≤ b(A) ≤ p_A,           q ≤ b(A) ≤ q_A.                      (2)

These inequalities prove p=q and the theorem on the tangent
vectors by exhaustion. The same argument uses any complete
orthogonal list of primitive idempotents of a fixed earlier
stage in place of the e_i for the degree bounds. Equality on the
projective group also follows directly from the isomorphism on K₀
and additivity. Since θ·q_A=−θ·p_A, the common limit has θ-value
zero. Use strict positivity of the quadratic at finite stages from
Claim 95. The state assertion follows from nonnegativity on every
projective, again using the common limiting functional.

## Two rank formulas

For x a fixed m-by-n matrix with entries in A, use rank on
columns of a left module W, denoted rk_W(x). For row vectors
define

    p_A(x)=−θ[A^{1×m} x],          q_A(x)=θ[D(x A^{n×1})].

The two images are left and right submodules, respectively.
Their values are nonnegative and decrease as A grows, since
the increments are quotients of sums of A'/A. Their limits are

    p(x)=b_l(F^{1×m} x),          q(x)=b_r(x F^{n×1}).

In fact all later increments of each image are in the appropriate
torsion class and the stages exhaust the image. We claim

    p(x) ≤ lim_{g/s→θ} rk_{N_g^A}(x)/s ≤ p_A(x),
    q(x) ≤ lim_{g/s→θ} rk_{M_g^A}(x)/s ≤ q_A(x),                  (3)

where g is integral and s>0. In particular the inner limits exist.
Thus p and q are Sylvester matrix ranks when b_F is nonzero,
after normalizing by the sum of its coordinates. They have the
same prescribed state on projectives and each dominates the least
rank in [Claim 100](2026-12-13-002435-ranks-on-the-simple-target-and-limits-along-negative-labels.md).
With zero b_F they vanish identically.

Here is the first calculation. Put C_A=A^{1×n}/A^{1×m} x. The
kernel of x on columns of N_g^A is Hom_A(C_A,N_g^A). By duality
on the projective resolution and the submodule support formula,

    hom_A(C_A,N_g^A) = hom_A(M_g^A,C_A) − g[C_A]
                     = g[t C_A] − g[C_A]

for g sufficiently near θ in direction. The last equality uses
that the fixed torsion radical lies in the strict torsion class
there and its quotient in the strict torsion-free class. We use
hom for dimension over k and g[X] for the weight on the restricted
composition vector. Also |N_g^A|=−g[{}_B A]. Subtraction gives
the inner limit p_A(x)−θ[t C_A].

The map C_A→F^{1×n}/F^{1×m} x kills t C_A since the target is
in t^⊥. Hence t C_A embeds into F^{1×m} x / A^{1×m} x. It lies in
one of the finite increments, a member of t. Its θ-value is bounded
above by that of the increment by quotient closure, hence by
p_A(x)−p(x). This proves the first row of (3). Apply the opposite
argument to the transpose for the second row. For scalar idempotents
these functions have the values in the first part and the same
holds on matrix idempotents by the generating submodule formula.
Formula (3) proves the rank axioms by passing the finite rank
inequalities through the two limits.

## Canonical implications

The two limiting weights for F agree, independently of escape
in the original construction. Thus the alternative involving
a positive length on just one side is unnecessary in Claims 96
and 99. The values on general matrices in (3) need not be assumed
equal in using these conclusions.
