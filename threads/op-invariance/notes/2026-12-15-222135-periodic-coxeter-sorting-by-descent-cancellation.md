# Reversing a periodically relabelled Coxeter word

Date: 2026-12-15T22:21:35+09:00
Agent: Codex /root, session codex-periodic-20261215
Status: proved/agent. No independent audit or owner check.

## 1. The statement

Let (W,S) be a Coxeter system, possibly of infinite rank, and let σ be
a permutation of S preserving the Coxeter matrix. Let R be a finite word.
Write R_i = σ^i(R) and read the doubly infinite word

    ... R_{−1} | R_0 | R_1 ...

in that order. Restrict S to the union of the supports of all blocks and W to its
standard parabolic subgroup on this set. Assume that the
generators having finite σ-orbit generate a **finite** parabolic subgroup.
There are only finitely many such generators, since R is finite. The
requirement is on their subgroup. We impose no reducedness assumption on R.

A mask chooses positions of R and repeats those choices in every block.
For a **forward** mask the following test must pass on every finite interval.
Start at the identity, test that each next letter s is a right ascent of the
current element, and multiply on the right by s just when its position is
chosen. A failed ascent invalidates the mask even at an unchosen position.
Define **backward** masks by reading in the opposite direction with the same
rule. In the quotient–submodule terminology forward is right-locally sorted, backward is
left-locally sorted. For example the forward test says that the chosen
letters preceding any position in the interval, followed by its letter,
form a reduced word.

**Periodic sorting theorem.** With z marking the number of positions
chosen per block,

    Σ_{forward masks M} z^|M| = Σ_{backward masks M} z^|M|.            (1)

For any m ≥ 1 the same conclusion holds for masks repeating after m
blocks, with the number of choices in those m blocks as exponent. Use
R_0 ... R_{m−1} and σ^m, which has the same finite-orbit letters. The
empty block is immediate.

The proof has two parts. We count by a trace on which extra starting
states cancel. We then expand the very same operators in a different way.
Every term in the second expansion contributes equally in the two
directions. Keeping track of the descents of a *single* group element
suffices. The subword formula (8) below gives the common enumerator.

## 2. Conventions and elementary Coxeter facts

Write ℓ for Coxeter length, L(x) and RDes(x) for the left and right simple
descent sets. Use the weak order

    x ≤ u   iff   u = v x with ℓ(u) = ℓ(v)+ℓ(x).

Thus x is a suffix. An edge down from u has the form u → t u with
t in L(u). We call t its label. A right ascent of u is a right ascent of
every x ≤ u, since every reduced ending for x can be used in u.

We recall the root facts with some detail, also to specify the realization
used in the application. Take the space with basis α_s and symmetric form

    (α_s,α_s) = 1,      (α_s,α_t) = −b_st/2      (s ≠ t).

For finite m_st use b_st = 2 cos(π/m_st). For infinite m_st one can
use any b_st ≥ 2. Use b_st = 2 in the proof of (1), so σ acts on the
representation by permuting the basis. A simple reflection s changes
only coordinate s, to −v_s + Σ_{t≠s} b_st v_t. All vectors have finite
support. The reflections preserve the form and satisfy the defining
relations by restriction to the two-dimensional spans for finite m_st
and their orthogonal complements.

A root w α_s is positive (nonnegative coordinates) when ℓ(ws)>ℓ(w)
and negative when ℓ(ws)<ℓ(w). Here and below the zero vector is not
a root. One quick proof for these parameters is induction on ℓ(w) in
the ascent case. For w nontrivial choose a reduced ending t, necessarily
different from s, and take a longest alternating suffix u in s,t ending
in t among reduced expressions for w. Write w = v u. Then v has both
ascents, since one descent would cancel the first letter of u and the
other would extend the suffix. If m_st is finite then ℓ(u)<m_st by
the braid relation and the ascent at s. The two coefficients of u α_s
are, in some order, c_j and c_{j+1} for j = ℓ(u), where

    c_0 = 0,    c_1 = 1,    c_{i+1} = b_st c_i − c_{i−1}.

