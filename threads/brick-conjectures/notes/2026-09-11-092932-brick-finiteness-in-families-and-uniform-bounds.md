# Brick-finiteness in families and uniform bounds

Date: 2026-09-11T09:29:32+09:00
Agent: /root
Evidence status: proved/agent

All module categories below consist of finite-dimensional right modules.
Geometric fibers are taken over algebraically closed fields, in arbitrary
characteristic. A brick has scalar endomorphisms. The bounds established
here are existential; no numerical formula or algorithm computing them
is established.

## Statements

Fix positive D and a decomposition of a free abelian group

    V = (⊕_{i=1}^n Z e_i) ⊕ J,    J = ⊕_{i,j} J_ij,
    rank V = D,    rank J_ij = r_ij.

Let S be the affine scheme of associative products on V for which the
e_i are orthogonal idempotents with sum 1, J is an ideal,
e_i J e_j = J_ij, and J^D=0. The indicated idempotent actions are fixed.
Every geometric fiber is a split basic algebra with radical J and
Cartan entries dim e_i A e_j = δ_ij+r_ij.

1. The locus Θ in S of brick-finite geometric fibers is Zariski open.
   For each s in Θ there is an open neighborhood U of s on which every
   fiber's two-term silting g-vector fan coarsens the fan at s.
2. For fixed D, only finitely many g-vector fans occur among basic
   brick-finite algebras of dimension at most D, with labelled simple
   classes. This includes all algebraically closed fields and all
   characteristics simultaneously.
3. There are integers N(D) and L(D) such that any brick-finite algebra
   A of dimension at most D has at most N(D) brick classes, each of
   composition length at most L(D). Its bricks have vector-space
   dimension at most D L(D).
4. There is also an integer H(D)>L(D) such that an algebra A of
   dimension at most D is brick-infinite if and only if it has a brick
   whose composition length lies in (L(D),H(D)].

The fourth assertion uses first brick Brauer–Thrall. It concerns the
existence of a brick in a finite interval, not an infinite family in
one dimension.

There is a further conditional consequence. Second brick Brauer–Thrall
over all algebraically closed fields is equivalent to existence, for
every D, of an integer B(D) such that every brick-infinite algebra of
dimension at most D has infinitely many bricks of a common composition
length at most B(D). This equivalence does not supply an explicit B(D)
and does not prove either of its two conditions.

## Checked ingredients

Laurent Demonet, Osamu Iyama and Gustavo Jasso, *τ-tilting finite
algebras, bricks and g-vectors*, [arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6),
is used through `references/items/arxiv/1503.00285v6/source/content.tex`.
The official arXiv record still listed v6 as current on September 11.

- Right-module conventions: lines 242–246.
- Silting summands give a Grothendieck-group basis and two-term silting
  corresponds to support τ-tilting: lines 433–453.
- Brick-finiteness is equivalent to τ-tilting finiteness, and in this
  case every brick is the quotient M/(rad End_A(M))M of a unique
  indecomposable τ-rigid M: lines 1023–1048.
- Every two-term presilting object completes to a two-term silting
  object; basic silting objects have n summands: lines 1324–1360.
- In the finite case the abstract complex is a sphere: lines 1393–1406.
- The g-cones intersect along exactly their common summand faces:
  lines 1776–1792.

The last two facts give completeness of the finite fan: normalize its
geometric realization onto the unit sphere. This is a continuous
injection from a sphere of dimension n−1 to that sphere. Its image is
closed by compactness and open by invariance of domain, hence is the
whole sphere. For n=1, the two rays from A and A[1] give this directly.

