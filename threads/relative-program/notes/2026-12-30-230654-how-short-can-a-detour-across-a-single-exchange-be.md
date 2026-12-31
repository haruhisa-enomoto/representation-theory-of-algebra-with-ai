# How short can a detour across a single exchange be?

Date: 2026-12-30T23:06:54+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
of an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. Vertices are finite additive replete
summand-closed families of the same size. Write + for adjoining
an indecomposable type. Fix a single exchange

    A = R+x → B = R+y,               y → m → x,      m in R.

Suppose **neither A nor B is on a directed cycle**. A detour
will mean a directed path from A to B through a third vertex.
As usual ignore identity arrows.

1. A detour by **single exchanges** requires at least five steps.
   [Six steps are possible](2026-12-30-224102-a-single-exchange-with-an-acyclic-interval-and-a-six-step-detour.md),
   even with the entire interval acyclic.
2. A detour by **two arbitrary arrows** forces a nonzero multiple
   of the class of x to be an integral combination of the classes
   of members of R, using only the conflation relations on the
   three arrows. In particular this detour is impossible if an
   additive function to the rationals vanishes on R but not on x.

The hypotheses concern only the two endpoints. In particular
no local or global finiteness of the graph is needed.

## 1. The first two and last two exchanges

For a fixed family F use the extriangulated substructure
with extensions E making F projective-injective by requiring
lifting and extension for its members. Write H for Hom modulo
maps factoring through F. Every exchange keeping F is valid
in this structure by its two approximation tests. When writing
rows modulo F below, we suppress **only** summands in F
in their middle terms. All rows are actual conflations.

We recall two facts.

