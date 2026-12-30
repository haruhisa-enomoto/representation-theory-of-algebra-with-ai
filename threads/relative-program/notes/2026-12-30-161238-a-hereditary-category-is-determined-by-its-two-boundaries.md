# A hereditary category is determined by its two boundaries

Date: 2026-12-30T16:12:38+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Start with any two basic objects

Here is a graph one can draw before choosing a closed family.
In the given category C take all full subcategories carrying
a hereditary extriangulated structure with enough injectives and
projectives of finite type. For each one draw a single arrow

    injectives  →  projectives.

**The two ends of this arrow determine its entire category.**
For example, in a module category the objects and the short exact
sequences in it are forced, including when it has infinitely many
indecomposables.

Throughout, C is essentially small, idempotent complete and
extriangulated, Hom-finite over a commutative Artinian ring with
bilinear extensions. All families are full, additive, replete
and closed under summands. Finite refers to the number of
indecomposable types, so a finite family amounts to one basic
object. By a structure on a family we mean a subbifunctor of
the extensions of C on it with the inherited realization, giving
an extriangulated category. It need not use all extensions in C.
Hereditary with both boundaries means that each object has a
conflation x→i₀→i₁ with injective i's and a conflation p₁→p₀→x
with projective p's. We include the split structures.

For two finite families A,B consider conflations in C

    x ─i→ a₀ ─f→ a₁,             b₁ ─g→ b₀ ─p→ x,                (1)

where the a-terms belong to A and the b-terms to B. In **either**
row require every map from its first term to A to extend along
the first arrow and every map from B to its last term to lift
through the last arrow.

**Boundary theorem.** A→B occurs precisely when the first row is
available at every x in B and the second at every x in A. These
tests imply |A|=|B|. For such a pair the following descriptions
give the same objects.

* Those admitting the first row of (1).
* Those admitting the second row of (1).
* The objects in the unique hereditary category with boundaries
  A,B in C, denoted H(A,B).

Its extensions are exactly the extensions of C between these
objects killed by pushing to A. Equivalently use those killed
by pulling back from B. This tests even an extension whose
middle term is initially unknown.

Thus one can draw the whole graph by (1). We give its relation
with ordinary rigid objects, then identify the components giving
the matching by local conditions in §5.

## 2. One family and one direction

For a single finite A retain the extensions in C annihilated
by pushing along all maps from the first term to A. Equivalently,
every such map extends over the middle. These extensions Eᴬ give
a substructure by the [composition argument](2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md),
which uses no closure of A. Write H⁺(A) for the objects x admitting

    x → a₀ → a₁      in Eᴬ,         a₀,a₁ in A.

This means a left A-approximation is an inflation with third term
in A. One may use any left A-approximation. Minimizing it removes
zero components from the target and the corresponding split
summands from the third term. The same observation, using direct
sums of minimal approximations, proves summand closure of H⁺(A).

The family H⁺(A) is extension-closed in Eᴬ. For x→y→z with
ends in it push along x→a₀ from the presentation above. The
extension of z by a₀ splits and the composition diagram gives
y→a₀⊕z→a₁. Follow the first map by the direct sum of the identity
and z→a'₀ from a presentation of z. The new third term is an
extension of a'₁ by a₁ and again splits. This proves the claim.

So H⁺(A) is hereditary with enough injectives, exactly A. Write
E for its extensions. We recall two useful facts.

* For an inflation w→v in it, E(v,z)→E(w,z) is onto. Compute
  both by an injective copresentation of z and extend maps
  to its last term by injectivity. Also E(z,v)→E(z,u) is onto
  for a deflation v→u. Indeed push a copresentation v→a→a'
  along v→u. The new middle term is a deflation target of a,
  hence injective. To see this last fact compare a conflation
  out of its first term with an injective copresentation of
  that term by the common-source diagram. Both extensions by
  an injective in that diagram split. Pullbacks from a' now
  prove the surjectivity.