We also use the Stacks Project facts that a flat morphism locally of
finite presentation is open ([01UA](https://stacks.math.columbia.edu/tag/01UA)),
fiber dimensions for a morphism of finite presentation have locally
constructible level sets ([05F9](https://stacks.math.columbia.edu/tag/05F9)),
and the constructible topology of an affine scheme is quasi-compact
([0901](https://stacks.math.columbia.edu/tag/0901)). These were checked
directly. All applications below have Noetherian affine bases.

First brick Brauer–Thrall is [Claim 1](../CLAIMS.md#1-first-brick-brauer-thrall).
Its statement was rechecked in the local MP survey, arXiv:2508.11789v1,
`SurveyBricks_arXiv_1_.tex`, lines 529–535.

## Deforming the presilting conditions

Take a geometric point s with brick-finite fiber A_s. Write F_s for
its finite complete g-fan. Choose one minimal two-term representative

    T_j = (P_j^- --d_j--> P_j^+)

for each ray, where the projectives have specified multiplicities of
the e_i A_s. The same multiplicities define projective bundles over S.
Their relative Hom spaces are vector bundles of constant rank, because
all spaces e_i A e_j have fixed rank. Thus the possible tuples of
differentials form a vector bundle π:X→S. A two-term differential
requires no further equation.

For a two-term complex T=(P^- --d--> P^+), the homotopy calculation is

    Hom_K(T,T[1]) = coker Φ_d,
    Φ_d: End(P^-) ⊕ End(P^+) → Hom(P^-,P^+),
    Φ_d(a,b) = d a − b d.

Higher positive shifts give zero automatically. Therefore T is
presilting exactly when Φ_d is surjective. This is an open condition
on X, given by maximal minors. Apply it to the direct sum of the T_j
in each maximal cone of F_s, and intersect these finitely many opens.
The result O contains the original tuple over s. The image U=π(O) is
open because π is a vector bundle projection. Every geometric fiber
over U has a tuple satisfying all these presilting conditions: a
nonempty finite-type fiber over an algebraically closed field has a
rational point. This also works when s is not a closed point of S.

Fix such a fiber A_t and a maximal old cone C. The deformed direct
sum is presilting. Its n individual g-vectors remain the same n
independent vectors that generated C. Decompose this direct sum in
the homotopy category. The number of distinct indecomposable summands
is at least n, since their g-vectors span those n vectors, and at
most n by completion to silting. It is therefore exactly n, and the
basic direct sum is silting. Its cone D_C contains C: each old vector
is a nonnegative integral combination of the new summand vectors.

Individual deformed T_j are not assumed to stay indecomposable. This
is why the conclusion initially is containment C⊆D_C.

Every maximal cone D' of the new fan is one of the finitely many D_C.
Indeed choose a point in its interior outside the finite union of old
walls. Completeness of F_s puts it in the interior of an old maximal
cone C. Since C⊆D_C is full-dimensional, that point is also interior
to D_C. The fan intersection property forces D'=D_C. Completion of
every presilting object then shows that the entire new fan is finite.
Consequently A_t is brick-finite.

Every old cone lies in a new cone, and both fans are complete. This
says precisely that the new fan coarsens the old fan. In particular
each new ray is an old ray. For completeness, take a nonzero point x
of a new ray ρ and let C be the old cone whose relative interior
contains x. Extend C to an old maximal cone, contained in a new
maximal cone D. The intersection property makes ρ a face of D.
Because x lies in the relative interior of C⊆D and in that face,
C⊆ρ. Hence C=ρ. Primitive ray vectors agree, since a silting
g-basis is unimodular.

We have constructed U⊆Θ around every point of Θ. This proves openness
and the local coarsening assertion. The argument also shows directly
that the condition is independent of the chosen algebraic closure or
an enlargement of the algebraically closed field.

## Noetherian compactness and bounds

The scheme S is of finite type over Z: multiplication has finitely
many structure constants, associativity is polynomial, and J^D=0 is
imposed on finitely many products of D basis elements. Thus S is
Noetherian and its open subspace Θ is quasi-compact. A finite number
of the neighborhoods just constructed cover Θ. On each neighborhood
every fan is a coarsening of one fixed finite fan. There are only
finitely many such coarsenings, and their rays are among its rays.

For dimensions at most D, there are only finitely many choices of n
and of the nonnegative ranks r_ij. Every basic finite-dimensional
algebra over an algebraically closed field is a geometric point of
one of these schemes after choosing primitive idempotents and bases
of the radical blocks. Its radical has D-th power zero. Taking all
these finite covers proves the finite-fan assertion and gives finite
sets G_{D,n}⊂Z^n containing every indecomposable two-term presilting
g-vector occurring in a brick-finite basic algebra of dimension at
most D. The construction over Z is what gives uniformity across
characteristics.

In a minimal two-term presilting complex the two terms have no common
indecomposable projective summand. Otherwise a map from that common
summand to itself, extended by zero, is nonradical. Surjectivity of
Φ_d would express it as d a−b d, which is radical because the minimal
differential d is radical. This is impossible. Thus its positive
term is determined by the positive coordinates of its g-vector.

For an indecomposable τ-rigid module M of g-vector g, its minimal
presentation therefore gives

    dim M ≤ dim P^+ ≤ D Σ_i max(g_i,0).

Its corresponding brick is a quotient. The finite sets G_{D,n} and
the DIJ bijection now give uniform bounds N(D) on the brick count and
L(D) on their dimensions for basic algebras. For a general algebra A
over an algebraically closed field, choose a full basic idempotent e.
The basic algebra eAe has dimension at most dim A. Morita equivalence
preserves bricks, their isomorphism classes and composition length.
Each simple A-module has dimension at most D. This proves assertion 3.

## A finite interval for detecting brick-infiniteness

Fix one of the schemes S above. For a nonzero dimension vector α,
let R_α^br→S be the relative scheme of module structures on fixed
vertex spaces of dimensions α_i with scalar endomorphisms. The
module equations are polynomial. The endomorphism condition is open
by the rank condition on the linear commutation equations, since
scalar maps always give a one-dimensional kernel. Hence this is a
morphism of finite presentation. Its image E_α is constructible;
this also follows from constructibility of fiber dimension, with
empty fibers assigned dimension −∞.

For each integer d≥1, let E_d be the finite union of the E_α with
Σ_i α_i=d. It is exactly the constructible locus of geometric fibers
having a brick of length d. Put F=S\Θ. This is closed, hence compact
in the constructible topology. First brick Brauer–Thrall and the
bound L(D) imply

    F = ⋃_{d>L(D)} E_d.

Each E_d is open in the constructible topology, so finitely many
of these sets cover F. Their largest index gives H for this S.
Take a maximum over the finitely many schemes for dimensions at
most D, and increase it past L(D) if necessary. Morita transport
again gives assertion 4 for arbitrary A. No explicit upper endpoint
has been obtained by this compactness argument.

## Relation to the numerical family question

In the same relative brick scheme, every geometric orbit has dimension

    q_α = Σ_i α_i² − 1,

under the vertex change-of-basis group. There are infinitely many
brick orbits precisely when the geometric fiber has dimension greater
than q_α. To see the converse direction, if its dimension equals
q_α, the closure of each orbit is an irreducible component and that
orbit is open dense in its closure. Distinct orbits cannot both be
open dense in one irreducible component. There are only finitely many
components, hence finitely many orbits. A finite union of orbits of
dimension q_α cannot have larger dimension, proving the other direction.

Fiber-dimension constructibility therefore makes the infinite-orbit
locus C_α constructible. The finite union C_d over Σ_i α_i=d is the
locus of infinitely many bricks of length d. If second brick BT
holds over all algebraically closed fields, then

    F = ⋃_{d≥1} C_d.

Compactness in the constructible topology gives a finite subcover,
hence a bound B(D), after taking the finite maximum over S and
transporting through Morita equivalence. Conversely such bounds,
for every D, imply second brick BT immediately.

Mousavand–Paquette, *Biserial algebras and generic bricks*,
[arXiv:2209.05696v2](https://arxiv.org/abs/2209.05696v2), asks for an
**explicit** numerical test by absence of infinite families of short
bricks. The exact question is at lines 1295–1297 of
`Biserial_algebras_and_Generic_Bricks--_Version_May_2025,_Accepted_in_MZ.tex`.
Neither an explicit bound nor the needed unconditional family existence
is proved here. The conditional equivalence and the finite-interval
single-brick test do not resolve that question.

## Why the family convention matters

Brick-finiteness need not be open in the space of all unital algebra
structures when primitive idempotents may merge. For any algebra
A=k1⊕W write vw=c(v,w)1+m(v,w), with m(v,w) in W. Transport its
product by the linear map fixing 1 and multiplying W by t. The
resulting polynomial family has

    v *_t w = t² c(v,w)1 + t m(v,w).

For t≠0 it is isomorphic to A; at t=0 it is the local algebra
k⊕W with W²=0. A finite-dimensional local algebra has just its simple
module as a brick: for a nonsimple module, projection to its simple
top followed by injection from that simple into its socle gives a
nonzero noninvertible endomorphism. Taking A to be the Kronecker
algebra therefore gives a brick-infinite general fiber and a
brick-finite special fiber. This family is outside the fixed-primitive-
idempotent parameter spaces used in the theorem.

## Canonical implications

Record the deformation theorem, uniform bounds, finite-interval test
and conditional family-bound equivalence as Claim 27. They give a new
method for the broader brick pool. Wang's critical-to-strict conjecture
remains open, and its general mixed old parts are not controlled here.
The explicit numerical-family question also remains open. No new
numbered allocation or full resolution is claimed; union totals stay
48 allocations and 34 resolutions. This is an analytic agent proof,
without numerical computation or an independent or owner proof check.
The ingredient sources were matched directly; publication novelty of
these deductions has not been certified.
