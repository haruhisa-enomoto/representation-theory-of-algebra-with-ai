# The cycle bounds the delooping gap for one-sided serial algebras

Date: 2026-09-08T09:49:45+09:00
Agent: codex
Status: proved/agent; authoring-agent audit only

## Target and remaining question

Ruoyu Guo, *Homological Invariants of Left and Right Serial Quiver Algebras*,
Contemporary Mathematics 845 (2026), 41–56,
DOI 10.1090/conm/845/16955, arXiv:2506.02307v2, ends with two questions.
The first asks for quiver-and-relation bounds on delooping gaps. The last
asks whether left serial algebras can have arbitrarily large
`dell Λ^op−Findim Λ` and/or `ddell Λ^op−Findim Λ`.
The exact source is `submission_v2.tex`,
lines 615–623; the last question starts at line 621.

We attack the last question, using A=Λ^op to work with right modules.
Thus A is right serial, and the opposite finitistic dimensions below
measure left A-modules. The theorem gives a bound independent of the
sizes of the attached trees and the lengths of the relations. It does
not settle whether a growing cyclic part permits unbounded gaps.
This is partial progress, not another campaign resolution.

## The bound

Let k be any field and A=kQ/I a connected finite-dimensional monomial
algebra such that every vertex has at most one outgoing arrow. Suppose
Q has a cycle, with c vertices. Let e be the sum of its vertex idempotents,
f=1−e, and put

    B=eAe=A/AfA,       T=A/AeA.

Here B is a cyclic Nakayama algebra. The quiver of T is the forest
feeding into the cycle. Delooping invariants use finite right modules.
Write f_L(A), F_L(A) for the little and big finitistic dimensions of
left A-modules. Set

    g=gldim T,         b=pd_A(_A B),        σ=φ-dim(mod-B).

When T=0 set g=0. Then g and b are finite, and for every q≥1,

    f_L(A) ≤ F_L(A) ≤ q-ddell A ≤ q-dell A
        ≤ max{g,b+σ} ≤ f_L(A)+σ.                         (1)

Moreover σ≤2c−2. Consequently

    0 ≤ ddell A−F_L(A) ≤ dell A−F_L(A) ≤ 2c−2.           (2)

If B is self-injective, then σ=0 and all inequalities collapse:

    q-dell A = q-ddell A = f_L(A) = F_L(A) = max{g,b}
                                                               (q≥1). (3)

This includes c=1: the cyclic corner is then k[x]/(x^l), l≥2.
The trees, their branching, and their admissible monomial relations
are unrestricted. If there is no cycle at all, A has finite global
dimension and all the invariants in (3) instead equal gldim A.

For an absolute quiver bound, let h be the largest number of arrows
in the unique path from a tree vertex to its first cycle vertex,
with h=0 if there are no tree vertices. Then

    q-dell A ≤ h+2c−2.                                  (4)

For disconnected algebras apply these assertions to each component and
take maxima. A single cycle of unbounded Loewy length cannot create
an unbounded gap; any family doing so must have unbounded cycle sizes
and non-self-injective cyclic corners.

## Finite homological tests from the two corners

There are no paths from a cycle vertex to a tree vertex. Hence right
projectives supported on the cycle are exactly the inflated right
B-projectives. Inflation mod-B→mod-A is exact and preserves minimal
projective resolutions.

On the other side, every left A-projective Af_i associated to a tree
vertex is supported entirely on the tree. Inflation of left T-modules
is exact and preserves projectives and minimal projective resolutions.
In particular,

    g≤f_L(A).                                           (5)

The left A-module B has finite projective dimension. For each cycle
vertex i, the quotient Ae_i→Be_i has kernel supported on the tree.
Such a kernel has projective dimension at most g by the preceding
inflation statement. Thus b≤g+1 when there is a nonempty tree, while
b=0 if A=B. Since B is a finite left A-module,

    b≤f_L(A).                                           (6)

For nonempty trees, their longest directed path has at most h−1 arrows,
so g≤h−1 and b≤h. These estimates also follow directly from minimal
resolutions: every nonzero differential moves the top strictly along
the acyclic quiver. They imply (4) once (1) is proved.

## Detecting entry into the cycle by Tor

Fix a right simple S. All its nonzero syzygies are uniserial, since
each indecomposable right projective is uniserial. A nonzero syzygy
either has top in the tree or is entirely supported on the cycle.
As long as syzygies remain nonprojective with top in the tree, taking
another syzygy moves that top strictly forward along the unique path
toward the cycle. Thus there are only two cases.

First, the resolution terminates at a projective whose top is still
in the tree, without previously entering the cycle. Put p=pd_A S.
Restriction of right modules to tree vertices is exact and sends each
projective in this resolution to its nonzero T-projective counterpart.
Every differential remains radical. The restricted sequence is therefore
a minimal T-projective resolution of length p, so p≤g. In particular
q-dell_A S≤g for every q.

Second, for a least t≥0 the syzygy U=Ω_A^t S is nonzero and supported
on the cycle; U is allowed to be projective. We claim that

    t≤b.                                                (7)

