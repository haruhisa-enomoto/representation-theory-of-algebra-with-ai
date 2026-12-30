# Testing rigidity in the limit by fixed modules

Date: 2026-12-21T23:36:10+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Throughout, A is finite-dimensional and E-finite over any field k.
Work with two-term complexes d=(P⁻→P⁰) of finite left projectives in
degrees −1,0. Write |Z| for k-dimension and hom for dimension of Hom.
Set D=max(1,dim A). Use coordinates in the basis of indecomposable
projectives, paired with modules by hom. Put

    s_d = total number of indecomposable projective copies in both terms,
    g_d = [P⁰]−[P⁻],       M_d = coker d,      N_d = ker(νd),

where ν is the Nakayama functor on projectives. We allow shifted
projectives, nonminimal maps and contractible summands. Normalize
only when s_d>0. Write

    c_d(Z)=hom(M_d,Z),      b_d(Z)=hom(Z,N_d),
    H_g(Z)=max_{L⊆Z} g[L],  B_g(Z)=H_g(Z)−g[Z].

Thus B_g is the maximum of −g on quotients. We use the letter B
for a function in this note. The two terms c_d,b_d are the kernel
and cokernel dimensions for Hom(d,Z). In particular

    c_d−b_d=g_d,     c_d≥H_{g_d},      b_d≥B_{g_d}.

For the inequalities apply the identity at a submodule and use
monotonicity of c_d. In the homotopy category K of projectives set

    e(d,u) = dim Hom_K(d,u[1]) = hom(M_u,N_d),    e(d)=e(d,d).

Indeed quotient Hom(P⁻,U⁰) first by maps lifting through u and then
by maps factoring through d. This gives the cokernel of Hom(d,M_u).

## The theorem

Define the uniform discrepancy

    Δ(d) = sup_{Z≠0} (c_d(Z)−H_{g_d}(Z))/(s_d |Z|).

The same formula results from using b_d and B. Then

    e(d)/(2D s_d²) ≤ Δ(d) ≤ 4D² √e(d)/s_d.                      (1)

In particular the following are equivalent along any net of d.

1. e(d)/s_d² tends to zero.
2. For every fixed finite Z the discrepancy in the supremum tends
   to zero.
3. Δ(d) tends to zero.
4. Over an algebraic closure there are maps on the same terms
   differing from d by ordinary rank o(s_d) and presilting.

The implication from 2 to 3 is uniform over the entire set of
presentations. For every ε>0 finitely many tests and a common
positive tolerance on them force Δ(d)<ε, independently of the
terms and their sizes. In particular the class of sequences in
the theorem can be recognized without computing a Hom space
between any two moving objects.

## The two inequalities

For every integral g choose a presilting complex R_g of class g.
This is possible by E-finiteness and the integral basis property
of silting cones. Take R_g minimal. Its terms have disjoint support,
since otherwise an identity block would survive in the degree-one
Hom quotient. So s_{R_g}=‖g‖₁. Write M_g,N_g for its two modules,
both of dimension at most D‖g‖₁. We have

    c_{R_g}=H_g,       b_{R_g}=B_g.

Indeed use the trace L of M_g in the test Z. All maps from M_g
factor through L, and Hom(L,N_g)=0 since e(R_g)=0. This is the
[ordinary support formula](2026-11-27-031433-rigid-modules-in-shrinking-torsion-intervals-over-every-field.md).
In particular H_g(N_g)=0.

Let g=g_d. Then

    e(d) = b_d(M_d) ≤ B_g(M_d) + s_d Δ(d)|M_d|,
    B_g(M_d) = c_d(N_g) ≤ s_d Δ(d)|N_g|.

This proves the left inequality of (1). For the right inequality,
add contractible summands to R_g to give it exactly the terms
of d. Its base change has an open orbit in the space of maps,
by tangent surjectivity. The tangent codimension of d is e(d).
The [low-rank complement lemma](2026-11-27-050519-quadratic-translate-hom-and-rank-loss-of-projective-presentations.md)
gives a perturbation over an algebraic closure of rank at most
4D²√e(d) meeting that orbit. The bound uses at most D coefficient
blocks also for a nonbasic algebra, since the direct sum of one
projective of each type is a summand of the regular module.
For a perturbation of rank q the change of each kernel dimension
for Hom(d,Z) is at most q|Z| by restriction to its image.
Dimensions of the original Hom tests are unchanged under scalar
extension. This proves the upper bound and 1⇒4. For 4⇒3 the
same argument applies since any presilting map on the given
terms after extension has the unique open orbit there, detected
already by the base change of the map just constructed. No
low-rank perturbation over a finite ground field is asserted.

## From separate tests to moving tests

Suppose 2 holds. Pass to any subnet on which g_d/s_d tends to θ,
using compactness of the closed unit ball. Each fixed test has

    c_d(Z)/s_d → H_θ(Z),        b_d(Z)/s_d → B_θ(Z).             (2)

Use T,T⁺,F,F⁺ for the strict and weak numerical classes at θ as
in the [weak estimate](2026-12-21-233452-hom-at-a-weakly-separated-torsion-pair.md).
Then c_d(Z)/s_d tends to zero on F⁺ and b_d(Z)/s_d on T⁺.
Use (1) of that estimate on X=M_d and Y=N_d. After multiplication
by |X||Y|/s_d² all test errors vanish, since both dimensions are
at most Ds_d. The conclusion is valid also for a zero module,
without any divisions by zero. We get

    limsup e(d)/s_d² ≤ D² ε

for every ε>0. Compactness gives the conclusion on the original
net. This proves 2⇒1. The other implications follow from (1)
and the definition. The finite-test version follows by directing
a hypothetical set of counterexamples by growing finite test
sets and decreasing tolerances. It also follows by covering the
compact ball of θ by the neighborhoods on which the finitely
many errors in the weak estimate stay small.

## The canonical part of the profile space

Take the pointwise closure of the pairs of functions (c_d,b_d)/s_d
for d minimal and nonzero. This is compact by the uniform bounds.
On an ordinary simple S_i the two values before normalization are
the multiplicities in degrees 0 and −1 times dim End(S_i), since
a minimal map is radical. Thus the sum of the normalized values
over all simples, after dividing by those division dimensions,
is one. Their differences recover the normalized weight.

Call (H_θ,B_θ) the canonical profile at θ. Exactly the weights with
‖θ‖₁=1 give canonical points of this normalized space. Necessity
follows from the simple tests, sufficiency by rational approximation
using R_g. The canonical points are precisely the closure of profiles
of presilting complexes. **Every** net approaching one of these points
has vanishing normalized e and converges uniformly on all modules
after dividing each test by its own dimension. Indeed (2) implies
condition 2 by continuity in the weight. Uniform convergence uses
(1) and the inequalities

    |H_x(Z)−H_y(Z)|, |B_x(Z)−B_y(Z)| ≤ D ‖x−y‖₁ |Z|.

These last assertions distinguish the limits of arbitrary presentations
from the mere existence of a good approximating sequence.
