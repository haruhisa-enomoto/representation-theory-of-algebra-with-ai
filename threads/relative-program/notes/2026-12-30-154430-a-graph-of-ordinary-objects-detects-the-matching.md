# A graph of ordinary objects detects the matching

Date: 2026-12-30T15:44:30+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The graph

Let C be essentially small, idempotent complete and extriangulated,
Hom-finite over a commutative Artinian ring, with bilinear
extensions. Take **all basic objects** up to isomorphism as
vertices, including zero. Equivalently take all finite additive
families A, full, replete and closed under summands. Write |A|
for the number of indecomposable types and Q, Sub for closure
under deflation targets and inflation sources.

Here is an arrow A→B. Use both of the following rules.

* Every a in A receives a deflation from B. An extension between
  objects of A is zero if its pullbacks along maps from B are zero.
* Every b in B inflates into A. An extension between objects
  of B is zero if its pushforwards along maps to A are zero.

All pullbacks use maps into the last term and all pushforwards
use maps out of the first term. In a module category the first
rule just asks that A consist of quotients of B and that a
short exact sequence between two objects of A split whenever
applying Hom(B,−) preserves exactness. The second uses submodules
and Hom(−,A). It suffices to use the two basic objects for the
extension tests by additivity and naturality.

**Forget the directions.** The resulting graph is unchanged by
passing to the opposite category. There is no restriction on the
sizes of adjacent vertices.

**Theorem.** In each connected component there is at most one
deflation-closed vertex and at most one inflation-closed vertex.
If either occurs it has maximum size in that entire component.
If both occur they are matched, and every matched pair occurs
this way.

In particular there is a common parameter set. Take components
where the minimum of |Q A ∖ A| and the minimum of |Sub A ∖ A|
are both zero, using indecomposable types. The minimizers need
not be the same. The maximum vertex size n grades these
components. They parametrize on the one hand the deflation-closed
families of finite size n whose hull has enough projectives and
on the other the inflation-closed families of size n whose hull
has enough injectives.

There is also a reading by intersection. On the vertices A of
maximum size in such a component the two families are

    T = ⋂ Q A,                        U = ⋂ Sub A.                  (1)

One may instead restrict the entire graph to any one size n.
This gives the same matching. Allowing arbitrary sizes in a
zigzag cannot join any two distinct closed vertices of the
same kind, even ones of different sizes.

For an easy example take 1→2, with interval notation. The two
vertices {1,12} and {2,12} are joined both directly and via
the smaller vertex {12}. The tests hold because the first
family consists of injectives, the last of projectives and
12 has no self-extensions. An example with infinitely many
vertices in one component appears in §5.

## 2. A bound from a single list of conflations

Fix an inflation-closed vertex U. At a vertex A consider a
bimodule J(u,a)⊆C(u,a) on Uᵒᵖ × A. Ask for conflations

    k ─g→ v ─p→ a,              k,v in U,                          (2)

for each a, with the following properties. The image of C(u,p)
is J(u,a) for every u in U. Every J-map from k to an object
of A extends across g by a J-map.

Then

    |A| ≤ |U|,             with U ⊆ Sub A in case of equality.     (3)

Here is a short argument by matrices. Use the arrows gₐ of (2)
for the indecomposable a. For all pairs a,c the extension property
and weak kernels give

    C(kₐ,v_c) = g_c C(kₐ,k_c) + C(vₐ,v_c) gₐ.                      (4)

Indeed compose the test map with p_c, extend in J, lift the
extension through p_c and subtract. Remove identity summands
of the arrows. What remains for each a is one nonzero
indecomposable arrow up to isomorphism, since decomposition of
an inflation decomposes its third term, and a zero third term
means an isomorphism. Different a give different arrows.

