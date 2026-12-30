# Reaching the other end by making injectives projective

Date: 2026-12-30T16:39:36+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The construction

Use the [graph of hereditary categories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md).
Each full summand-closed hereditary subcategory, with a subfunctor
of the given extensions and the inherited realizations, gives

    injectives   →   projectives

if these two families are finite and there are enough of both.
Here finite means finitely many indecomposable types.

**Path theorem.** Let C be essentially small, idempotent complete
and extriangulated, Hom-finite over a commutative Artinian ring
with bilinear extensions. Let T be a finite additive summand-closed
family closed under deflation targets. Suppose its biclosed hull
has enough projectives. Then there is a directed path of at most
|ind T| arrows from T to a family closed under inflation sources.
No assumption on the number of indecomposables in C is needed.

Here is the algorithm. Begin in the hull B of T, the sources of
inflations into T. Use the [hull structure](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#2-restriction-to-a-hull)
which keeps all conflations whose middle term lies in B.
The same letter T denotes the very same objects throughout.

1. If B=T return T.
2. Let I be the injectives of B. Keep the conflations for which
   maps from I lift through the deflation. Use this structure
   to form the new hull X of T. Repeat in X.
3. When the smaller problem returns A, use the original structure
   of B. Keep the conflations for which maps to A extend along
   the inflation. Return the projectives U of this structure.

The third step really is an arrow A→U. Thus the path found inside
X is used unchanged with one arrow appended. The construction
never needs an extriangulated structure on a quotient category.
In particular it uses no exactness theorem for AR translation,
iteration on torsion classes, silting or choices of ideals.

Here is why this gives the matching. Every arrow preserves the
number of types by the change of basis between injectives and
projectives of a hereditary category. A path is in particular
a zigzag of the [graph on all objects](2026-12-30-154430-a-graph-of-ordinary-objects-detects-the-matching.md).
The matrix bound and transport in §§2–4 there, which do not use
existence of partners, give at most one closed vertex of each
kind per component. Conversely the presence of both ends implies
the hull hypothesis by the finite generator argument. Thus one
may take the component of T. Taking opposites gives the other
parametrization of the same components.

**One repeated operation in C is enough to compute the answer.**
For a current family A take the inflation sources x into A
such that every map x→a' lifts in every test

    k → a → a',       a,a' in A,      k→a a left A-approximation.

Call the result s(A), and write q for the opposite operation.
Repeated s starting at T reaches the partner by step |ind T|.
We explain this consequence of the path proof at the end of §4.

We give the two steps of the proof separately. The structure
facts about a single hull are recalled in §5.

## 2. Why the last arrow works

Write P,I for the ordinary projectives and injectives in the
current hull B, and E for its extensions. Write E_I for the
structure in step 2. Suppose A is finite, contains I and is
closed under sources of E_I-inflations in B. Consider the
structure Eᴬ in step 3. These two relative structures are the
subfunctors killed respectively by pulling back from I and by
pushing to A. The [composition check](2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md)
applies in either direction.

**This is hereditary with injectives A.** Every object has an
inflation into A since I⊆A, and appending a left A-approximation
makes it an Eᴬ-inflation. In a conflation

    x → a → y,           a in A,

if the second map is a right A-approximation, then it lifts maps
from I, so x belongs to A. Hence if the first map is a left
A-approximation then y belongs to A as well. To see this append
a right A-approximation to the second map. The new first term
belongs to A by what we just proved. In the morphism from the
old conflation to the new one over the identity of y, the first
map therefore extends along x→a. The new conflation splits,
so y is in A. This proves the assertion about copresentations.

Use the ordinary AR pairing of B from §5. Write a bar for
killing maps through I and an underline for killing maps
through P. Then

    D E(z,x) ≅ B̄(x,τz),                D Eᴬ(z,x) ≅ (B/[A])(x,τz).

Indeed the annihilator of all the pushforward tests consists
of the maps through A. Thus the projectives of Eᴬ are

    U = {z | τz belongs to A modulo I}.                           (1)

They are finite and suffice. Equivalently Eᴬ retains exactly
the extensions killed by pullback from U, by the AR equivalence.
Append a right U-approximation to a deflation from P. Since the
injective copresentations have length one, the first term of
each projective deflation is projective, by extending maps into
the last term of a copresentation. This proves that the structure
has both boundaries and gives the arrow.

**Why U is closed for the original inflations.** Let x→u be
an ordinary inflation in B, with u in U. For any i in I,

    B(u,i) → B(x,i)

is onto. It stays onto modulo P. By the ordinary AR pairing,

    D E(i,τx) ≅ B̲(x,i).

Consequently E(i,τx)→E(i,τu) is injective, where we choose
any representatives for the translate and its map. Append
an inflation into an injective i₀ to τx→τu. We have obtained

    τx → τu ⊕ i₀

as an **E_I-inflation**, precisely by the displayed injectivity
for every i. Its target belongs to A by (1), so τx belongs
to A. Thus x is in U. This is the only transport across
translation required for the path.

## 3. Why the smaller hull has enough projectives

In B fix any finite family D₀⊆T. Use the relative structure
E₀ of extensions killed by pullback from D₀. Let X be the hull
of T in this structure, equivalently the sources of E₀-inflations
into T since T is still closed under deflation targets.

**The projective hypothesis passes to X.** Here is a construction
on objects. First choose t in T, and an ordinary projective
deflation e:p→t in B. Embed p into T by a left T-approximation
and write

    p ─i→ a ─f→ b,         e=v i,           a,b in T.

Then d=(v,f)ᵗ:a→t⊕b is a deflation. More generally in any of
our structures, if v i and f are deflations as above, this
column is a deflation. Indeed push along v i. The pushout
extension splits since v i extends across i. The map to the
new middle from a is a deflation by the composition axiom
for the deflation v i and the original first term. Equivalently
the standard pushout deflation a⊕t→t⊕b, precomposed with
1⊕(v i), factors through its a-component. Cancel and adjust
the splitting by a shear to get the displayed column.

Append a right D₀-approximation h to d, giving an E₀-deflation

    d'=(d,h): a ⊕ d₀ → t ⊕ b.

Pull back along the inclusion of t to obtain e':p'→t. Its
source belongs to X because p' is the first term of the
E₀-deflation a⊕d₀→t⊕b→b, by the composition axiom.

**Claim.** The map e' factors through every deflation onto t
in X. Let l:y→t be any one. In X take a left T-approximation
inflation j:y→c with deflation g:c→c' and write l=w j. Here
c,c' are in T. The column (w,g)ᵗ:c→t⊕c' is an E₀-deflation
by the same observation as for d. Lift e through l in B. On
composing this lift with j, extend across i by k:a→c.
The weak cokernel property of f gives a commutative square

    a  ────────d───────→  t ⊕ b
    │ k                  │ (1 r)
    │                    │ (0 s)
    c  ─────(w,g)ᵗ─────→  t ⊕ c'.

Indeed w k−v and g k both vanish on i. The square extends to
d' since the lower column lifts maps from D₀. Restricting the
resulting map a⊕d₀→c to p' gives a map killed by g, hence
one factoring through j. Its t-component gives exactly the
desired factorization of e' through l.

The right minimal part of e' still has this universal property.
Its source is projective in X. Precompose it by any deflation
onto its source and use minimality to obtain a section.

It remains to go from T to the rest of X. Choose such projective
deflations P_b→b in X with first terms Ωb, on the finite list of
types of T and additively on sums. For any y→a→b in X with
a,b in T, pull back along P_b→b to obtain Ωb→y⊕P_b→a.
Pull back again along P_a→a to obtain a deflation from
Ωb⊕P_a onto y⊕P_b. Thus a finite list generates X by deflations.
The radical argument in §5 gives enough projectives.

For the algorithm take D₀=I. The calculation also works for
arbitrary D₀ as stated, without I being contained in D₀.

## 4. Why the construction stops

Every current hull B has enough projectives by §3, as well as
enough injectives. The two finite boundary sizes agree by §5.
All injectives I lie in T by splitting. If B≠T, some injective
is not projective, for otherwise the two boundaries would be
equal and T would contain all projectives. By deflation closure
this would give B=T.

In step 2 the members of I are now projective-injective and lie
in X. If X≠T the preceding argument applied in X shows that
the list of injectives has grown strictly. Thus the nonterminal
rounds have strictly increasing nonempty lists of types inside
T, giving at most |ind T| rounds.

The smaller problem returns a family A closed under inflation
sources in X. It contains I since all arrows from T onwards in
X preserve the presence of its projectives that are already
in T. Indeed each injective at the start of a hereditary
arrow receives a deflation from the projectives of that arrow,
and an X-projective splits it. Also X is closed under E_I-
inflation sources in B. Thus A has exactly the properties
required in §2. Every hereditary arrow in X is still an arrow
in B because the extension subfunctors and their realizations
are inherited. This completes the proof by appending the arrow
of §2. ∎

**Reading the steps by q.** In §2 we have q(U)=A. Indeed
U contains P, so every object receives a deflation from U.
Since U is inflation-closed, each right U-approximation
deflation has first term in U. Thus the q test says exactly
that the object is injective for the extension structure killed
by pulling back from U. To see sufficiency of the tests, pull
any retained extension back along a right U-approximation
deflation of its last term. It vanishes, so is a pushforward
of that test conflation. This structure is Eᴬ by §2.

For the earlier steps on the path, q computed in X agrees
with q computed in B. Each family there contains I. For such
a family its deflation targets do not change on passing to
E_I, since one may append a right I-approximation. All these
targets lie in X. Every test using a right approximation by
the family is already an E_I-conflation. This proves the
agreement, and the initial passage from C to the hull also
does not change any test. By induction the entire path reads
backwards as repeated q. Apply the opposite result starting at
U. Uniqueness of the deflation-closed vertex in the component
now gives the assertion for repeated s starting at T.

## 5. Structure facts used in a round, including infinite type

We include the arguments to isolate the infinite-type issue.
The following is a short form of the [hull argument](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md)
and [hereditary enlargement](2026-12-29-125106-enlarging-a-hereditary-extriangulated-structure.md).
Assume B=Sub T, T finite and closed under deflation targets,
and B has enough projectives.

**Finiteness.** A finite generator by deflations gives enough
projectives. For each nonprojective on the finite list choose
a nonsplit deflation to it and precompose with one from the list.
Iterate on the nonprojective summands of the sources. Components
still coming from nonprojectives eventually vanish by nilpotence
of the radical of the additive generator. Cancel them. The dual
argument using T gives finite injectives and enough of them.
The last pullback argument of §3, now in B, shows that the
projectives of B also have finite type. In particular all
extensions have finite length by the sequence from a projective
deflation.

**A hereditary substructure.** In B take H=Eᵀ, the extensions
killed by pushing to T. Each x has a copresentation x→a→b by
members of T, by appending a left T-approximation. Thus H is
hereditary with injectives T. It too has enough projectives.
Here are direct details.

Let p generate the B-projectives. For t in T, all classes in
H(t,x) are pushforwards of classes in H(t,pᵐ) along some
ordinary deflation pᵐ→x. Indeed push an H-copresentation
pᵐ→a→b along this deflation. The new middle term is a deflation
target of a by the pushout calculation of §3, hence in T.
The new first map is still a left T-approximation. To extend
x→t' first restrict it to pᵐ, extend to a and then use the
weak cokernel in the pushout diagram. Every class in H(t,x)
is now a pullback along t→b of this H-copresentation, proving
the assertion.

Choose one extension with first term a sum of p, using generators
of the finite module H(t,p) as components. Its deflation to t
therefore factors through every H-deflation to t. Taking a minimal
part gives a projective deflation in H by the argument of §3.
Pull back these deflations along the first arrow of the
copresentations of arbitrary objects. The new sources inflate
in H into projectives, so are projective by heredity. Their
finiteness follows also from the generation argument in §3.
Write Q for the H-projectives.

**The ordinary AR pairing.** Here is the representability
argument, to make clear that the ambient C needs no AR
hypothesis. In mod T put Δx=H(−,x)|T. The H-copresentation
x→a→b presents Δx by T(−,a)→T(−,b). These modules identify
B/[T] with a torsion class L in mod T. Indeed lift maps to
squares of presentations and complete to maps of conflations.
The maps inducing zero are precisely those through T, by
applying them to the copresentation class. The defects of
H-deflations in T are closed under quotients by cancellation
and under extensions by triangular presentations. Explicitly
a surjection on cokernels lifts to a square from f to g. The
row made of the target component and g is split epic. Composing
with the direct sum of f and an identity gives a deflation
factoring through g. The triangular case is a product of two
diagonal steps and a shear.

Fix z and put F(x)=D E(z,x) for the extensions of B. The
extension sequence for the H-copresentation gives

    F(x) / tr_T F(x) ≅ Hom(Δx, D B(z,−)|T).

The trace here is the span of images of the F(a) for maps
x→a to T. It is generated by the chosen left approximation.
After dividing by it one has the dual of the cokernel of
B(z,a)→B(z,b), giving the formula, natural by completing maps.
On the right we may replace the target by its largest submodule
in L. Hence this quotient of F is representable modulo T. Since
the trace is finitely generated as well, F admits a finite
generator, say a right minimal one B(−,w)→F given by η∈F(w).

If h:x→w kills η, append an inflation x→i into an ordinary
injective. Then η, with zero component at i, comes from the
third term of the new inflation by the extension sequence.
That element in turn comes from η by generation. The resulting
endomorphism of w fixes η and is invertible by minimality.
Thus h factors through i. This proves that F is represented
by w modulo injectives. The dual argument uses H-projectives Q
and gives the other representation. These are inverse AR
equivalences. Indeed natural transformations E(z,−)→E(z',−)
are precisely maps z'→z modulo projectives. Evaluate at a
projective deflation onto z and use the extension sequence,
then argue dually for the other variable. This proves the
pairing used above.

**Equality of the boundary sizes.** By the pairing for H=Eᵀ
as in §2,

    |ind Q| = |ind P| + |ind T| − |ind I|.

Also |ind Q|=|ind T| by the two bases of a hereditary category.
For clarity a copresentation q→a→b sends [q] to [a]−[b],
and a presentation c→d→t by projectives sends [t] to [d]−[c].
These are well defined by comparing two copresentations at
their common source and dually. For the composite use a
projective deflation onto a followed by a→b. Its first term
is the sum of q and the first term for a, by composition and
splitting. The opposite calculation gives the other composite.
Thus |ind P|=|ind I| as required.

## Canonical implications

The hereditary graph gives an existence proof for the matching
by restricting conflations on the same objects. The smaller hull
inherits enough projectives even if one imposes lifting from an
arbitrary finite subfamily of the input. The last step uses the
ordinary AR pairing on the current hull only. Each nonterminal
round has strictly more injectives than the preceding round.
