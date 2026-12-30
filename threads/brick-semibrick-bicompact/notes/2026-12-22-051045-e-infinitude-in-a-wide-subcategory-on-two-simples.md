# E-infinitude in a wide subcategory on two simples

Date: 2026-12-22T05:10:45+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over an arbitrary field k.
For a semibrick {B,D} of two finite modules put
W(B,D)=Filt(B,D). Its simple objects are B and D. We
refer to it as a rank-two wide subcategory. We count
endolengths in the original module category.

## A local criterion

The following conditions are equivalent.

1. A is E-infinite.
2. Some W(B,D) contains infinitely many bricks.
3. Some W(B,D) contains an infinite semibrick.
4. Two rank-two wide subcategories are strictly nested.
   Equivalently some W(B,D) contains a pair of orthogonal
   bricks other than {B,D}.
5. For some B,D and some m, the full subcategory of W(B,D)
   of intrinsic Loewy length at most m is equivalent to
   mod R for a **two-simple brick-infinite** finite-dimensional
   k-algebra R.
6. There exists a fully faithful k-linear exact functor
   mod R→mod A for some such R.
7. Some continuous complete finite lattice quotient of
   tors A is not polygonal in the sense of
   [DIRRT, lines 886–890](https://arxiv.org/abs/1711.01785v4).

The functor in (5) can be taken to induce isomorphisms
on Ext¹ between the simple objects. The rank-two category
then contains, in particular, all the images of the
semibrick and the uniserial towers from the
[curve construction](2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md) applied to R.
For (7) one can instead allow all finite lattice quotients.

We prove a more precise assertion. Suppose there are
infinitely many bricks of endolength d, with d least
possible. Then there is a **single pair** B,D of smaller
endolength that filters infinitely many of them. More
precisely, there are finitely many candidate pairs and
they account for every nonsimple brick of endolength d.
One may take m=d in (5). The same assertions hold for
ordinary length or ordinary k-dimension in place of
endolength, whenever such a least d exists. In particular
they apply over every infinite field in E-infinite type.

## Realizing finite Loewy layers

For clarity we give the argument without assuming W
functorially finite. Let W be any wide subcategory with
a finite simple list S. Write W_m for its full subcategory
admitting a filtration of length at most m by semisimple
objects of W, for m≥1. This is the ordinary intrinsic
Loewy bound, by taking successive socles. It is preserved
under W-subobjects and quotients, so W_m is full exact
abelian with simple list S.

Here is a generator in W_m. Start with P₁ the sum of
the simples. Given P_j, take the extension of P_j by a
finite sum E of simples having as components k-bases
of Ext¹_W(P_j,L) for each simple L. These spaces are
finite by extension closure in mod A. The middle term
P_{j+1} belongs to W_{j+1}. Inductively every M in
W_{j+1} is a quotient of a finite sum of P_{j+1}.
Indeed modulo its socle use an epimorphism from copies
of P_j. Pull back to an extension by the socle. This
extension is a pushout of copies of the displayed
extension along a map from the copies of E to the socle,
by the basis property. Add extra copies of P_{j+1}
surjecting onto the socle if necessary.

Use left modules. Taking the components of a k-basis
of Hom_A(A,P_m) gives a left W_m-approximation of A,
by the generator assertion and projectivity of A.
Take one of smallest dimension A→P. Any endomorphism of
P fixing this map is invertible by Fitting decomposition.
A map P→N in W_m which vanishes on A must vanish, since
otherwise the approximation would factor through a
proper kernel in W_m and minimality would fail. Thus
Hom(P,−) on W_m represents the underlying vector spaces.
It is faithful and exact, so P is a projective generator.
Consequently W_m≃mod R for a finite-dimensional k-algebra.
All extensions between simple objects are retained for
m≥2. There is no extension-closure claim in mod A for W_m.

For any brick X in W its intrinsic Loewy length is at
most its ambient endolength, since each intrinsic socle
layer in the increasing filtration is invariant under
End_A(X). It is also bounded by ordinary length or
k-dimension. This point handles finite base fields.

## Proof of the criterion

By [Claim 10](../CLAIMS.md#10-endolength-and-scalar-extension),
in E-infinite type there is a least d with infinitely
many bricks of endolength d. Apply the [pair theorem](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md)
to the whole lattice. Every nonsimple such brick is
filtered by two strictly smaller bricks for both size
functions. Hence only finitely many pairs are possible
and one of them accounts for infinitely many of the
bricks. All of them for this pair lie in W_d. This
proves (5), including the refinement and the assertion
about Ext¹, since d≥2. The same reasoning works with
the other size functions, using
[Claim 9](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction)
for existence over infinite fields.

Clearly (5) implies (6). In (6) the source is E-infinite
by the [rank-two theorem](../CLAIMS.md#1-rank-two-and-purely-transcendental-extension).
By Claim 9 it has an infinite semibrick, which remains
one inside the filtration category of the two simple
images. Thus (6) implies (3), which implies (4) and (2).
For (4) take any pair different from the simple pair
in the larger wide. Its filtration category is inside
the latter and proper, by uniqueness of the simple list
of a length category. Conversely any rank-two wide has
this form. If (4) holds then it already holds at a finite
Loewy layer of the larger wide, by retaining the two
extra bricks. The finite algebra of that layer has two
different semibricks of full size, so is E-infinite by
Claim 9. This even proves (5) directly.

Finally in E-finite type W(B,D) is functorially finite
by Claim 9 and hence equivalent to the module category
of a finite-dimensional algebra, by the approximation
argument above. That algebra is E-finite by the semibrick
criterion. The rank-two theorem gives brick-finiteness,
excluding (2). This proves (1)–(6).

## Finite quotients and polygons

A polygon is an interval whose open part is the disjoint
union of two nonempty chains, with no cross comparisons.
Polygonality asks that two distinct covers of a common
element generate such an interval up to their join,
and dually down to a meet.

Suppose A E-finite. By [automatic continuity](2026-12-22-045906-automatic-continuity-of-torsion-lattice-quotients-over-every-field.md)
any finite quotient q is complete. Lift a pair of covers
at a common lower endpoint as in [the pair theorem](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md#lifting-at-a-common-endpoint).
The interval up to the join is tors W(B,D) for their
labels and maps onto the required interval. This torsion
lattice is a polygon by the two-simple brick-finiteness
just proved and [DIRRT, lines 1925–1956](https://arxiv.org/abs/1711.01785v4).
One can also see this directly. There are only finitely
many torsion classes since they are determined by their
bricks. Two upper covers can occur only at zero, as they
would give a semibrick of size two, necessarily the two
simples, both right perpendicular to the lower point.
Dually two lower covers can occur only at the top.
At the bottom there are precisely two atoms, incomparable
with join the top. This gives the two chains.

The image of the polygon remains a polygon since both
bottom edges survive. Its two chains map to chains and
every interior point on one has meet bottom and join
top with every interior point on the other. The two
distinct bottom covers guarantee both interiors are
nonempty. Apply the dual argument at an upper endpoint.

Conversely suppose (4). Realize tors W(B,D) as a wide
interval of tors A. Take the two bottom edges and a
second pair of edges in this interval with common lower
endpoint and labels the other two bricks. Their existence
follows from the semibrick interval construction of the
pair theorem. The second lower endpoint is strictly
above the first. Indeed the only bottom labels are
B,D. Take a continuous complete finite quotient retaining
the four edges by the [finite observations](2026-12-22-045906-automatic-continuity-of-torsion-lattice-quotients-over-every-field.md).
Their images are covers. Distinct labels cannot project
to the same cover, by the lifting argument in [the pair theorem](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md#lifting-at-a-common-endpoint).

The two first edges project to distinct covers with
join the image of the top of the interval. The second
pair cannot start at that same bottom image. Indeed
every nonzero element of tors W(B,D) contains a simple
object, hence an atom. Neither atom is contracted with
zero. There is now a second fork
strictly above the bottom inside the image interval.
This contradicts polygonality. This proves (7) and its
variant.
