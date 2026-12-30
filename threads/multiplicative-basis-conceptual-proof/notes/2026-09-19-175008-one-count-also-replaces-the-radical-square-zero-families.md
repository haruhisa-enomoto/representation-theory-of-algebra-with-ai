Date: 2026-09-19T17:50:08+09:00
Agent: Codex (GPT-6)
Status: proved/agent

# The same dimension count handles the radical-square-zero exclusions

The
[previous dimension-count replacement](2026-09-19-172323-one-dimension-count-for-all-tree-exclusions.md)
left two explicit infinite families in the proper-product appendix. Both
also reduce to its four-cycle count. The homogeneous-transfer lemma already
available in the shortened proof supplies the reduction, so no theorem on
the classification of radical-square-zero algebras is needed.

We use right modules over an algebraically closed field and left-to-right
paths. This note concerns the representation-infinity witnesses. The checks
that the indicated arrows are ordinary, or that a selected diagram has a
bimodule retraction, remain necessary.

## 1. A single dimension criterion

Let kQ/(ρ_1,…,ρ_t) be a finite-dimensional bound quiver algebra, with
relations between radical paths and each ρ_i having specified endpoints.
For a nonzero dimension vector d put

    D=Σ_v d_v²,
    N=Σ_(a:v→w) d_v d_w,
    F=Σ_i d_source(ρ_i) d_target(ρ_i).

If N−F≥D, the algebra is representation-infinite. The representation
variety is a nonempty zero set of at most F scalar equations in affine
N-space: the zero arrow assignment belongs to it. Its dimension is at
least N−F. Every change-of-basis orbit has dimension at most D−1, since
simultaneous scalar matrices stabilize every representation. A finite union
of orbits cannot have the required dimension. Krull–Schmidt turns finitely
many indecomposable types into finitely many orbits at d, giving the
contradiction.

This one statement includes the relation-free criterion and the two
single-relation counts in the preceding note. It uses the standard height
bound for F polynomial equations, together with the two dimension facts
already stated there. The four tree vectors and the all-ones crown vector
remain exactly as recorded. No explicit indecomposable family is required
for these contradictions.

## 2. The two-level category of a radical-square-zero algebra

Let D=kQ/J² be split basic and representation-finite. Grade it by path
length: the identities have degree zero and all arrows degree one. In
the finite homogeneous category of Claim 64, retain two labels v_0,v_1
for every vertex, with degrees zero and one. Its only nonidentity Homs
are

    H(v_0,w_1)=D(v,w)_1.

Thus H is the path category of the bipartite quiver with one arrow
v_0→w_1 for each arrow v→w of Q. There are no composable pairs of
nonidentity arrows and no relations among its arrows. The homogeneous
transfer lemma says that H is representation-finite.

Consequently this bipartite quiver cannot contain a cycle or any of the
four trees with null vectors from the preceding note as a subquiver:
take the corresponding corner and, if necessary, kill extra arrows.
The dimension criterion would contradict finite representation type.
This is only the needed implication; no classification of such quivers
is being imported.

## 3. The two remaining manuscript examples

In the nondeep two-object return argument, the forbidden radical-square-zero
quotient has loops p at b and t at y, together with arrows e:b→y and
l:y→b. Its two-level quiver has the four edges

    b_0→b_1,   b_0→y_1,   y_0→b_1,   y_0→y_1.

This is the four-cycle. Put dimension one at its four vertices. There
are four matrix entries and a four-dimensional base-change group, whose
orbits have dimension at most three. This replaces the top-and-socle
one-parameter family in the proof of the nondeep two-object return lemma.

In the proper L,R-product argument, the forbidden quotient has arrows
r:x→y, s:y→z, f:x→z and a loop t at y. The relevant two-level vertices
are x_0,y_0,y_1,z_1, with edges

    x_0→y_1,   x_0→z_1,   y_0→y_1,   y_0→z_1.

Again this is the same four-cycle with the same vector. This replaces the
two-by-two matrix family excluding the ordinary loop at y.

The five-arrow quotient used in the earlier nondeep-return partner-chain
note is equally covered. It has a loop at b and both arrows between b
and each of two leaves x,y. Its two-level quiver is the tree with
adjacent trivalent vertices b_0,b_1, and four outer vertices x_0,x_1,y_0,y_1.
The vector with the two central entries two and all four leaf entries one
has N=D=12, already in the tree table.

## 4. Exact replacement scope

Together, the preceding dimension-count note and this extension replace
the explicit infinite-family constructions in
local-ray-geometry.tex
and
local-ray-restrictions.tex
at manuscript revision `3a79c7fb6`. They also remove the orientation-specific
reflection steps used only to produce those families. The uniform proof is:

    finite homogeneous transfer → checked corner/quotient/retraction
        → dimension vector with N−F≥D → contradiction.

For a radical-square-zero quotient, insert its two-level homogeneous
category before the final count. This uses the same transfer lemma a
second time, with the simplest possible grading.

The result does not remove the factorization tables producing the local
diagrams, and it does not prove that the universal walk cover used elsewhere
can be omitted. It completes a specific proof refactoring: all these
infinity witnesses use one elementary count and the same small table of
integer vectors. A reader preferring explicit matrix families to the
dimension facts can still use the existing arguments.

## Canonical implications

The dimension-count alternative now covers the two radical-square-zero
families previously excluded from its scope, and therefore all explicit
infinite-family witnesses in the two current local-ray source files.
This is a proved/agent replacement, not an integrated manuscript change or
an independently audited revision. No new data files were produced.
