# Ranks on the simple target and limits along negative labels

Date: 2026-12-13T00:24:35+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [minimum model and simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊆F over an algebraically closed field, at a strictly separated
cut (t,f) with separator θ. We make no escape assumption on
the original interval algebras. Use |W| for vector space dimension
and [W] for the B-composition vector. The state simplex J is
normalized by the sum of the coordinates. We call t-relative
simples positive labels and f-relative simples negative labels.
The opposite statements use −θ and D f,D t.

## Minimal matrix ranks

For every μ∈J there is a least normalized Sylvester matrix rank
ρ_μ on F inducing μ on projectives. It is affine in μ on each
matrix. Use an exhaustion by stages A_j of F as in Claim 95,
and write S for simples of the current stage. Put μ_j(S) equal
to the value of the state on the class over F of the projective
cover at S, so

    Σ_S μ_j(S) [S] = μ,           Σ_S μ_j(S) |S| = 1.

For a fixed rectangular matrix x over F use the left action on
columns and write rk_W(x) for the k-rank on a module W admitting
the coefficients. Then

    ρ_μ(x) = lim_j Σ_S μ_j(S) rk_S(x).                           (1)

Indeed the sums are increasing once the entries occur in A_j,
by additivity of the multiplicity coordinates under restriction
and superadditivity of rank on short exact sequences. Each sum is
a matrix rank on its stage, satisfying the Sylvester axioms by
ordinary matrix rank. This proves existence and affinity. To see
minimality, view x as a map of finite free right modules and
reduce it modulo the radical of A_j. The isomorphism part there
lifts to an invertible block between projective summands, by
lifting decompositions and using nilpotence. Explicitly one can
change bases on the free modules modulo the radical to put all
the simple blocks in ordinary rank form, lift the invertible
basis changes and compress to the selected primitive summands.
The map there is invertible since it is so modulo the radical.
Each isotype S contributes rk_S(x) copies of the corresponding
primitive summand. Any rank giving the prescribed state therefore
bounds this sum from above, by the rank inequality for products.
This proves (1) independently of the exhaustion.

In particular for any sequence of growing labels W with
[W]/|W|→μ one has

    liminf rk_W(x)/|W| ≥ ρ_μ(x).

Use the lifts to a fixed A_j and their composition vectors there,
obtained by inverting its simple basis, then let j grow. The same
argument works for a finite sum of such normalized evaluations
with varying weights and common lower length tending to infinity,
provided their mean normalized vector tends to μ.

Write hom for dimension of Hom over B, and put

    a_μ(L) = lim_j Σ_S μ_j(S) hom(L,S)

for any finite L. It exists, is affine in μ and bounds from above
the limsup of hom(L,W)/|W| under the same hypotheses. In fact
Hom out of a finite presentation is a kernel on the target.
For nonzero L∈f this number is strictly positive by Claim 96.
The analogous limit and upper bound hold for

    hom_h(X,W[1]) := dim Hom_{D(B)}(X,W[1]),

with X in the finite tilted heart h at (t,f), using three terms
of a resolution. Here we use the formula also for positive W,
in which case the notation denotes a derived Hom.

Over ℂ the rank in (1) occurs as the support rank in a tracial
representation of the [balanced operators](2026-12-12-231144-norms-on-the-simple-target-and-a-derivation-into-a-hilbert-bimodule.md).
Take the balanced metrics on all stage simples, at their respective
mean-adjusted parameters, and take the trace weighted by μ_j(S)
on the matrix blocks, with unnormalized trace within each block.
In the norm product quotient by vanishing sequences these give
a tracial state by any free ultralimit, and F acts by the bounded
operator construction. The trace of the support of x*x in the
tracial von Neumann algebra, using the sum of diagonal traces
on matrices, is at most the limit in (1). Indeed approximate the
indicator of the positive half-line from below by continuous
functions vanishing at zero. On the other hand the support ranks
give a Sylvester rank. The product bound follows from polar
decomposition and range inclusion, additivity from direct sums
and the triangular inequality from projecting the range to one
of its diagonal images and counting the other image in the kernel.
They induce μ by the traces of the old vertex projections.
Thus equality holds. In particular the limiting trace acquires
no additional mass at zero for any of these matrices.

## Epimorphisms onto long labels

For every fixed X∈h, every nonzero map X→U[1] to a sufficiently
long negative label shifted into h is epic. If U is simple over
some stage of F, linearly independent maps give a joint
epimorphism X→U[1]^m. One can take all distinct negative simples
of the same stage above the threshold simultaneously, with
independent lists for each isotype.

Indeed use the [reflection and factorization](2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.md#wall-estimates).
Choose an epimorphism X→V₀[1] through which its unit to V(X)[1]
factors, with V₀⊆V(X) a finite generating B-submodule in f.
Every map to U[1] as above factors through this epimorphism once
|U| is large. The ultraproduct argument there only needs the
actions on the tail of each fixed stage, available on all long
labels. A nonzero ordinary map V₀→U has torsion cokernel by
relative simplicity, hence gives an epimorphism after shift.
For a list of stage simples the ordinary cokernel of the map to
the direct sum has no nonzero quotient in f. Such a quotient
would be a stage quotient by Claim 95 and give a nonzero simple
projection relation among the maps. This proves the joint assertion.
In particular for such a U and Z∈f composition is injective on

    Hom_h(X,U[1]) ⊗ₖ Hom_B(U,Z) → Hom_h(X,Z[1]).

## Two types of sequences

Consider either a sequence of lower wall labels as in the
[free path theorem](2026-12-12-170058-maps-across-lower-walls-free-paths-and-approximation-by-earlier-bricks.md)
or a sequence of negative simples U_i of strictly increasing stages,
one per chosen stage. Suppose d_i=|U_i| strictly increases. Set

    h_ij=hom(U_i,U_j),    β_i=−θ[U_i].

For both types of sequences the path and trace assertions of the
cited proof apply with target a later U_j. They also apply with
target **any sufficiently long label W of either sign**, the
threshold allowed to depend on the finite list. More precisely
for an ordered finite sublist I let

    m_i = d_i − Σ_{j<i} m_j h_ji,                                 (2)

using only indices in the sublist. The ordinary trace in W, the
sum of the images from all listed labels, is a direct sum of
copies of these labels. Its dimension is

    Σ_i m_i hom(U_i,W),             m_i ≥ 0.                       (3)

For wall labels, the proof of injective evaluation works verbatim
when W belongs to all the indicated finite torsion-free classes,
as holds by testing the finite lower generators against long labels.
For stage simples, work down the list, supposing that the sum of the
later chosen copies is already embedded. All those copies and W
are modules over the current stage, and their evaluation maps are
linear over that stage. This holds by the target in f, or by its
sufficient length in the positive case. In the ordinary quotient
by those copies, choose as further maps a basis for the image of
the Hom from U_i. Their evaluation into the quotient is injective
by simplicity over the current stage. The maps killed in this
quotient are precisely those factoring through the later copies,
as B-maps. This gives the induction. Applied inside each listed
label, it also proves m_i≥0 by the path decomposition in the
cited proof. Alternatively take c_j the multiplicity of U_j in
the trace decomposition just obtained. Then

    hom(U_i,W) = Σ_{j≥i} h_ij c_j.

Indeed every map lands in the trace, backward maps are zero
by relative simplicity and dimensions, and h_ii=1. Formula (2)
gives (3). Taking W=U_i and using its predecessors gives m_i as
the codimension of their trace.

There is a corresponding joint quotient estimate for any fixed
X∈h and arbitrarily long finite lists, taken sufficiently sparsely.
The next index may need to be large depending on all previous
choices. Replace d_i by hom_h(X,U_i[1]) in (2) and write m_i(X)
for the resulting numbers. Then

    m_i(X) ≥ 0,       Σ_i m_i(X) β_i ≤ p(X),

where p(X)=θ[H⁰X]−θ[H⁻¹X]. Moreover given δ>0 one may use
q(X)+δ in place of p(X), with q(X)=b_l(V(X)), by starting late
enough. For stage simples form a joint epimorphism inductively.
The kernel at the preceding step is fixed when choosing the next
index. Maps to the new shift that are independent modulo those
factoring through the old target restrict to independent maps on
the kernel. They give a joint epimorphism there by the preceding
section. This proves the recursion and the estimate, using also
factorization through a fixed V₀[1] with p-value at most q(X)+δ.
For wall labels the cited proof already gives this for all finite
lists in the tail.

## Positive proportions and extreme states

Pass to a subsequence on which

    [U_i]/d_i → λ,      d_i β_i → L,
    d_i h_ij/d_j → r                 uniformly for j>i→∞.

One always exists by the single quotient bound at B[1], (3) for
one source, compactness and infinite Ramsey on successively finer
finite partitions of [0,1], as in the free path proof. Here λ∈J,
L≥0 and r∈[0,1].

**Theorem.** If r=0 then d_i a_μ(U_i)→0 for every μ∈J. If
r>0 then λ is a vertex of J. Writing t_λ(μ) for its barycentric
coordinate, one has

    d_i a_μ(U_i) → r t_λ(μ),                                      (4)
    rk_{U_i}(x)/d_i → ρ_λ(x)                                     (5)

for every fixed matrix x over F. For every ε>0, finitely many
earlier U_i chosen arbitrarily far out suffice to embed direct
sums of their copies into each sufficiently late U_j leaving
codimension at most ε d_j.

In both cases L≤r b_l(F). If L>0, then

    q(X) ≥ (L/r) limsup_j hom_h(X,U_j[1])/d_j,
    q(U_i[1])/β_i → 1.

For the last assertions use the geometric list argument of the
free path proof. The recursion in (2), divided by d_i, has limit
1,1−r,…,(1−r)^{m−1} on lists of fixed length m going out the
tail. The lists may be taken as sparse as needed, including inside
any subsequence realizing a limsup. Thus the joint quotient bounds
give exactly the stated inequalities and convergence.

For the theorem, (3) and the definition of a_μ give

    Σ_i m_i a_μ(U_i) ≤ 1                                         (6)

on each finite list. Take a subsequence realizing the limsup of
d_i a_μ(U_i), bounded by one. By (2) its limsup times each partial
geometric sum is at most one, hence the limsup is at most r. This
proves the case r=0. For r>0, taking later U_j as witnesses for
each fixed i gives

    d_i a_λ(U_i) ≥ limsup_{j→∞} d_i h_ij/d_j.

Thus d_i a_λ(U_i)→r. On lists of fixed length m sufficiently far out
the left hand side of (6) for λ approaches 1−(1−r)^m. The same
holds uniformly for the fraction of U_j filled by the trace, j
after the list, by (3). This proves the approximation assertion.

For any decomposition of λ as a positive convex combination of
vertices, (6) must therefore approach one at each of these vertices
when one first chooses m large and then takes the list sufficiently
late. But the normalized composition vector of each nonzero trace
is in the convex hull of the listed normalized vectors. Applying
this to the weighted stage simples for that vertex and letting
the error go to zero shows that the vertex equals λ. Indeed the
remaining vectors are nonnegative and have total coordinate sum
the unfilled fraction. Thus λ is a vertex.

If another vertex ν had limsup d_i a_ν(U_i)>0, use just one label
U_i at a time in (3). The normalized trace contribution in the
limit for ν is d_i a_ν(U_i) times [U_i]/d_i. The quotient vectors
belong to the closed cone of t. For fixed i, every sufficiently
long negative target admits a nonzero map from U_i by Claim 95,
so its trace quotient is in t, and the same holds automatically
for positive targets. Letting i grow along the chosen subsequence
gives ν−cλ in that cone for some 0<c≤1. It has weight zero, hence
belongs to the cone on J. To see this last assertion, filter
modules in t by positive labels. In a sequence of normalized
combinations with θ tending to zero the mass at bounded label
length goes to zero by strictness and finitely many composition
vectors there. All limits on growing labels lie in J. Thus
extremality forces ν=λ, a contradiction. Affinity now proves (4).

Finally take any subsequence and pass further so that h_ij/d_j
tends to a limit a_i for each fixed original i as j grows along
it. These numbers are bounded above by a_λ(U_i). In fact

    a_i = a_λ(U_i)                 for every i.

Begin a list at i and append a sufficiently long list of later
terms filling a fraction at least 1−ε in every still later U_j.
The enlarged trace also fills this fraction. Subtract (3) in the
subsequential limit from (6). All terms in the difference are
nonnegative, so d_i(a_λ(U_i)−a_i)≤ε, as claimed.

For a fixed matrix x take a finite stage containing its entries
and start the lists late enough that all copies and target actions
lift to it, and all the embeddings are linear there. This uses
the fixed-stage map tests on long labels, also for the wall
sequences. For each list the normalized copy multiplicities in
(3) are given by the triangular system following that formula.
Their subsequential limits in U_j therefore agree with the limits
for the weighted simples defining (1) at λ. The rank on the trace
is a sum with these multiplicities. It differs from the rank on
the whole target by at most the codimension times the number of
columns of x. Using lists filling a fraction at least 1−ε in
both limits proves (5), since the initial subsequence was arbitrary.

As one consequence, take two growing sequences U_i and P_i of
opposite signs, one as here and the other of the dual type, with
hom(U_i,P_i)=0. If both have the same limiting vector λ, their
two pair limits r,s satisfy r+s≤1. Indeed the trace of U_i is
killed by all maps to P_i. In each sufficiently late stage simple
we have injective evaluation on copies of U_i and surjective
coevaluation onto copies of P_i by (3) and its dual. Hence

    d_i a_λ(U_i) + |P_i| a_λ^op(D P_i) ≤ 1.

Here the state on the opposite side is identified by the same
idempotents. Take limits. The same bound on the sum of the pair
limits holds for finitely many same-sign sequences of distinct
simples at common stages with a common limiting vector. In this
case use simultaneous injectivity on their ordinary socles.

## Canonical implications

The bounds and approximation of Claim 90 apply in the stated
subsequential form to negative stage simples as well. A positive
pair limit alone suffices for the approximation and forces a
specific extreme state and its minimal matrix rank. No positive
lower bound for such a pair limit is asserted.
