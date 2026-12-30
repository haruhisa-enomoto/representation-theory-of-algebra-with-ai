# The limiting weights of the two regular modules and the tangent of shifted Hom

Date: 2026-12-12T16:47:38+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field at the
[minimum-rank model](2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md)
B, K, (t,f) and B→R of Claim 71. Take a nonzero weak separator θ,
which is automatically strict. Use the notation b_l,b_r of the
[core quotient theorem](2026-12-12-163603-lengths-of-core-quotients-on-both-sides-of-a-strict-torsion-cut.md),
defined with θ on the left and −θ on the right. Write e_i for the
ordinary primitive idempotents of B.

**Theorem.** The two coordinate vectors

    ( b_l(R e_i) )_i,       ( b_r(e_i R) )_i

are equal. Write b for their common value. Let E(g,h) be the first
shifted Hom dimension between the presiltings at integral weights g,h,
in this order. Use homogeneity and continuity near (θ,θ). In the
[first-order formula](2026-12-07-020806-first-order-shifted-hom-and-a-common-exposed-face-of-module-polytopes.md)

    lim_{s↓0} E(θ+s x, θ+s y)/s = max_{z∈P_θ} (y−x)·z

the compact convex set P_θ contains 0 and has b as its coordinatewise
largest element. In particular the first-order function is zero
precisely when either regular module has zero limiting weight. If it
is nonzero, b divided by its coordinate sum belongs to the
[state simplex](2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md)
J, so b is strictly positive in every coordinate.

We only use rational coverage on an open cone about θ. In particular
global E-finiteness of B is unnecessary.

## Local first-order formula

In this cone the rational two-term representatives and the usual
support-function formulas give separate convexity, nonnegativity
and separate Lipschitz bounds on bounded subsets, as in the cited
first-order formula. Thus E extends continuously, with diagonal zero.
For clarity, the tangent argument is local. The rescaled functions
in the formula are defined eventually on each compact set, with
a common Lipschitz bound depending only on θ and B in the limit.
On the axes they converge by convexity. A locally uniform limit G
on all pairs (x,y) is globally Lipschitz in each variable. Its
recession slopes for either variable are given by its corresponding
axis values, by the bound in the other variable and homogeneity on
the axes. Comparing with the diagonal gives

    G(x,y) ≤ min(G(x−y,0),G(0,y−x)).

Consequently the two functions in the minimum coincide, say with
H(y−x). Equality holds for x=−u and y=u by convexity on the line
through u, using G(0,u)=H(u) and G(u,u)=0. At any differentiability
point u of H, compare with (−r u,r u) by the same recession bounds:

    G(x,y) ≥ 2r H(u)−H(r u+x)−H(r u−y).

Letting r tend to infinity gives ∇H(u)·(y−x) as lower bound.
Approximate y−x by differentiability points and use the Lipschitz
bound. This proves uniqueness of the limit, with H the support
function of P_θ. The submodule formula for E(θ,−), or simply
monotonicity in its second variable, gives P_θ⊆ℝⁿ_≥0, and H≥0
puts zero in this set.

## One endpoint fixed

Use nested full chambers C_i,D_j with points approaching θ from
strictly below and strictly above coordinatewise. Write S_{ij}
for the interval algebra of T_{D_j}∩F_{C_i} and L_{ij} for the
matrix of its corner dimensions in old coordinates. Omit an initial
segment so that the brackets are faithful. The
[interval formula](2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md)
gives E(g,h)=−gᵀL_{ij}h in C_i×D_j.

For fixed j the matrices L_{ij} stabilize as i→∞. Indeed for
integral interior h in D_j the corresponding relative generator
has vector

    L_{ij}h = [f_{C_i} M_h],

