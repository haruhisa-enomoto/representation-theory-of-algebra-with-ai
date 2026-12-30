# Filling sizes and returning through a finite subcategory

Date: 2026-12-29T06:32:27+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use Hom-finite idempotent-complete extriangulated categories over a
commutative Artinian base. Write Q for closure under deflation targets,
S for closure under inflation sources, and H for the hull closed both
ways. Include sums, isomorphisms and zero. The closures include
summands, and H=QS=SQ by the
[composition argument](2026-12-16-150517-classifying-hulls-by-maps-between-the-boundaries.md).
Size counts indecomposable types.

## 1. Filling an interval

If E is finite S-closed and E ≠ H(E), one can add a single
indecomposable retaining S-closure in that hull. This does not
require AR duality. We give the argument to apply the
[earlier size lemma](2026-12-27-203506-extending-a-family-and-extending-a-weight.md)
also in auxiliary categories.

For X in Q(E) take a right E-approximation and complete it to

    B_X → A_X → X.

It is a deflation since some deflation from E factors through it.
Both of its other terms are in E. Put

    G_X = coker(C(A_X,−)|E → C(B_X,−)|E).

We need only these facts about finite covariant modules.

* G is well-defined on isoclasses and additive. Right minimal
  approximations are unique and additive, by projective covers on
  restricted representables. Extra zero summands of the approximation
  just give identities in the module presentation.
* For an indecomposable X off E, G_X is nonzero and indecomposable
  and determines X. Indeed take a right minimal approximation.
  Then the first arrow is radical since an identity component
  would give a zero column of the approximation. There is no
  zero target summand in the first arrow either, since that would
  give a summand from E in X. Thus the displayed module presentation
  is minimal, and gives the first arrow by Yoneda. A decomposition
  of the module would split this arrow into summands, each an
  inflation by closure of conflations under direct summands.
  Each nonzero module summand gives a nonzero third term since a
  zero third term would give an isomorphism. This proves the claims.
  For X in E the module vanishes.
* Every quotient of G_X occurs. Append components B_X → E' to
  the first arrow with E' in E, using representables to generate
  the desired relations. This is still an inflation, by factoring
  through a split graph map. Its deflation is still a right
  E-approximation since the original first arrow already induces
  an injection on extensions from E, by the Hom sequence.
* An inflation Y → X gives an epimorphism G_X → G_Y. Pull back
  the approximation to X. The middle of the new conflation
  inflates into A_X by the composition axiom for the deflation
  A_X → X followed by the deflation out of X with kernel term Y.
  In detail the axiom gives B_X → A_Y → Y and A_Y → A_X → X/Y,
  where X/Y denotes that third term. Thus A_Y belongs to E. Its
  deflation to Y is a right E-approximation since the new
  extension is the pullback of the old one. The map on the common
  first terms is the identity, giving the asserted epimorphism.

A simple quotient of a nonzero G_X therefore gives one new
indecomposable, and an inflation into a sum of copies of it and
members of E again has source in this enlargement. The hull stays
unchanged. Dualize for Q.

We also use deletion. Given finite S-closed E ⊆ F one can pass from
E to F by adjoining a single type at a time, preserving S-closure.
Indeed unless one can delete a type from F outside E, every such
type admits a radical inflation into a sum from F. Substitute
these inflations repeatedly on all components still outside E.
Eventually all components ending outside E vanish by nilpotence
of the radical on F. Cancellation gives an inflation into E, a
contradiction. Apply deletion successively and reverse the list.

## 2. A finite subcategory closed both ways

Let H₀ be finite and closed under both operations and let
T=add(H₀,a) be Q-closed with a a further indecomposable. Suppose
we have a finite contravariant module W on T testing exactly the
maps d in T which are deflations and whose conflation

    X ─i→ A ─d→ C                                                   (1)

has i a left H₀-approximation. Thus the test is injectivity of W(d).
View T as the projectives for its endomorphism algebra. Write D(W)
for two-term complexes of projectives in degrees −1,0 passing this
test, with triangles in the homotopy category. Suppose also that
extensions have finite length whenever this is needed for the test.

**Correspondence.** The simple at a occurs in the socle of W
and every simple of H₀ occurs in the socle of the restriction. In
particular W is sincere. First terms in (1) give a bijection on
isoclasses

    D(W) → H(T),

preserving sums and indecomposables and taking the H₀ shifts to H₀.
An S-closed family containing all those shifts gives an S-closed
family in the original category.

Indeed a deflation between H₀ objects passing the test splits, as
its first term belongs to H₀. There is no radical deflation from
T onto a. Otherwise substitute on its a-components until these
vanish by nilpotence, then cancel to obtain a deflation from H₀
onto a. Testing generating lists of radical maps into the respective
vertices gives both socle assertions.

Every inflation of a into an object of H(T) splits. Compose into
T using H(T)=S(T). A radical inflation into T would by the same
substitution argument give an inflation into H₀. Hence the composite
and therefore the original inflation split. In particular maps into
a extend across any inflation in (1). Here is a direct verification
which avoids assuming extension closure of the hull. A map X → a,
together with i, gives an inflation X → A ⊕ a. Its third term
belongs to T. By pushout there is an inflation from a into that
term, so the pushout splits, giving the extension of the map.
It follows that i in (1) is a left T-approximation.

Every X in H(T) has such a presentation by appending an approximation
to an inflation into T. Radicality of d is equivalent to left
minimality of i. Indeed a redundant target summand of i splits off
an identity component of d, and conversely. Also isomorphisms of
minimal complexes in the homotopy category are chain isomorphisms
by reduction modulo the radical. Thus uniqueness of minimal
approximations and of completion gives the asserted additive bijection.

For an inflation Y → X with X represented by a sum from the selected
family, append a left H₀-approximation of Y and compose with i plus
the identity on the appended summands. The composition axiom gives
deflations g,h between members of T, whose composite is d with
zero columns added, and with Y first for g. Indeed the intermediate
term belongs to T by Q-closure. The test holds for g by construction,
and for h by the test on the composite. The ordinary triangle
of the composable maps has terms g,hg,h as two-term complexes.
The middle is in the selected family since the extra columns are
H₀ shifts. Hence g is also selected, proving closure.

## 3. Tests used below

In the AR situation of
[the one-object result](2026-12-28-234037-one-more-object-over-a-finite-subcategory-closed-both-ways.md)
take W=D Hom(p ⊕ l,−) restricted to T, with p projective deflating
onto a generator of T and τl representing a generator of H₀ modulo
injectives. This is precisely the stipulated test, by AR duality
and cancellation as in that result.

A second situation is where the ambient category is itself D(N),
for a sincere module N on an Artin algebra. For d in T use the
sum of the following three tests on T, with H a generator of H₀,

    D H⁰(−),      Hom(−,N[1]),       Hom(−,H[1]),

using Artin duality and derived Hom. The first two test deflations
as in [the projective approximation argument](2026-12-29-030646-one-extra-vertex-over-a-compact-perpendicular.md).
The first test means the shifted cone has a two-term representative
and the second gives vanishing against N. Given these, the last
one says exactly that i is a left H₀-approximation by the Hom
sequence.
