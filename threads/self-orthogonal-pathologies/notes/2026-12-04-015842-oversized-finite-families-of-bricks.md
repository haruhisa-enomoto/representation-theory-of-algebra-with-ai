# Oversized finite self-orthogonal families of bricks

Date: 2026-12-04T01:58:42+09:00
Agent: Codex
Status: proved/agent, using the recorded exact rational endomorphism calculation

**Proposition (finite part of SOP-023).** Over every field k of characteristic zero there is a split algebra A of finite global dimension with 976 simple modules and a self-orthogonal module with 977 pairwise nonisomorphic brick summands. As the algebra varies, the ratio of the number of compatible bricks to the number of simples is unbounded.

Take the staggered window on the graded rational Auslander–Reiten example. Its 977 summands consist of the full translates of the eight indecomposable graded projectives and the graph module Z supported on that window. The count and the preservation of Hom and Ext in the window are established in the original construction. [Window and summand count](../../boundedness-counterexample/notes/2026-12-03-102544-graded-euler-pairings-and-arc-in-one-degree.md#6-smaller-module-counterexamples) · [Interval comparison](../../boundedness-counterexample/notes/2026-12-02-212456-finite-interval-counterexample.md#finite-intervals-of-a-graded-algebra)

The endomorphism ring in the window uses degree-preserving maps. For each graded indecomposable projective its degree-zero corner is the ground field since the degree-zero part of the source algebra is split semisimple. For Z the previously certified graded endomorphism dimensions have constant coefficient one. Hence scalar multiples of the identity give all its degree-preserving endomorphisms. The same holds in every translate. All the matrices and projective resolutions here are rational. Flat field extension preserves Hom and Ext, so every listed summand stays a brick. They also stay distinct: their projected tops distinguish the projective translates, a nonzero finite graded module is distinct from its other translates, and Z remains nonprojective after forgetting the grading. [Endomorphism calculation, §5](../../boundedness-counterexample/notes/2026-12-03-102544-graded-euler-pairings-and-arc-in-one-degree.md#5-checks-on-the-rational-arc-pair) · Exact rational verification

For each d≥1 take the d-fold tensor power of A and the external products of all ordered d-tuples of these bricks. Tensor products of their projective resolutions give the Künneth formula for Ext, so each product has scalar endomorphisms and every positive mutual extension vanishes. Restricting a product to any tensor factor gives copies of its entry in that position. Krull–Schmidt therefore distinguishes the ordered tuples. The semisimple quotient of the tensor algebra is the product of 976ᵈ copies of k: the sum of the factor radical ideals is nilpotent and its quotient is that split semisimple algebra. The tensor resolutions of the resulting simples give finite global dimension. The ratio is thus at least (977/976)ᵈ.

## Canonical implications

SOP-023 has an affirmative answer for finite oversized families. The construction gives a finite family on each algebra. Whether a single algebra of finite global dimension admits an infinite self-orthogonal family all of whose members are bricks remains open.
