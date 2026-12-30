# A semisimple radical layer in one projective corner

Date: 2026-11-18T15:44:53+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically
closed field. For a sign partition with positive idempotent sum e and
negative sum f, put C=eAe, B=fAf, H=fAe and S=(rad B)H+H(rad C).
Suppose S is supported at a single pair of projective vertices and
(rad B)S=S(rad C)=0. Then the closed orthant contains a missing integral
g-vector or has only finitely many indecomposable two-term presilting
complexes. The dimension of S and the number of vertices are arbitrary.

Consequently stable brick Brauer–Thrall II holds for every algebra
with this property in every sign partition, allowing S=0. In
particular it holds when the radical cube is zero and the off-diagonal
part of the radical square is concentrated at one pair. If the entire
radical square is two-dimensional and concentrated at an off-diagonal
pair, the radical cube vanishes automatically.

## Three sizes supported at the two endpoints

Write projective maps in categorical order. The corner runs from a
negative vertex i to a positive vertex j. The first layer of the
differential is the representation of the bipartite quiver Q indexed
by bases of H/S. Choose vertexwise lifts of these bases. The proof of
the [semisimple radical reduction](2026-11-18-142409-stable-brick-brauer-thrall-for-three-simples-and-radical-cube-zero.md#the-residual-spaces-for-an-arbitrary-semisimple-radical)
identifies the remaining fibre over a representation F with the space

    S ⊗ Homₖ(F_i,F_j)

modulo translations by postcomposing F with radical maps of the
positive term and precomposing it with radical maps of the negative
term. The diagonal radicals annihilate S, so these translations are
independent of the chosen lifts. Vertex changes act on the quotient
through Aut_Q(F). An open differential projects to an open quiver
orbit. Over such a representation, the differential orbit is open
exactly when the fibre orbit is open. The reduction preserves direct
sums.

Assume all integral vectors in the orthant are covered. Then Q is
Dynkin by the hereditary Euler-form test. If dim S≤1 the
[one-dimensional reduction](2026-11-18-142219-stable-brick-brauer-thrall-with-one-dimensional-radical-square.md)
already gives the result. Suppose dim S≥2. There must be an arrow
i→j in Q. Otherwise at sizes (1,1) supported just at (i,j) the
representation is zero, all translations vanish, and the scalar
action on S has no open orbit. There is only one such arrow since Q
is Dynkin. Let h be its chosen lift, and set

    L = (rad End(P_j)) h,       R = h (rad End(P_i))

in categorical composition. Both spaces lie in S. At sizes (1,1)
the open quiver representation has arrow 1. Its scalar stabilizer
acts trivially on S/(L+R), giving L+R=S.

At sizes (1,2) write a:k→k² for the nonzero arrow. The translations
are precisely

    L ⊗ k² + R ⊗ im a.

Indeed each target radical map gives an arbitrary two-by-two scalar
matrix acting on a, and source radical maps give scalar multiples
of a. Since L+R=S, the remaining fibre is
(S/L)⊗(k²/im a). The stabilizer of the arrow acts on its second
factor and on the one-dimensional source by scalars. Its orbits
have dimension at most one. At sizes (2,1) the dual calculation uses
the one-dimensional kernel of the surjective arrow. We obtain

    codim_S L ≤ 1,       codim_S R ≤ 1.

In particular failure of any of the three tests above exhibits a
missing vector supported just at i and j. Maps through vertices of
multiplicity zero supply no further term changes at these sizes.

## One remaining coefficient throughout a compatible list

Fix distinct compatible Dynkin indecomposables F₁,…,Fₙ in Q, so
all their direct sums with multiplicities are open-orbit quiver
representations. Their sum with one copy of each has a maximal-rank
arrow i→j. In fact projection to that arrow is a surjective linear
map of representation spaces, and the maximal-rank locus is open
dense. It follows that either each Fₐ(i)→Fₐ(j) is injective or each
is surjective. The same choice works for every multiplicity on the
list, including zero multiplicities.

In the injective case, composing the arrow of F with arbitrary
target matrices realizes all of L⊗Homₖ(F_i,F_j): a linear map
defined on its image extends to F_j. In the surjective case,
composing with arbitrary source matrices realizes all of
R⊗Homₖ(F_i,F_j), by lifting linearly across the surjection. These
term changes have no entries at any other pair, since S has only
one corner. Thus they leave zero coefficients or a common
one-dimensional coefficient quotient on the entire list. A zero
quotient gives the original finitely many indecomposables.

In the other case choose a nonzero functional λ on S with kernel L
in the injective case or R in the surjective case. For an arrow i→q
let L_q⊆S be its compositions with all radical maps P_q→P_j. For
an arrow p→j let R_p⊆S be its compositions with all radical maps
P_i→P_p. These include L_j=L and R_i=R. Define

    P(F) = ⋂_{q : λ(L_q)≠0} ker(F_i→F_q),
    D(F) = F_j / Σ_{p : λ(R_p)≠0} im(F_p→F_j).

After applying λ, the translations from q have the form u(F_i→F_q)
for arbitrary u:F_q→F_j. Those from p have the form (F_p→F_j)v
for arbitrary v:F_i→F_p. For each q or p with nonzero coefficient
one chooses a radical map of coefficient one. Its matrix on
multiplicity spaces is unrestricted. All other first-layer arrows
acted on by the same change give zero because their product lies
outside the sole corner S. There is at most one arrow at each
individual pair in the Dynkin quiver. The postcomposition translations
therefore fill the maps vanishing on P(F), by linear extension from
the image of the joint outgoing map. The precomposition translations
fill the maps into the sum defining D(F), by linear lifting. The
remaining space is exactly Homₖ(P(F),D(F)), with its natural
Aut_Q(F)-action. Both P and D are additive functors preserving quiver
morphisms.

For clarity, integral coverage at one summand forces P(Fₐ) or D(Fₐ)
to vanish, since the automorphisms of a Dynkin indecomposable are
scalars. Coverage at two summands forces every active source and
target factor to be a line: the diagonal blocks vanish and on the
one cross block the two scalars are the only effective changes.
The two sets of active labels are disjoint. Ordering each set by
nonzero maps on its lines gives two independent incidence groups.
All cross matrices occur. The [bipartite poset argument](2026-11-18-142219-stable-brick-brauer-thrall-with-one-dimensional-radical-square.md#finite-type-of-the-remaining-matrix-problem)
gives finite indecomposable type: existence of open orbits at all
multiplicities gives weak positivity of the prinjective form, which
excludes every minimal infinite bipartite poset. This uses
[von Höhne and Simson, Theorem 1.2](https://doi.org/10.1006/jabr.1997.7261)
and [Kasjan, Theorem 2.10(3) and p. 304](https://matwbn.icm.edu.pl/ksiazki/cm/cm76/cm76212.pdf).
Decompositions lift blockwise through the translations. There are
finitely many compatible lists in Q, giving the orthant conclusion.
Across all orthants, finite presilting type gives brick-finiteness.
A missing integral vector gives a [common-vector, common-weight stable
family](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).

## The two-dimensional radical square

Let J=rad A and suppose J² is two-dimensional and supported at the
single off-diagonal pair i→j. If J³ is nonzero it is a line and J⁴=0,
by nilpotence. Choose a nonzero product of three homogeneous radical
maps. Both consecutive products of two are nonzero, hence have endpoints
i→j. The three maps must therefore be a loop a at i, a map h:i→j,
and a loop b at j, with bha≠0. The two elements bh and bha span J²:
bha spans J³, whereas bh cannot belong to J³ since (bh)a≠0. Both
lie in the image of left composition by b on Hom(P_i,P_j). The square
of b vanishes because J² has no diagonal corner. Hence b kills both
generators of J², contradicting b(ha)≠0. This proves J³=0 and
allows the orthant theorem to be applied in every partition.
