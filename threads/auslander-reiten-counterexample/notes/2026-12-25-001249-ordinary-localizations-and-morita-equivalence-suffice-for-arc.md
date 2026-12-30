# From ordinary localizations and Morita equivalence to an injective simple of infinite grade

Date: 2026-12-25T00:12:49+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We give ordinary input conditions for the [missing-predecessor theorem](../../representation-at-infinity/notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md).
In particular one can dispense with all calculations of extensions
for the proposed change of coordinates. The passage from that theorem
to the output algebra still uses its finite lift and dg constructions.

Use left modules and composition order. Localizations and equivalences
below are on **all** modules. Call a ring map R→S a flat epimorphism
here if S is flat on the right over R and multiplication S⊗_R S→S
is invertible. It will suffice to use central localizations.

## An ordinary criterion

Take a finite quiver algebra R with relations, allowed to have
infinite dimension. Write F_j R for its path length filtration.
Suppose that the following hypotheses hold.

1. R has a confluent system of reductions replacing forbidden adjacent
   pairs by linear combinations of strictly smaller paths for a
   multiplicative length-first order, with fixed endpoints. There is
   a finite bound h≥2 on lengths of words all of whose adjacent pairs
   are forbidden.
2. There are two flat epimorphisms R→S and R→T whose restriction
   images on modules are given by invertibility of specified matrices
   of paths between vertex sums. There is a k-linear Morita equivalence
   Φ:S-Mod→T-Mod.
3. There are finite R-modules M_i for i≥0, all in the first image,
   with M_{i+1} given by restricting Φ(M_i). Suppose M₀ is nonzero.
   Some vertices vanish on M₀, and T⊗_R V=0 for every R-module V
   vanishing on those vertices. More generally one can use any set
   of matrix invertibility tests passed by M₀ in place of the vertex
   vanishings, with the same annihilation requirement.

Then over k there is a finite-dimensional ordinary algebra with a
one-dimensional injective simple of infinite grade. Thus this gives
failures of Auslander–Reiten and both Nakayama conditions of 140.
The ambient algebra **before** the finite lift can be ordinary and
directed on (h+1) copies of the original vertices.

Indeed take B with vertices (v,i), 0≤i≤h, and spaces of paths
from (v,i) to (w,j) given by e_w F_{j−i} R e_v, using zero for negative
indices, with multiplication in R. Repetition of an R-module places
it on every layer, with the identity paths between adjacent layers
acting by identities. We prove below that repetition on derived
categories is fully faithful with image given by invertibility of
those links on cohomology. This assertion is where a restriction on
the presentation is needed.

For a flat epimorphism, derived restriction is fully faithful since
the counit is invertible by associativity. An object is in its image
exactly when its cohomology modules are, by testing the unit and
using flatness. Thus the two restrictions followed by repetition
are localizations in the sense of 140. The image tests are perfect
tests. Indeed after inverting the links, arbitrary paths act by
composition of layer-one arrows and inverse links. Invertibility
of a matrix of such expressions is tested by a matrix of arrows of
B, by introducing successive variables for intermediate values.
Each new row solves for the new variable using identity or a link.
Eliminating these rows gives the required matrix on cohomology.
Take cones of the corresponding maps of finite projectives. Their
right orthogonal in all degrees specifies the image, and they
generate the kernel by compact localization (or the successive
evaluation cone proof in [the earlier finite lift](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#2-how-to-get-a-finite-adjoint-pair)).

The equivalence Φ acts degreewise on complexes and is enhanced by
ordinary tensor. Now take the repeated M_i. For the test category
at the origin require the links and the tests in 3 on cohomology.
On repeated objects extension to the second chart is simply extension
to T, so it kills this category by flatness. This is the full
annihilation condition of 140. A vertex of dimension one on M₀
gives the line test there. Without that dimension assumption stop
at the nonzero complex of infinite grade and apply [145](2026-12-24-112254-any-nonzero-complex-of-infinite-grade-gives-an-ordinary-injective-simple.md).

## Why the finite directed algebra suffices

Here is a proof with ordinary projective resolutions. First construct
a filtered diagonal resolution of R. In degree n use the free
bimodule relative to the vertices on all length n paths whose
adjacent pairs are forbidden. For n=0,1 use vertices and arrows.
A symbol has filtration n. There are no terms beyond h.

For the monomial algebra killing the forbidden pairs use the
differential removing the leftmost letter into the coefficient on
the left, plus (−1)^n times the corresponding rightmost removal.
Augment by multiplication. The square vanishes by the forbidden
pairs. In a fixed word the basis consists of ways to cut out such
a middle, leaving normal words on the outside. With no forbidden
pair this is the augmented interval of cuts and edges. With forbidden
pair positions exactly the consecutive interval [a,b], numbering
letters from one, the number of letters before the middle is a−1
or a and the number through the end of the middle is b or b+1.
These four cuts give an exact square with signed edges, including
the empty middle at a=b. With a gap among the forbidden positions
there are no cuts. This proves exactness.

Use the same terms over R with normal paths in the two coefficient
positions. Filter their bases by the entire concatenated word, before
reduction. Start with multiplication and the arrow differences, with
the stated monomial leading maps. Inductively on a new symbol start
with the two removals. Its image one step further is supported on
strictly smaller words, by the monomial complex. This error is a
cycle. Its largest word can be removed by subtracting a lift of a
monomial preimage in the preceding term, by the exactness just proved.
Continue downwards, retaining the endpoints. The resulting differential
squares to zero, also after extending bimodule-linearly. Multiplication
on normal words has the prescribed leading monomial product or only
smaller terms, so this extension still has the required leading maps.
The same leading-word argument proves exactness in every length bound,
including at the last term by injectivity there. This proves filtered
exactness, using only finitely many words below each fixed length.

For precision put H=⊕_{j≥0} F_j R z^j, the graded Rees algebra with
central z of degree one. The filtered resolution gives by homogenizing
a resolution of H by sums of

    H e_w ⊗_{k[z]} e_v H

generated in the degree of the symbol. This description follows
from the normal bases, free over k[z] with each word starting in its
own length. Exactness in each grade was just proved. As a resolution
of right H-modules it is split since each term is graded projective
on that side, as is H.

For any complex M over R let M[z] have M in each nonnegative grade,
with a z^j acting by a into the grade j steps higher. Tensor the
resolution over H with M[z] and keep grades 0 through h. This
resolves repetition by terms consisting of the B-projectives at
(w,n) tensored over k with e_v M. Indeed the tensor over k[z]
leaves one copy of that complex as coefficient at the generating
grade n. The resolution can be used for derived extension even for
unbounded M by the finite number of columns and projectivity over k.
The left adjoint of repetition sends each such projective to R e_w,
by evaluation. On the resolution this just sets z=1, giving the
original diagonal resolution tensored with M. Its augmentation is
the counit, hence repetition is fully faithful.

Finally a B-module with invertible links is precisely a repetition,
up to isomorphism. Identify all copies at a vertex via the links.
The arrows agree by the two-layer squares, and the defining reductions
hold by the length-two products. These generate all relations, and
the arrows and links generate B. For complexes, the image is closed
under sums and products by repetition, and under triangles by full
faithfulness. Finite truncation triangles, then the homotopy limit
of lower truncations for a bounded-above complex and the homotopy
colimit of upper truncations in general, prove the claimed test on
cohomology. These limits recover the complexes since cohomology
stabilizes in each degree and products and sums are exact here.
