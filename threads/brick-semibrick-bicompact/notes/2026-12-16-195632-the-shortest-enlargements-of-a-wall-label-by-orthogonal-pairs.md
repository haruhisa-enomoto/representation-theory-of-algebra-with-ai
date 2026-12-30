# The shortest enlargements of a wall label by orthogonal pairs

Date: 2026-12-16T19:56:32+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
with its strict cut (t,f) over algebraically closed k. Take a
[negative wall label](2026-12-12-170058-maps-across-lower-walls-free-paths-and-approximation-by-earlier-bricks.md)
U∈K of an upward cover of d leaving t, where d⊆t is functorially
finite. Thus U[1] is simple in the heart at d. Put p(Z)=|θ[Z]|.
For length use any additive function ℓ strictly positive on
nonzero modules. All labels mean relative simples at the cut.

## A finite minimum

Use the finite list of positive labels D in d^⊥ with Hom(U,D)=0.
These are orthogonal to U and belong to K, so finiteness follows
from [Claim 109](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md#orthogonal-partners-at-minimum-rank).
For each D put

    b(D)=1+⌊p(D)/p(U)⌋.

Start at M₀=D. To go from M_j to M_(j+1) form a nonsplit extension

    0 → U → M_(j+1) → M_j → 0.                                  (1)

Discard D if the construction stops before b(D) steps. Every step
taken has one-dimensional Ext¹, and the modules constructed are
uniserial in the wide category Filt(U,D). No choice of a line of
extensions is needed.

There is at least one remaining D. Among negative labels X properly
containing U, the least length is

    min_D ( ℓ(D) + b(D) ℓ(U) ),                                   (2)

over the remaining list. The shortest labels are precisely the
M_b from the minimizers, with b=b(D). For such D every M_j with
j<b is a positive label. In particular there is no integral tie
in the ratio p(D)/p(U) for any remaining D. This is a finite test
in terms of the orthogonal list, without an assertion of a uniform
bound on such lists as U varies.

There is also a subquotient assertion. Every negative label
properly containing U has some M_b as a subquotient with M_b a
negative label and M₀,…,M_(b−1) positive labels. Every positive
label Q in d^⊥ either contains such a subquotient or is itself
one of the M_j with j<b(D), now also allowing discarded D and
requiring just that the construction reach j. In the latter case
all earlier M_i in the construction are positive labels too.

## The construction in the wide category

The argument for a single top factor is related to the
[projective lift at a relative simple](2026-12-06-232422-repeated-bricks-at-a-relative-simple-of-a-torsion-cut.md)
and [the uniserial calculation at a rank-three switch](2026-12-16-155441-a-uniserial-extension-for-every-incompatible-switch.md).
Write W=Filt(U,D), wide by the semibrick theorem. Consider an
object M of W with one D-factor, j factors U, and Hom(M,U)=0.
It has simple W-top D, and each proper W-subobject has only
U-factors. Every W-quotient N retaining D has Hom(M,N)=k, using
the top and the absence of maps to U. In particular M is a brick.
Any two such quotients of the same W-length admit a nonzero map
by the equal-class test in K. It is epic since a proper image
would be U-filtered. Their projections from M are therefore
proportional after identification, and have the same kernel.
This proves uniseriality, as well as uniqueness up to isomorphism
of M for each j by the same epic-map argument.

A nonsplit extension (1) preserves the absence of maps to U.
Conversely an M of this kind with j>0 has socle U in W and
is obtained by (1). All the nonsplit middles for fixed ends
are isomorphic and the isomorphisms preserve this socle. Since
both ends are bricks, the extension lines coincide.

Every M_j belongs to d^⊥ by extension closure. It belongs to
either t or f. Indeed the torsion radical tM_j projects either
to zero or onto D since D is a positive label. In the first
case it is zero, since Filt U⊆f. In the second the torsion-free
quotient is an image of a U-filtered module, and belongs to
d^⊥. Such an image belongs to Filt U by the cover interval
at d. Since M_j has no map to U, it vanishes. This proves the
assertion and strictness determines the side by the sign of
p(D)−j p(U). Thus the construction cannot even reach a step j
with that difference zero. In particular each M_b reached is
in f and is an extension of a member of t by U.

## Reduction inside a single module

Say a module has a subquotient Y of the following form if

    0 → U → Y → T → 0,        Y∈f,       0≠T∈t.                   (3)

If any such subquotient exists, take one of least length among
them. Then Y is a negative label and T is a positive label, by
the [two shortening operations](2026-12-16-043341-uniqueness-at-the-least-weight-of-a-lost-label.md#proof).
Indeed pull back a proper nonzero t-submodule of T, or take a
proper nonzero f-quotient of Y. In the latter case U still maps
monically and properly, since its image is nonzero and a retraction
would split (3). In each case we would have a shorter subquotient.

Whenever U maps nontrivially to Z∈d^⊥ it embeds with cokernel
in d^⊥, by simplicity of U[1] in the tilted heart. In particular
T∈d^⊥. Start at T. Whenever the current positive label Q admits
a nonzero map from U, divide by its image. This gives another
positive label in d^⊥. Indeed the quotient is nonzero and in t.
A proper nonzero t-submodule of it would have a preimage properly
inside Q, hence in f. This preimage gives (3) shorter than Y,
contrary to minimality.

The successive quotients end at a positive label D as on the
list. Hence Y belongs to W, with one D and the rest U-factors.
It has no map to U by its negative label property. It follows
that Y is one of the M_j, and the intermediate positive labels
are its successive quotients by W-socles. The signs give j=b(D).
This proves the subquotient assertion for every module having (3).
For a positive Q∈d^⊥ with no such subquotient, run the same
division starting directly at Q. The argument again works, and
Hom(Q,U)=0 by the signs. This proves the other alternative.

Finally there are negative labels properly containing U by the
long-label test of Claim 95. Every such label itself has form
(3). The reduction gives a remaining D and shows that the
right side of (2) is at most the left. Conversely every M_b
reached has form (3), so gives a negative label properly containing
U of at most its length. Equality forces the minimizing M_b
itself to be the chosen subquotient, with all the asserted
properties. This proves (2) and the classification of minimizers.

## Canonical implications

This adds to Claim 90. The possibility of continuing through
successive walls with varying pairs remains open.