There is nothing to show for t=0. Otherwise, let P_• be the minimal
right A-projective resolution of S. For j<t its projective P_j has
top in the tree, hence P_j⊗_A B=0. From degree t onward the resolution
is the inflated minimal B-projective resolution of U, so tensoring
with B changes none of those terms or differentials. Consequently

    Tor_t^A(S,B) ≅ U ≠0.

Finite projective dimension b of the left module B proves (7).
This is the useful opposite-side estimate: the time spent before
entering the cycle is already detected by a finite-pd left module.
No passage of finitistic dimension through an arbitrary quotient is used.

## Stable periodicity in the cyclic corner

For a Nakayama algebra B let K be the free abelian group on its
nonprojective indecomposable right modules. There are finitely many
such modules. Minimal syzygy induces an endomorphism L of K sending
each basis vector either to another basis vector or to zero.
The zero value includes a projective syzygy.

Let G be the direct sum of all indecomposable B-modules. The definition
of the Igusa–Todorov invariant φ(G) says that L is injective on
L^nK for all n≥φ(G). The definition of σ gives φ(G)≤σ. Because
L^σK is spanned by a subset of the finite basis, injectivity makes
L permute that subset. Thus, for every finite B-module U,

    Ω_B^σ U is a direct sum of periodic nonprojective modules
    and projectives.                                    (8)

Every summand in (8) is a stable retract of a syzygy of any prescribed
order: for a periodic summand, go sufficiently far around its syzygy
cycle; projectives are allowed in the stabilization. Inflation to A
preserves this assertion.

For clarity, rank stabilization by itself would not justify (8) for
a general algebra. Here it does because there are finitely many
indecomposable modules and a nonzero nonprojective syzygy of an
indecomposable is again indecomposable. These are the specific
Nakayama properties used in this argument.

The numerical bound

    σ≤2c−2                                               (9)

is a checked literature input. Emre Sen, *Syzygy Filtrations of Cyclic
Nakayama Algebras*, arXiv:1903.04645v3, `arxiv-source.tex`, lines
1587–1592, bounds φ-dimension by 2r≤2c−2 in infinite global dimension
for a non-self-injective cyclic algebra, where r is the number of
irredundant relations. Lines 2551–2554 recall and prove Gustafson's
bound gldim B≤2c−2 in finite global dimension; there φ-dimension is
global dimension. The self-injective case has σ=0 directly, since
syzygy permutes the nonprojective indecomposables. The source's
definition of φ is at lines 1470 onward, and the general bound is
also summarized in Theorem B, lines 266–269. These assertions apply
to the split cyclic quiver algebras over arbitrary k used here.

## Completing the proof

In the second case of the Tor argument, Ω_A^(t+σ)S is infinitely
deloopable by (8). Hence

    q-dell_A S≤t+σ≤b+σ     for every q≥1.

Together with the first case this gives the upper bound in (1).
The comparisons F_L(A)≤ddell A≤q-ddell A≤q-dell A follow from the
source definitions and the Guo–Igusa finitistic-dimension bound.
Equations (5)–(6) give the final inequality. Thus (1)–(2) follow,
and σ=0 gives (3), including equality with the little dimension.
The height estimates give (4). QED.

## Literature screening and evidence limits

The existing source catalog and canonical records were checked before
selection. The exact final question was not already answered there.
The public record retains arXiv v2, and the author's research page
confirms the 2026 published chapter. Guo's theorem gives equality on
the other serial side, and a sufficient condition on the side treated
here. Its displayed seven-vertex example has a gap of one. None of
those statements supplies (1) or settles the unbounded-gap question.

The forward-citation checks were:

    uv run python tools/reference_citations.py arxiv:2506.02307v2 --json > data/homological-implications/serial-delooping-gap/guo-citations.json
    uv run python tools/reference_citations.py doi:10.1090/conm/845/16955 --json > data/homological-implications/serial-delooping-gap/guo-doi-citations.json

The arXiv lookup failed to resolve the older title in both providers.
The DOI retry matched the correct 2026 chapter in OpenAlex, reporting
zero citations; Semantic Scholar returned HTTP 429. Coverage is therefore
incomplete. Focused public searches did not identify the asserted cycle
bound or an answer to the last question. This does not certify novelty.

The proof was audited for module sides, both distinct quotient functors,
preservation of projectives, the projective-terminal case, the Tor degree,
and the special hypotheses needed to turn φ-stabilization into periodicity.
There is no numerical computation, independent-agent review, or owner check.

## Canonical implications

Add Homological Claim 75 and union allocation 36 as partial progress on
Guo's final serial-gap question. The campaign remains at 28 resolutions
(15 positive and 13 negative). A fixed number of cycle vertices cannot
produce an unbounded ordinary or derived gap, and a self-injective cycle
produces no gap. The growing-cycle, non-self-injective case remains open;
the argument does not determine whether its upper bound is asymptotically
attainable. No new thread or manuscript is created.