A collection of arrows in U satisfying (4) contains at most |U|
nonidentity indecomposable summands up to isomorphism. This is
the [elementary basis bound](2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md#2-an-elementary-fact-about-two-term-complexes).
Here is an alternative over an algebraically closed field.
The vectors [v]−[k] of such summands are linearly independent.
Indeed an integral relation, separated into its positive and
negative parts, would give two sums of arrows with the same
source and target after adding identities. Each orbit under
changes of basis contains a nonempty open set in the affine
space of all arrows with these terms. The differential of the
orbit map is onto by (4) for the arrow with itself, so the
orbit map is dominant. Thus the two orbits meet. Krull–Schmidt
cancels the identity summands and gives the same multiplicities.

In case of equality fix u in U. Take a map u→a in J generating
J(u,−) and lift it through pₐ by h:u→vₐ. The additional arrow

    (gₐ,h): kₐ ⊕ u → vₐ

still satisfies all instances of (4). For the new source,
solve first on kₐ and then on u using the generator property
after composing with p_c. For the new target the old right
side only increases. Hence this arrow, up to identity summands,
is a sum of the old ones. In particular it is an inflation.
The composition axiom for kₐ→kₐ⊕u→vₐ shows that pₐ h is an
inflation. This proves (3). The argument also gives
[the entire other system](2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md#6-the-other-direction-is-forced-by-equal-size)
at equality.

## 3. Why the bound survives a zigzag

We show that existence of J as in §2 passes **in both directions**
over each arrow A→B. At U itself use the identity deflations.

Choose conflations

    x → b₀ ─r→ a,            b ─s→ a₀ → y                        (5)

for each a in A and b in B, where r is a right B-approximation
and s a left A-approximation. They exist by finiteness, the
two containment conditions and cancellation. The first splitting
test says precisely that every map x→A extends across x→b₀.
Push the conflation along this map to see the assertion. For
the converse every extension in the test is killed on pulling
back along r, hence is such a pushforward. Dually every map
B→y lifts through a₀→y. There is no membership condition on
x or y.

**From B back to A use composition.** Given J at B set

    J'(u,a) = sums of composites u ─J→ b → a.

For r in (5) compose p_{b₀} with r. This generates J'(−,a)
by the right approximation. The first term of the composite
belongs to U by inflation closure, and it has the extension
property by the [product calculation](2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md#3-presenting-every-vertex-at-the-last-one).
In that calculation generate ideals by the indicated bimodules.
Extending the maps out of k into arbitrary targets follows by
factoring through their generating maps into B. The extension
across x→b₀ uses exactly the first test in (5).

**From A to B use pullback.** Given J at A set

    J'(u,b) = {f:u→b | h f lies in J for all h:b→A}.

One left approximation s in (5) suffices for this test.
Use the composition axiom for v→a₀→y to pull back (2) along s,

    k ─g'→ w ─p'→ b
    ║      │ d    │ s
    k ─g─→ v ─p─→ a₀.

The map d is an inflation, so w lies in U. The relation
s p'=p d gives p' in J'. Pullback of the extension class
shows that every J'-map into b lifts through p'.

For z:k→b' in J' take the second conflation of (5) for b',

    b' ─s'→ a' → y',        with class η.

Extend s' z across g by h:v→a' in J. Complete this square to
a morphism of conflations with last component t:a₀→y'. If
the bottom row of the diagram has class δ, we obtain

    z_* (s*δ) = (t s)*η = 0.

The vanishing holds since every map B→y' lifts by the second
test of (5). Hence z extends across g' to l:w→b'. Also
s' l−h d kills g', so factors through p'. Its value is in J
by definition of J'. Thus l belongs to J', as required.
This is the [pullback calculation for ideals](2026-12-29-204326-deleting-a-boundary-from-a-two-sided-ideal.md#right-approximation-of-an-object-of-q)
using only the local splitting tests.

## 4. The components

Starting at an inflation-closed U the two operations of §3
give (2) everywhere in the component. Therefore (3) bounds
the size at every vertex. If U' is another inflation-closed
member, interchanging the starting points gives equal sizes.
Now U⊆Sub U'=U' by (3), so U=U'. At every vertex of maximum
size (3) similarly gives U⊆Sub A. Since U itself participates,
this proves the second intersection in (1). Taking opposites
proves the first and the parallel uniqueness assertion.

Every arrow preserves the biclosed hull by its two containment
conditions. If the component contains both a deflation-closed T
and an inflation-closed U, their common hull has enough projectives
and injectives, since it is Q U and Sub T respectively and the
two families are finite. See the [finite generator argument](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md#1-defects-and-projectives).

For any such T the [approximation operations](2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md#5-the-proof-by-binary-strings)
give a path from T to its partner U. Each step satisfies (5)
by the [one-edge calculation](2026-12-30-152228-multiplying-along-the-paths-between-two-closed-families.md#2-a-single-step).
These steps all have the same size. Thus the existence proof
and the uniqueness proof also work in the fixed-size graph.
This proves the theorem. Neither the full matching criterion
nor a comparison of different ideal choices is needed for the
uniqueness proof.

## 5. A hereditary example

In a hereditary module category consider the component of the
injectives, hence also of the projectives. It consists exactly
of the **faithful rigid basic modules**. It can be infinite even
when the two distinguished families are finite.

Indeed full hull is faithfulness. For a faithful module the
regular module embeds in a power by evaluation. Taking quotients
then gives the entire category. Conversely the annihilator
persists on subquotients. Rigidity is preserved in both directions
along an arrow. If A is rigid, B⊆Sub A gives Ext¹(B,A)=0 by
heredity, so the second splitting test forces Ext¹(B,B)=0.
Conversely rigidity of B and A⊆Q B give Ext¹(B,A)=0, and the
first test gives rigidity of A. Finally every faithful rigid
module lies between the injectives and the projectives by the
two arrows of §1. Indeed its quotients include the injectives
and its submodules include the projectives by the full hull
test, and the splitting tests follow from rigidity.

For two parallel arrows 1⇉2, take vector spaces of dimensions
m and m+1, for m≥1. The two arrows include the first space as
the first and last m coordinates. They are linearly independent,
so the representation is faithful. An endomorphism is scalar.
In fact its two overlapping m by m blocks in the second matrix
are both the first matrix, with zero entries at the two exposed
edges. This forces constant diagonals with all off-diagonals
zero. The Euler form at (m,m+1) is 1, so Ext¹ vanishes. Thus
infinitely many different single indecomposables occur in this
component of maximum size two.

## Canonical implications

The graph is defined on ordinary objects with no marked vertices
or prescribed rank. Its undirected components separate all
finite closed families on each side. Components having both
kinds of closed vertex give the common parameter, including
in infinite representation type, and (1) reads both endpoints
on the largest vertices.