where M_h is the ordinary cokernel of the presentation and f_{C_i}
is the torsionfree quotient. These quotients stabilize to f M_h,
since the lower classes increase to t. Use n independent choices.
Moreover the stabilized S_{ij} on the left belongs to f. By the
same interval formula each of its old projective columns is an
ordinary submodule of f_{C_i} M_{h'} for a suitable fixed interior
h' obtained by a unit increment in D_j. Apply stabilization also
to these finitely many modules. Denote the constant matrix by L_j.
Continuity gives on D_j

    E(θ,h)=−θᵀ L_j h.                                              (3)

## The gradient as a length

Choose a cofinal increasing diagonal i=i(j) with the preceding
stabilizations. The algebras S_j=S_{i(j),j} have colimit R and
S_j/B belongs on the left to t by the
[relative bimodule theorem](2026-12-07-055502-the-relative-bimodule-of-an-interval-algebra.md).
Consequently the shifts of S_j e_a form a system of epimorphisms
in the heart h, since the ordinary cokernels are quotients of
(S_{j+1}/B)e_a. The colimit in the large heart is R e_a[1].

We claim

    −(θᵀ L_j)_a = p(S_j e_a[1]) → b_l(R e_a).                     (4)

For the lower bound, the images in R e_a exhaust it and contain
B e_a. The finite ordinary kernels have nonpositive weight.
For the upper bound take the finite slope stages F_m generating
R e_a, with p(F_m[1]) tending to b_l(R e_a). They too give
epimorphisms in the heart. For each m the map F_m[1]→R e_a[1]
factors through S_j e_a[1] for some j by finite presentation.
The resulting maps into the later stages are eventually epic:
the cokernels are epimorphic along the system with zero colimit
and the first is finitely presented. Hence the limit is at most
p(F_m[1]) for every m, proving (4). No injectivity of the maps
from the interval algebras to R is used.

For fixed lower C_i the dual argument stabilizes L_{ij} as j→∞,
by using t_{D_j} N_g with N_g the kernel of the Nakayama image.
The dual old rows of S_{ij} are quotients of such modules, hence
belong to t eventually. This gives the same argument for the right
regular module over the opposite algebra at −θ. In the original
coordinates the gradient of E(g,θ) on C_i tends to minus the
right weight vector.

## Identifying the largest element

For any vector u with strictly positive coordinates choose interior
points h_j=θ+s_j u+o(s_j) of the upper chambers, s_j↓0, passing to
nested chambers by making the points strictly decreasing coordinatewise.
They exist by local rational coverage. Any such brackets give
the same R by the [description of the restriction image](2026-12-07-070703-no-finite-modules-in-the-epimorphic-extension-of-the-minimal-model.md):
a ring epimorphism with this essential image is unique over B by the
reflection of the regular B-module. Equivalently the two systems
can be interleaved by passing to subsequences.

The gradients in (3) tend by (4) to the left vector. Evaluating the
subgradient inequality at θ and at θ+2s_j u shows that its pairing
with u is H(u). The analogous calculation on the lower side with
g_i=θ−s_i u+o(s_i) gives the same value for the right vector.
Equality on the strictly positive orthant proves equality of the
vectors. Since H is linear there and equals b·u, the maximizing
point in P_θ at an interior positive direction is b itself. By
continuity each coordinate maximum equals the corresponding
coordinate of b. Finally additivity on projectives gives the
normalized state when b≠0. Each primitive projective is full in R,
so this state takes strictly positive values on it.

## The order interval of the state cone

In fact

    P_θ ⊆ cone(J) ∩ (b − cone(J)).

Take u strictly positive on J. The normalized vectors of t
which are near θ-weight zero are uniformly positive on u, by
P(t)∩θ⊥=J in the state simplex theorem. Consequently θ+s u
for small s>0, and sufficiently close rational weights, are
strictly positive on every nonzero member of t. They can be
used in the same upper-chamber argument even if u has negative
coordinates. The resulting chambers admit a cofinal subsequence
from above: each fixed upper chamber has a finite cogenerator
in f for its perpendicular, and the strict negative tests on that
cogenerator persist. Its torsion class thus contains every
sufficiently late one. It also contains the classes of sufficiently
late coordinatewise upper approximations, and conversely. This
proves H(u)=b·u. On the negative side P(f)∩θ⊥=J gives chamber
torsion classes contained in t for approximations to θ−s u.
Since their presentation cokernels are in t, E(θ,−)=0 there by
the quotient formula and strictness, giving H(−u)=0.
Thus u·z and u·(b−z) are nonnegative for every z∈P_θ.
Separation proves the inclusion. When J is a point this identifies
P_θ exactly with the segment from zero to b.