* If two distinct types x,r can each be removed from F+x+r,
  [simultaneous mutation](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#4-simultaneous-exchanges-without-a-greatest-outgoing-arrow)
  gives conflations with middle terms in F ending at x and r,
  whose first maps are left (F+x+r)-approximations. Hence

      E(x,F+x+r) = E(r,F+x+r) = 0.

  Indeed maps from the first terms to this family all extend
  and the middle terms are projective. There is a dual statement
  for incoming exchanges.
* For a conflation y → u → x of class δ, if E(x,u)=0 then
  δ generates E(x,y) under pullback by End(x). This follows
  from the Hom sequence. Two such classes with x indecomposable
  and E(x,y) nonzero differ by an automorphism of x. Indeed a
  nonunit relating the two generators would force a generator
  to be killed by a unit, by locality. We also use the dual
  generation criterion E(u,y)=0.

The first single exchange in a detour must remove an r in R.
Otherwise [uniqueness](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#2-fix-n1-summands)
would give B. It inserts a type z outside A and B, since
a family in their union reached by one arrow from A must
belong to the [two-element interval](2026-12-30-213346-a-perfect-matching-detects-when-temporary-summands-are-needed.md#2-the-intermediate-families-using-only-the-two-ends).
Thus the path starts

    A = F+r+x → L = F+z+x,             F = R ∖ {r}.

The dual observation gives U = (R ∖ {t})+w+y immediately
before B, where t belongs to R and w is outside both ends.

**If the second exchange removes x, it must insert another
type outside A and B.** In fact E(x,A)=0 by the two choices
at A, so the exchange cannot insert r. Suppose it inserts y.
By the row z → u → r for the first step, E(x,z)=0 as well,
since u is in A and x → r maps lift to u. Thus the exchange
rows for x to y at A and at L have middle terms u′ with
E(x,u′)=0. They represent the same extension up to an
automorphism of x. Their common middle belongs to F since
it is both in F+r and in F+z. Consequently the first step
A → L keeps the middle of the direct exchange. The
[isomorphism at a fixed middle](2026-12-30-223419-isomorphic-subgraphs-on-the-two-sides-of-a-relative-syzygy.md#2-the-isomorphism)
sends A → L to an arrow from B to the vertex obtained by
exchanging x for y at L. To see the identification, at
either vertex the least outgoing neighbour containing y
is given by the exchange, whose interval has two members.
This would give a nontrivial cycle at B. This proves the
assertion. The reversed assertion for the penultimate
exchange follows by duality.

In particular a detour cannot have two or three single
exchanges. Indeed L contains x and lacks y, while U contains
y and lacks x. A step L → U would have to replace x by y.

## 2. Reduction of the four-step case to two possibilities

A general observation will be useful. On any initial path
keeping x, **every** map from y to a member of the current
vertex kills the direct exchange class by pushforward. This
holds at A by approximation. If it holds at L and there is
a step L → V keeping x, take any copresentation v → l₀ → l₁
for that step. The map of **ambient** extensions

    E_C(x,v) → E_C(x,l₀)

is injective, since x belongs to V so its maps to l₁ lift.
This proves the assertion at V even when other summands of
L disappear. In particular the initial path cannot contain y.

Write the four-step detour as A → L → V → U → B. If V
contains x, it lacks y by this observation. The penultimate
step would be x to y. The case of y alone is dual. Hence
neither occurs in V.

By §1 the second step removes x and adds a type outside A
and B. It follows that V contains exactly the types R ∖ {r}
from R. Dually this set is R ∖ {t}, so r=t. Use F = R ∖ {r}
throughout the rest of the proof. We have

    E(x,A) = E(r,A) = E(B,y) = E(B,r) = 0,
    E(x,z) = 0 = E(w,y).

The group D=E(x,y) is nonzero of finite length, since the
direct exchange generates it as an End(x)-module. We have
two possibilities according as z=w or z≠w.

## 3. One temporary type next to both endpoints

Here the path, suppressing F, is

    rx → zx → zh → zy → ry.

The first two letters in each vertex denote the two free
types. By E(z,y)=0 every map z → x factors through the
direct exchange middle and thus through F+r. Every map
z → r in turn extends over the first exchange middle in
F+x, since E(r,r)=0. Hence modulo F every map z → x is
a sum of maps z → x followed by radical endomorphisms of
x, the latter factoring through r. By nilpotence H(z,x)=0.
Dually H(y,z)=0.

The first and last exchanges therefore have middle terms
in F by minimality, and so do the two intermediate ones.
Indeed the second uses the right (F+z)-approximation of x
and the third the left (F+z)-approximation of y. We obtain

    z → f₁ → r,        r → f₂ → z,
    h → f₃ → x,        y → f₄ → h,              all fᵢ in F.

In particular H(x,r)=0 by E(x,z)=0. Passing twice to the
first terms gives H(y,r)=0 as well. To spell this out, for
two rows u′ → f → u and v′ → g → v with f,g in F, both
H(u,v) and H(u′,v′) identify with E(u,v′) by the two Hom
sequences, since F is projective and injective.

Thus the left (F+r)-approximation of y in the direct exchange
also uses only F. The first term of the minimal right
F-approximation of x would then be both h and y. This is
impossible.

## 4. Two different temporary types next to the endpoints

Here the path is

    rx → zx → zw → yw → yr.

The four exchange rows, still suppressing F in the middle,
are

    z → xᵃ → r,       w → zᵇ → x,       y → wᶜ → z,       r → yᵈ → w.

The integers a,b are either both positive or both zero.
Indeed the two corresponding approximations give a left
and a right generating set of H(z,x), and minimality says
each set is empty exactly when that space is zero. In
the latter case z and w are the two first terms of the
minimal right F-approximations of r and x. Thus V is the
simultaneous mutation of A at r and x. It lies above B in
the outgoing order at A. The resulting arrow B → V gives
a cycle at B, which is impossible. Dually c,d are positive.

Restriction along the first row gives an injection

    Dᵃ → E(z,y)

by E(r,y)=0. The second gives a surjection

    D → E(z,y)ᵇ

by E(w,y)=0. Comparing lengths now gives ab ≤ 1. Thus
a=b=1, and dually c=d=1. In particular the two central
rows have the form

    w → z ⊕ f₁ → x,              y → w ⊕ f₂ → z,       fᵢ in F.

Their w → z components generate H(w,z) over End(z) on
the left and over End(w) on the right respectively. They
coincide up to automorphisms and maps through F. Indeed
the right generator cannot belong to rad End(z) times
H(w,z), for otherwise the entire nonzero bimodule would
belong there. Hence it is a unit times the left generator.
To absorb a difference w → f → z with f in F, extend
its first map to z ⊕ f₁ by the left approximation property.
The correction on z then
factors through f and lies in rad End(z), so the coefficient
of the original w → z component remains a unit. An invertible
change of coordinates therefore makes both components the
same map u.

We spell out the cancellation giving a conflation

    y → f₁ ⊕ f₂ → x.                                              (1)

Add the identity of f₂ to the inflation from w and shear
the z component by the map f₂ → z of the second row. The
result is an inflation i from w ⊕ f₂ to z ⊕ f₁ ⊕ f₂ with
third term x and with π i the deflation onto z of the
second row, where π is projection to z. Compose the
inflation from y in the second row with i. By (ET4) the
third term T of this composite fits in a conflation
z → T → x obtained by pushing the class of i along π i.
This is split as π i extends to π. In coordinates T=z ⊕ x
the map from z ⊕ f₁ ⊕ f₂ to T has x component the
deflation completing i and z component extending π i.
The latter can be chosen equal to π, since any difference
factors through the x component by the weak cokernel property.
Cancelling the identity on z gives (1).

Both (1) and the direct exchange generate D as in §1, so
the direct exchange has middle in F. This is impossible by
the [gap of at least three arrows with fixed middle](2026-12-30-223419-isomorphic-subgraphs-on-the-two-sides-of-a-relative-syzygy.md#4-consequence-for-a-detour).
Indeed from the last vertex L of the initial part keeping x
to the first vertex U of the final part keeping y there are
only two arrows. The proof of that result requires just that
B lie on no directed cycle. This finishes the four-step case.

## 5. Two arrows of arbitrary sizes

Suppose A → M → B is a detour. Some map M → x does not
factor through R. Indeed otherwise, in the outgoing order
at A, one has B ≤ M by lifting through the direct exchange
row. Here one uses the [local silting order](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#2-one-sided-hereditary-categories)
in H⁺(A), where R is injective. So B → M, giving a cycle
at B. Dually some map y → M does not factor through R.

Use minimized rows for the two arrows at each indecomposable
v of M. In the first, v → a₀ → a₁, the term a₁ cannot
contain x. Otherwise all maps M → x would lift along the
radical differential a₀ → a₁. Modulo maps through R this
would express each such map as a sum of others followed
by radical endomorphisms of x. Iterating gives zero by
nilpotence, a contradiction. Dually in b₁ → b₀ → v the term
b₁ cannot contain y. Thus the rows have the forms

    v → xᵃ ⊕ r₀ → r₁,                  s₁ → yᵇ ⊕ s₀ → v,

where all rᵢ,sᵢ belong to R. Some a is positive since a map
M → x fails to factor through R and the first maps are left
A-approximations. Likewise some b is positive.

Passing to classes modulo those of R gives

    [v] = a[x] = b[y] = −b[x].

Consequently (a+b)[x]=0 there, with a+b positive for at
least one v. This works already for the free abelian group
on the finitely many types in the diagram modulo just the
displayed row relations, including the direct exchange.
This proves the second assertion.

## Canonical implications

Short detours are obstructed even if cycles occur elsewhere
in the component. The number of individual exchanges and
the number of arbitrary arrows obey different restrictions.
