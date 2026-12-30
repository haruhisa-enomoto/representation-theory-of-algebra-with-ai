# Wide subcategories with finite brick complements

Date: 2026-09-10T22:19:11+09:00
Agent: /root
Status: proved/agent

Let A be a nonzero finite-dimensional algebra over any field k, and let
n be the number of simple A-module isomorphism classes. All modules
below are finite-dimensional left modules. A wide subcategory is full,
closed under isomorphisms, kernels, cokernels and extensions. Bricks
and their complements are counted up to isomorphism.

## Statement

Let W be a wide subcategory of mod A. If either W^perp or ^perp W
contains only finitely many bricks, then W is functorially finite,
is equivalent to the module category of a finite-dimensional algebra,
and has at most n simple objects. Here W^perp consists of X with
Hom_A(W,X)=0, and ^perp W consists of X with Hom_A(X,W)=0.

In particular, if at most m ambient bricks lie outside W, then W is
both left finite and right finite. Its torsion closure T(W) is reached
from mod A by at most m downward support tau-tilting mutations. For
each fixed m there are at most 1+n+...+n^m such wide subcategories.

Consequently, if a semibrick S has more than n elements, each of
S^perp and ^perp S contains infinitely many bricks. If all but finitely
many bricks of A form a semibrick, then A is brick-finite.

## Finite brick sets in torsion classes

Every object X of a torsion class T has a finite filtration by bricks
belonging to T. Induct on the ordinary composition length of X. If X
is nonzero and is not a brick, choose a nonzero noninvertible
endomorphism f. Both im f and coker f are nonzero proper quotients of
X, hence belong to T and have smaller length. Apply induction to
the exact sequence 0 -> im f -> X -> coker f -> 0. The dual argument
uses ker f and im f for a torsion-free class.

It follows that torsion classes are determined by their brick sets.
If T has r bricks, a strictly increasing chain of torsion classes
inside T has at most r strict steps: each step adds a brick, and
there are only r available bricks.

Start at the functorially finite torsion class 0. Whenever a
functorially finite torsion class U lies properly inside T, the
Demonet–Iyama–Jasso mutation interpolation theorem gives a support
tau-tilting mutation whose torsion class U' satisfies U < U' <= T.
Thus after at most r steps one reaches T. In particular T is
functorially finite. The dual result holds for torsion-free classes.
The argument requires no assumption that the target T was already
functorially finite.

## Proof for wide subcategories

The identity W^perp=T(W)^perp follows because Hom_A(-,X) vanishes on
quotients and extensions of objects on which it vanishes. Thus
(T(W),W^perp) is a torsion pair. If W^perp has finitely many bricks,
the preceding dual lemma makes it functorially finite. Functorial
finiteness of the two halves of a torsion pair is equivalent, so
T(W) is functorially finite. By definition W is left finite.

Asai's wide-subcategory results imply that a left finite wide
subcategory is functorially finite and equivalent to mod B for some
finite-dimensional algebra B. Its simple objects form a left finite
semibrick, so Asai's cardinality bound gives at most n of them.
Duality proves the assertion when ^perp W has finitely many bricks;
in that case W is right finite. These results over right modules
apply here by using the opposite algebra.

If at most m bricks lie outside W, each perpendicular contains at
most m bricks: a nonzero object of W cannot belong to either
perpendicular because of its identity morphism. The preceding
argument therefore applies on both sides.

For the mutation bound one can work directly with torsion classes.
Suppose T(W) < U with U functorially finite. Mutation interpolation
gives T(W) <= U' < U. Any strict step adds at least one brick to
the increasing chain of torsion-free classes
U^perp < (U')^perp <= W^perp. The dual brick-filtration argument
proves this strictness on brick sets. Starting with U=mod A, there
can be at most m steps before reaching T(W).

A basic support tau-tilting pair has n indecomposable summands and
exactly one mutation at each summand. There are consequently at most
n^j mutation paths of length j from the pair corresponding to mod A.
Finally, W -> T(W) is injective on wide subcategories. Counting paths
of length at most m proves the bound 1+n+...+n^m. Multiple paths to
the same torsion class only decrease the count.

## Semibricks and the rigidity construction

For a semibrick S, Filt S is wide and its simple objects are exactly
the members of S. Its two perpendiculars coincide with those of S.
If either perpendicular had finitely many bricks, the theorem would
give |S|<=n. This proves the assertion about semibricks of size >n.

If all but finitely many ambient bricks belong to a semibrick S,
then W=Filt S has a finite brick complement. Hence its simple set S
is finite. Adding the finitely many exceptional bricks shows that
A is brick-finite.

The infinite semisimple wide subcategory in
[Claim 4's construction](2026-09-06-112707-infinite-ext-orthogonal-rigid-semibrick.md)
therefore has infinitely many ambient bricks in each of its
perpendiculars. More generally, no finite-dimensional algebra can
have an infinite semisimple wide subcategory containing all but
finitely many of its bricks. This obstructs a construction that tries
to retain an infinite semisimple family of isolated rigid bricks
while leaving only finitely many bricks outside that category.

It does not prove that any of the complementary bricks are nonrigid.
The ordinary rigidity question assumes only that almost every brick
is rigid, with no Hom-orthogonality or common wide-subcategory
hypothesis. The implication from that premise to brick-finiteness
remains open.

## Checked literature inputs

- Demonet–Iyama–Jasso, *Tau-tilting finite algebras, bricks and
  g-vectors*, [arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6).
  Local source `references/items/arxiv/1503.00285v6/source/content.tex`,
  lines 306–322 (`characterization-of-ftors`): the equivalence of
  functorial finiteness in a torsion pair; lines 495–528
  (`main-torsion-classes`): mutation interpolation for arbitrary
  target torsion classes.
- Asai, *Semibricks*, [arXiv:1610.05860v5](https://arxiv.org/abs/1610.05860v5).
  Local source `references/items/arxiv/1610.05860v5/source/arxiv-source.tex`,
  lines 1138–1156 (`card_bound`): the bound for left or right finite
  semibricks; 1165–1177: mutations at summands; 1975–2005:
  semibricks and wide subcategories; 2017–2032 (`tors_wide`):
  injectivity of torsion closure and the left finite correspondence,
  credited there to Marks–Stovicek; 2095–2112 (`wide_B`): equivalence
  with a finite-dimensional module category; 2177–2193 (`left_func`):
  functorial finiteness of left finite wide subcategories.

The deductions above are recorded as agent proofs using these checked
inputs; no publication-priority claim is made.

## Canonical implications

Add the finite-complement obstruction and its quantitative form to the
brick claim catalog. Ordinary rigid-brick finiteness remains open.
This is progress toward the existing campaign, not a new allocation
or a full target resolution. The goal and its free-pivot mandate remain
unchanged. No computational data was produced.