* A rigid family, meaning that E vanishes between all its
  objects, has at most |A| indecomposable types. For
  copresentations x→a₀→a₁ and y→c₀→c₁ of members of the
  family, every map a₀→c₁ is a sum of one through a₀→a₁ and
  one through c₀→c₁. Restrict to x, lift by rigidity, extend
  to a₀ by injectivity and subtract. Thus the [matrix
  bound](2026-12-30-154430-a-graph-of-ordinary-objects-detects-the-matching.md#2-a-bound-from-a-single-list-of-conflations)
  applies in the opposite category. In particular no additional
  type is compatible with a rigid family of size |A|.

There is a dual H⁻(B) for any B with projectives B, formed using
the extensions E_B annihilated by pulling back from B.

## 3. Proof of the boundary theorem

The tests at the two boundaries are necessary by projectivity
and injectivity. Assume those tests. The first row on B places
B in H⁺(A) and gives E(B,B)=0 by the lifting test and the
copresentation. The second row on A gives the dual assertion.
The two bounds of §2 give |A|=|B|. In fact given equality of
sizes either test forces the other by [one-sided completion](2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md#6-the-other-direction-is-forced-by-equal-size)
with the whole Hom.

The description by the first row in (1) is

    D = {x in H⁺(A) | E(B,x)=0}.                                  (2)

Indeed compute this extension group using the copresentation of x.
This family is extension-closed in H⁺(A) and contains A and B,
so has enough injectives exactly A.

For x in D use the first row of (1) and a second row ending in
a₀. The pullback in H⁺(A) gives two conflations

    b₁ → w → x,                     w → b₀ → a₁.

We have w in D by the first one. The second and heredity give
E(w,B)=0=E(w,w) from E(b₀,B)=0=E(b₀,w). Thus w belongs to B
by the rigid bound. The first conflation gives the second row
in (1) including both tests. The reverse implication is dual.
In particular D has enough projectives exactly B and is hereditary.

Any Eᴬ-extension with ends in D is killed by pullback from B
by (2). Dually any E_B-extension with ends in D is killed by
pushing to A. Thus the structures agree.

For uniqueness let H be any other structure with these boundaries.
Its objects lie in D and its extensions are Eᴬ-extensions.
For x in D take x→a₀→a₁ in (1). Choose an H-deflation b→a₁
from B. It lifts through a₀→a₁ in C. Appending it to a₀→a₁
gives an H-deflation since we appended an arbitrary component
to an H-deflation. In C the first term is x⊕b by the lifting.
Thus x belongs to H by summand closure. Finally any Eᴬ-extension
with first term x is a pullback in C of an H-copresentation of x,
since it vanishes on pushing to the middle injective. This
proves equality even of the subbifunctors of extensions. ∎

In particular the outgoing neighbours of A in this graph are
exactly the rigid families of size |A| in H⁺(A). Indeed rigidity
gives the first test in (1) and equal size suffices. The analogous
statement at B uses H⁻(B). In H(A,B) itself every rigid family X
of this size gives both arrows A→X→B.

## 4. Detecting a missing subobject by exchanging one summand

Say A satisfies the approximation condition if

    x → a → z,   a in A,   x→a a left A-approximation   ⇒   z in A

for conflations of C. Equivalently H⁺(A)=Sub A where Sub denotes
all inflation sources into A. Indeed any such inflation can
be augmented by a left approximation. By the [symmetry
lemma](2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md#3-a-symmetry-of-the-tests)
this is also the opposite condition, H⁻(A)=Q A, using the family
of all deflation targets. All families closed on either side
satisfy it.

Here is a local fact valid even without this condition. A has
an outgoing neighbour different from A iff H⁺(A) is strictly
larger than A. When so there is one obtained by changing just
one indecomposable.

Indeed choose a nonsplit copresentation x→v→w in H⁺(A), and
an indecomposable summand a of w where the extension is
nonzero on restriction. Then v→w→a is a nonsplit deflation
in H⁺(A). Write A' for A with a omitted. There is a deflation
to a from A' in H⁺(A). To see this replace each summand a in v
by another copy of the same deflation and compose. Repeat.
Every component a→a remaining after r steps belongs to the
r-th power of the radical of End(a), since none was invertible
initially. This power eventually vanishes. Cancel the zero
components. Thus a minimal right A'-approximation f:v'→a
is a deflation in H⁺(A) by cancellation.

Take its conflation

    y → v' ─f→ a.                                                (3)

It does not split. The first term y has no summand in A since
such an injective summand would contradict right minimality.
It is indecomposable. Otherwise split its minimal left
A-approximation accordingly. Each nonzero summand contributes
a nonzero third term, impossible since a is indecomposable.

Put X=add(A',y). Every map A'→a lifts through f. So does
every map y→a since it extends along y→v' by injectivity of a.
Thus X is rigid in H⁺(A) and we have the desired arrow A→X.

Conversely each arrow changing a single summand arises this way.
For such an X write y for the new indecomposable, and take its
minimal copresentation y→v→w in H⁺(A). Its differential is radical,
since an isomorphism summand would contradict left minimality.
The group E(A',y) vanishes, so w has no summand in A'. Also v,w
have no common summand by the matrix condition of §2 for y with
itself. Hence v belongs to A', w is a nonempty sum of copies
of a and v→w is a minimal right A'-approximation. Minimality
follows since y has no summand in A. It is therefore a sum
of copies of (3), so there is just one copy.

A consequence for A satisfying the approximation condition is

    no outgoing single exchange    ⇔    A is inflation-closed,
    no incoming single exchange    ⇔    A is deflation-closed.      (4)

## 5. Components without a chosen closed family

Use the one fixed graph of §1. Its arrows preserve size. Ignore
loops in talking about sources and sinks, and ignore directions
for connected components. Take the components satisfying

1. all vertices satisfy the approximation condition of §4,
2. there are a source and a sink, possibly equal.

The second condition can use just the single exchanges in (4).
Keep the entire graph for connectivity. Neither the conditions
nor the drawing of the graph distinguish a preferred direction
after passage to the opposite category.

**Theorem.** In each such component the source and sink are
unique. Taking the source gives a bijection from these components
of size n (the common vertex size) to the finite deflation-closed
families of size n whose biclosed hull has enough projectives.
Taking opposites gives the other bijection to the inflation-closed
families whose hull has enough injectives. The case of a module
category includes all finite sizes.

Indeed every arrow here gives an arrow of the [ordinary object
graph](2026-12-30-154430-a-graph-of-ordinary-objects-detects-the-matching.md)
by its approximation tests. At a vertex A satisfying the
approximation condition every outgoing arrow of that graph
with unchanged size gives an arrow here. For b in the target
take b→a₀→a₁ with a left A-approximation. Then a₁ is in A
and the extension test inside the target gives the lifting
in (1). The other row follows by equal size. The same comparison
works at a target by duality.

By (4) a source and a sink as in the theorem are respectively
closed under deflation targets and inflation sources. They are
therefore unique and matched by the ordinary object graph.
Conversely, in the fixed-size component of any such closed
input with the hull hypothesis, every vertex satisfies the
approximation condition by the [presentation calculation](2026-12-30-155434-all-vertices-of-the-same-size-between-the-closed-families.md#3-left-approximations-at-an-intermediate-vertex).
It contains both closed ends by [the graph theorem](2026-12-30-155434-all-vertices-of-the-same-size-between-the-closed-families.md#7-consequences).
Thus the two graphs give exactly the same component there.
This proves the bijection.

In fact for a component of the theorem **one outgoing category
contains every object appearing in any outgoing category at A**.
It is H(A,s(A)) on the full family Sub A, with extensions Eᴬ.
Indeed s(A) is exactly the projectives of H⁺(A) by the lifting test
on its copresentations. We know A→s(A) by the graph theorem,
so apply (2). The opposite construction gives H(q(A),A)
on Q A. This also supplies a description of the two operations
purely by hereditary categories.

Equivalently, in condition 1 one can require that every inflation
source into A occurs in some outgoing category and every deflation
target from A in some incoming category. Indeed this gives the
approximation condition by §2 and the converse for the selected
components is the preceding paragraph.

## 6. The order inside one arrow

Take any arrow A→B in a component of §5. Use the
[intrinsic order](2026-12-30-160108-the-order-between-the-closed-families-and-its-spaces-of-maps.md)
on the component, and write H=H(A,B), E for its extensions.
Then

    [A,B]  =  {rigid families of size n in H},
    X≤Y    ⇔  E(Y,X)=0                 for X,Y in [A,B].           (5)

For any A≤X≤Y≤B, H(X,Y) is the full family

    {z in H | E(Y,z)=0=E(z,X)}                                    (6)

with the restricted structure of H. Thus these categories on
smaller intervals are actually inside the category on the
original interval.

For the proof recall two facts about the order. If A≤X≤Y≤B,
all comparable pairs in this chain are arrows because B≤s(A)
and s is monotone. Moreover all maps between the later and
the earlier member factor through every intermediate member,
since the greatest choices multiply and on arrows they are Hom.

Take X between A,B. In x→a₀→a₁ from A→X the maps B→a₁
factor through X and therefore lift. Thus X lies in H and is
rigid there. The converse is §3. Similarly if X≤Y, use a
copresentation of x in X. Every map Y→a₁ factors through X and
lifts. This gives E(Y,X)=0.

Here is a useful observation in H. If E(z,X)=0 with X rigid of
size n, take an injective copresentation z→a→a' and a conflation
x₁→x₀→a with x₁,x₀ in X. Such a conflation exists in H by §3
applied within H. Lift z→a through x₀ and append a left
X-approximation. This gives a conflation

    z → x → c       in H,             x in X.

Then E(c,X)=0 by approximation, E(X,c)=0 by heredity, and
E(c,c)=0 by heredity again. Thus c belongs to X by the bound.
Taking z in Y with E(Y,X)=0 gives the first row of (1) for
X→Y by rigidity of Y. This proves (5).

For (6) the observation and its dual put every indicated z
in H(X,Y). Conversely take z→x→x' as in (1) for X→Y.
In H there is a conflation y₁→y₀→x' with y₁,y₀ in Y by the
dual observation using E(Y,X)=0. Every map y₁→A extends over
y₀. Therefore any C-extension of x' by a member of A killed
by pullback from Y is zero, by pulling back along y₀→x'.
In particular z→x→x' is an Eᴬ-conflation. We have z in
Sub A=H⁺(A). All maps B→x' lift since they factor through Y.
As Eᴬ(B,x)=0 this gives Eᴬ(B,z)=0 and z is in H by (2).
The two tests and rigidity of X now give E(z,X)=0=E(Y,z).

The inclusion of structures follows as well. An H-extension
between objects in (6) vanishes on pushing to X. Conversely
the second row for such a z can be chosen in H by the dual
observation. The preceding pullback argument with z in place
of x' shows that pushing any H(X,Y)-extension to A gives zero.
This proves equality of the structures. ∎

## 7. Calculating the next family by ordinary images in a module category

Let A be any finite family in a module category of an Artin
algebra, with the approximation condition of §4. Work in its
hull, the modules over the quotient algebra by the annihilator
of A. Indeed the regular module over this quotient embeds into
a power of the generator of A by evaluation. The tests are
unchanged since every sequence we use to define s(A) has
middle term in A.

In the hull take the indecomposable projectives and the inverse
AR translates of the noninjective indecomposables of A. For
each module z on this list form

    zₐ = z / ⋂{ker h | h:z→a, a in A}.

Then s(A) consists of the summands of sums of the modules zₐ.
Thus this gives the arrow to s(A) from a finite computation on
A. Dually for q(A) take the injectives and the AR translates of
the nonprojectives in A, and use the sum of images of maps from
A. For vertices in §5, repeating either procedure reaches the
corresponding closed family in at most |A| steps by the graph
theorem.

To prove the formula, the modules z on the list are precisely
the indecomposable projectives of Eᴬ on the **whole hull**.
Indeed by the AR pairing the dual of Eᴬ(x,y) is

    Hom(y,τx) modulo maps through injectives and A.

This follows by dualizing the requirement that the extension
vanish on pushing to A. Evaluate at y=τx for projectivity.
Moreover Eᴬ is equivalently the extensions killed by pullback
from all z on the list. Under the pairing and the AR equivalence
the subspace generated by these pullbacks on the dual side is
exactly the maps through A modulo injectives. There are enough
such projectives, by appending a right approximation from the
list to an ordinary projective surjection.

Now z→zₐ is universal for maps into Sub A. Indeed zₐ is the
image of an evaluation map into a finite sum of members of A.
Each map z→x into Sub A factors uniquely through this quotient.
Consequently zₐ is projective on Sub A for Eᴬ. To lift a map
from zₐ through a deflation there, first lift from z and then
use the unique factorization. Such objects also suffice. Factor
a projective Eᴬ-deflation onto x in Sub A through the corresponding
quotients. The last factor is an Eᴬ-deflation by cancellation
and belongs to the structure on Sub A since its kernel embeds
into its source. By §4, Sub A=H⁺(A), so the projectives are
exactly s(A), proving the formula. In particular their number
of types is |A| by §1, and H(A,s(A)) is defined even without
the assumptions on the component in §5.

More generally the same restriction of projectives works whenever
the chosen projectives for Eᴬ admit universal arrows to Sub A,
meaning that every map to Sub A factors uniquely. The proof only
uses that uniqueness, cancellation and closure of Sub A under
inflation sources.

## Canonical implications

One graph is obtained from all hereditary structures on full
families with finite boundaries. Each arrow has exactly one
such category. Rigid objects give all its intermediate vertices
in the components of §5, and (6) gives the structures on the
subintervals. Missing subobjects and quotients there are detected
by a single exchange. In a module category AR translation and
ordinary images give the two maximal steps.