These are nonnegative by the sine formula for finite m_st and by
induction for b_st ≥ 2. Apply the inductive hypothesis to v on the
two simple roots. The descent case follows by replacing w by ws.
Lengths differ by one by parity. This also proves faithfulness, since
a nonidentity element has a descent. In particular s changes the sign
of a positive root only for α_s, by the coordinate rule and norm one.
A positive root has coordinate sum at least one, with equality only
for a simple root, since its norm squared is at most the sum of squares
of its coordinates.

We use two familiar consequences. A word is reduced precisely when its
successive prefix images of the next simple root are positive. If s is
a right descent of a reduced word, multiplying by s deletes a letter of
that expression. Indeed, follow α_s through the word from the right
until it changes sign. Just before that step the transported root is
the simple root of that letter, so conjugation by the intervening suffix
carries s to that letter. This proves the deletion, and also gives the
left-handed statement. It follows that a reduced expression for a word's
product can be obtained by deleting letters, by applying the rule at
the first nonreduced prefix.

For T ⊆ S write

    u = a x,     x = ρ_T(u) ∈ W_T,    RDes(a) ∩ T = ∅.                 (2)

Stripping right descents in T produces such a decomposition. The element
a sends every positive root supported in T to a positive root. Hence
multiplication by a on the left is length additive on W_T. Thus a
is the unique shortest member of u W_T, giving uniqueness in (2). The abstract Coxeter group on T embeds as this subgroup, since
the restricted representation on its span is faithful by the same
proof. Its length agrees with the ambient length by the root test.
All reduced expressions of x use only letters in T. Indeed an element
of W_T has no left descent outside T, by the unchanged outside
coordinates, and one strips the letters successively. For nested
T' ⊆ T, ρ_{T'} ρ_T = ρ_{T'}. Indeed the product of a with the right
T'-minimal prefix of x still sends each α_s for s in T' to a positive
root. In (2), a reduced expression for x can be obtained as
a subword of any reduced expression for u by deleting the letters of a
successively from the left using exchange.

For an edge u → t u there are just two possibilities under ρ_T.

* If t ∈ L(a), the edge collapses. Indeed t a remains right-minimal for T,
  since a α_r = α_t for r ∈ T would contradict t ∈ L(a).
* Otherwise a^{-1} α_t is positive and x^{-1} sends it to a negative root.
  Its support lies in T, since reflections in T leave all other coordinates
  fixed. It is some α_r with r ∈ T. In fact a takes the positive combination
  to the simple root α_t, and each a α_j for j ∈ T is positive. Linear
  independence and norm one force a single simple root. Thus r ∈ L(x),
  t a = a r, and the projected edge is x → r x.

Consequently projection preserves weak order, can only decrease length
differences of comparable elements, and transports surviving edge labels
injectively by the rule α_t ↦ a^{-1} α_t. We also use left projections
by inversion.

Write ⋆ for the Demazure product. The operation u ↦ u ⋆ s appends s on
an ascent and fixes u on a descent. It takes an edge u → t u either to
an edge with the same label or to a point. Indeed if both endpoints
agree about the ascent this is immediate. The only other case has s a
descent at u and an ascent at t u, so u α_s = −α_t and t u = u s.
In this case the edge collapses. In particular all old left descents of u
remain left descents of u ⋆ s, even in the collapsing case.

These rules also give associativity without any finiteness assumption.
The left ascent-append operations commute with the right ones. When
both sides ascend at u they still ascend after the other multiplication
unless t u = u s, in which case both orders give that common element.
If one side is a descent it remains one under the other operation.
Therefore reading a reduced expression for v from u on the right is
independent of the expression, by first constructing u from 1 by left
operations. Moving left operations past right ones also proves
associativity, and inversion interchanges the orders. In (2), for a word V
on T, the same rule gives

    u ⋆ V = a (x ⋆ V)                                                  (3)

with an ordinary length-additive product on the right. We use ⋆ with a
word to mean successive Demazure multiplications.

## 3. Finite state spaces at the cuts

At the cut just before R_i let P_i consist of all letters in earlier
blocks, F_i of all letters in R_i and later blocks, and J_i = P_i ∩ F_i.
Thus P_i increases and F_i decreases with i. All three sets at i are
the σ^i-translates of their values at 0.

The letters in an infinite σ-orbit can be indexed by consecutive integers
so that σ acts by +1. On this orbit P_0 is bounded above and F_0 is bounded
below. Therefore J_0 is finite, and the letters of J_0 on infinite orbits
occur only finitely many times in the past. There are just finitely many
orbits meeting R.

Let X_i consist of ρ_{F_i}(u) for products u of finite subwords of
the past. It lies in W_{J_i} by the subword description of (2). It is
finite even if W_{J_i} is infinite. Indeed a reduced expression for any
such state can be found as a subword of the past using only J_i. There is a uniform
bound on the total number of letters from infinite orbits in it. Between
these, reduced strings from finite orbits have bounded length by the
hypothesis of the theorem. The states form a lower set in suffix order.
If t ∈ L(u) for u ∈ X_i, delete a letter from such a reduced subword
for u to obtain t u. Its product belongs to W_{F_i}, so projecting it
again gives t u. In particular the entire interval below u is available.

We process one block starting in X_i, project by ρ_{F_{i+1}} at the end
and identify the next state space by σ^{-1} when taking a one-block
return at i=0. Every subword choice lands in X_{i+1} before that
identification. This follows by appending the subword to the representative
in the past and using (2), (3) and nested projection. Throughout the block,
all right ascent tests can be performed after the initial projection, since
all letters are in F_i. No information needed for any later ascent is lost.
The backward scan works in the reversed word with σ^{-1}, exchanging
past and future.

## 4. A trace with cancellation

Work over ℤ[z]. Attach to each state u one basis vector for each
subset I of L(u), in degree |I|. Think of these as exterior monomials
in the left descents, with the empty monomial included. Choose an
ordering to orient the monomials. A partial injection of descent labels
acts by exterior transport. It kills a monomial if any of its labels is lost,
and otherwise sends it to the transported monomial with the sign of the
reordering. This rule respects composition. On projection (2) use the
partial injection just proved, and on relabelling use the permutation
of labels. Neither operation carries a scalar weight.

At a letter s define G_s by

    u ↦ u ⋆ s,     scalar (−z)^{ℓ(u ⋆ s)−ℓ(u)},

carrying every marked left descent unchanged. In particular if s is a
right descent then G_s is the identity at u. We are *defining* transport
at a Demazure step, including this last case. The only place we erase
labels is a parabolic projection. Put B_s = 1 − G_s. Thus B_s vanishes
on a right descent, and on an ascent it gives

    (u,I) ↦ (u,I) + z (u s,I).                                        (4)

Use the B's in reading order on R_0, then project and relabel as above.
For intermediate states one may use the free module on all marked
elements of W. Each input has only finitely many outputs.
This gives an endomorphism of the finite graded space at the cut. Take
the alternating sum of its traces by degree.

For a deterministic term in a product expansion, a state u fixed by
the unmarked return contributes its scalar times

    det(1 − T_u),                                                      (5)

where T_u is the partial injection on L(u) over the return, with a lost
label sent to zero. This is the exterior trace identity, or directly
inclusion–exclusion over cycles of the partial injection. Thus (5) is 1
if no cycle survives and 0 if any cycle survives. Nonfixed states make
no contribution.

Here are the two expansions we will use.

* In (4) prescribe at every letter a skip or a choice, with both requiring
  an ascent. This is a partial deterministic return.
* In B_s = 1 − G_s prescribe at every letter either the identity or G_s.
  This deterministic return is total. There is a global sign (−1)^h if
  h letters use G_s.

For either return f on unmarked states, the domain is downward closed
among states, and f is order preserving and does not increase length
differences between comparable states. These facts hold stepwise by
Section 2, including for a prescribed choice on its ascent domain.

If there is a fixed state, iterates from the identity exist indefinitely
and increase weakly, bounded by that state. Conversely if the iterates
exist indefinitely, finiteness gives a fixed state x by stabilization.
This x lies below every fixed state of every positive power of f, by
comparison with the iterates along multiples of that power.

**Cancellation of larger states.** For any fixed u > x take t in L(u)
such that t u ≥ x, using a saturated chain down to x. The distance
ℓ(u)−ℓ(x) cannot decrease at any intermediate step because it returns to
its initial value. Thus every edge on this chain remains an edge, and
the one at the top is transported exactly by the marked rule. Even at a
Demazure step the exceptional collapse in Section 2 is impossible on this
chain. The same holds on every iterate. This gives a never-lost mark in a
finite set and hence a cycle. All larger states cancel by (5).

**The first expansion counts masks.** At its least fixed state x no mark
can survive on a cycle. Otherwise the downward edge x → t x for such a
mark would itself follow the same choices through some number of blocks
and return to itself. Indeed the ascents at its upper endpoint are also
ascents at the lower endpoint, and the projection rule is precisely the
edge rule. This contradicts minimality for powers. The lower endpoint
is an available state by the lower-set property in Section 3.

A mask permits all iterates from 1 exactly when it is forward valid.
Those iterates check every prefix starting at a block boundary, and
translation checks every starting block. An interval starting inside
a block passes because its tested word is a suffix of the corresponding
tested word from the boundary. Thus the alternating trace is exactly
the left side of (1), with weight z per choice.

**The second expansion.** For a chosen subword V of R_0 let v be its
Demazure product. Let x be the least fixed state for its total return.
Factor

    x ⋆ v = a σ(x),        a right-minimal for F_1.                     (6)

All products written by juxtaposition in parabolic factorizations are
ordinary and length additive. Every G step keeps the old marks, so on
L(x) the mark return is the partial injection

    α_t ↦ σ^{-1} a^{-1} α_t                                           (7)

when a^{-1} α_t is positive, undefined otherwise. In the positive case
it is simple before and after relabelling by Section 2. By cancellation,
the entire term has value

    (−1)^|V| (−z)^ℓ(a)  if (7) has no cycle, and 0 otherwise.           (8)

Here |V| is the number of chosen positions in this second expansion,
whether or not the word V is reduced. The exponent counts the ascents
in computing x ⋆ V, since ℓ(σ(x)) = ℓ(x). A cycle at the least state is
possible now because a Demazure step at a descent keeps its marks even
if it collapses the corresponding downward edge.

## 5. Matching the Demazure terms under reversal

Use the same subword V, read backwards, for the second expansion of
the backward trace. Let y be the least backward state at cut 0 (it is
stored in backward reading order). At cut 1 the incoming backward state
is σ(y). We are free to use cut 1 for the backward return, since
translation bijects the states and labelled steps at successive cuts. Inverting the backward factorization gives

    v ⋆ σ(y)^{-1} = y^{-1} b,       b left-minimal for P_0.              (9)

The backward mark map goes from L(σ(y)) to L(y) by α_r ↦ b α_r when
it survives, with starting and ending cuts identified by σ. Indeed before
inversion the parabolic prefix in (9) is b^{-1}.

Set c = x ⋆ y^{-1} ∈ W_{J_0}. Evaluate x ⋆ v ⋆ σ(y)^{-1} in two ways.
By (3) and its left counterpart,

    a σ(c) = c b,                                                      (10)

both sides length additive. Here σ(y)^{-1} lies in W_{F_1}, and x lies
in W_{P_0}. In particular ℓ(a)=ℓ(b), so it remains to compare the two
cycle tests in (8).

Write a_i,b_i,c_i,x_i,y_i,v_i for the images under σ^i. On roots we
write “< 0” for a negative root. Suppose that the
forward map (7) has a cycle. It gives t_i ∈ L(x_i) for all integers i with

    a_i^{-1} α_{t_i} = α_{t_{i+1}},

periodic after relabelling, meaning t_{i+d} = σ^d(t_i) for some d>0.
Since x_i is a reduced prefix of c_i, the roots

    β_i = −c_i^{-1} α_{t_i}

are positive and supported on J_i. Equation (10) gives

    b_i^{-1} β_i = β_{i+1}.                                            (11)

Now b_i^{-1} sends each simple root of P_i to a positive root, by (9).
Thus coordinate sums in (11) are nondecreasing. They are periodic,
so they are constant. By the norm-one observation in Section 2, **every
simple root in the support of β_i goes to a simple root**. Independence
and (11) show that these maps biject the supports.

Choose r_0 in the support of β_0 with c_0 α_{r_0} negative. Such a
choice exists since c_0 β_0 = −α_{t_0}. Transport this choice in both
directions by the bijections, so

    b_i^{-1} α_{r_i} = α_{r_{i+1}}.                                    (12)

The sequence is periodic after relabelling, possibly with a larger
period, since a full cycle acts by a permutation of a finite support.
Also c_i α_{r_i} stays negative. Indeed (10) gives

    c_i α_{r_i} = a_i c_{i+1} α_{r_{i+1}},

and a_i preserves the sign of roots supported on J_{i+1} ⊆ F_{i+1}.

We must still show that r_i belongs to L(y_i), since up to this point
we only know it is a right descent of c_i. This is where the **least**
states in (6) and (9) enter. Fix i, and take m sufficiently large.
The Demazure product U of the chosen blocks from i−m through i−1,
started at 1, has ρ_{F_i}(U)=x_i by stabilization. Write U=p x_i.
Then

    U ⋆ y_i^{-1} = p c_i = y_{i−m}^{−1} b_{i−m} ... b_{i−1}.            (13)

The first equality uses right minimality of p for F_i. For the second,
iterate (9) from the right. If U' is the product of the earlier blocks
when processing block j, both U' and y_j^{-1} lie in W_{P_j}. Hence
U' ⋆ (y_j^{-1} b_j) = (U' ⋆ y_j^{-1}) b_j. Repeating this factors
off the b's from right to left. The products displayed are length additive.
Since c_i α_{r_i} is negative and supported in F_i, p c_i α_{r_i}
is negative. Applying the other side of (13) to this simple root and
using (12) gives

    y_{i−m}^{−1} α_{r_{i−m}} < 0.

Take m a sufficiently large multiple of the relabelled period of the
r's. This gives r_i ∈ L(y_i), as required. Now (12) read backwards
is precisely a surviving cycle of the backward mark map. Repeating
the implication on the reversed word gives the converse.

Thus (8) agrees for each subset of positions in the two Demazure
expansions. Summing and applying the first expansion on each side
proves (1).

## 6. Checks on the scope of the argument

* With no repeated labels across a cut, J_0 is empty and the term in
  (8) is (−1)^|V| (−z)^ℓ(v). This gives the usual finite-word
  calculation by expanding in Demazure products.
* If all labels are fixed and W is finite, no nonempty mask gives an
  indefinitely growing reduced word. For example with R=s, taking V=s
  gives x=s, a=1 and a fixed descent s. Its contribution in (8) is
  zero. Omitting the cycle test would already be wrong here.
* If R is on a fixed alphabet generating an infinite Coxeter group, the
  finiteness argument in Section 3 need not apply. The theorem is about
  finite parabolic subgroups on the finite-orbit letters, with possibly
  infinitely many moving letters. It does not assert the unrestricted
  finite-rank 0-Hecke character conjecture.

The question of counting periodic greedy choices comes from the
[full-cover sorting argument](2026-07-25-182310-full-cover-local-sorting-and-faithful-one-wall-theorem.md).
The [earlier exterior correction](2026-07-29-090036-cyclic-exterior-reduction-correction.md)
explains why ordinary exterior powers of the one-letter sum would not
serve. Here (4) and the second expansion are both identities of the
marked operators before taking any trace. The only exterior identity
used is (5) on a deterministic term.

## Canonical implications

This proves [op-invariance:30](../CLAIMS.md#30-periodic-coxeter-sorting)
and supplies the reversal step of the
[Artin-algebra application](2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md). The finite state spaces use
parabolic suffixes of actual elements. The claim is independent of the
older cyclic signed-exterior character problem in op-invariance:19.
