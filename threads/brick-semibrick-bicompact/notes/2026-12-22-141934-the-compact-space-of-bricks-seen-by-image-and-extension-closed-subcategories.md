# The compact space of bricks seen by image- and extension-closed subcategories

Date: 2026-12-22T14:19:34+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field. For every finite
brick B record, for every torsion class b and every torsion-free
class a^⊥ in mod A, the two bits

    B∈b,                 B∈a^⊥.

Write X for the closure of these points in the product of
two-point discrete spaces. It is compact Hausdorff. This
also records membership in all IE-closed subcategories
(subcategories closed under images and extensions), since
they are exactly

    H(a,b)=b∩a^⊥,                a,b∈tors A                       (1)

by [Enomoto–Sakai, source lines 442–453](https://arxiv.org/abs/2208.13937v1).
The endpoints in (1) need not be comparable. See also their
lines 1945–1949 for the distinction from torsion hearts.

Finite bricks give distinct isolated points. Indeed membership
in both tors B and torf B cuts out exactly Filt B, by the
intersection formula there applied to the wide category Filt B.
Its only brick is B. Write ∂X for the remaining compact subspace.
Order X by inclusion of its true membership tests. Equivalently
use all IE tests. This order has closed graph.

## A characterization

The following are equivalent.

1. A is E-finite.
2. X is first countable.
3. X is sequentially compact.
4. Every sequence of distinct finite bricks has a subsequence
   on which membership in **each** IE-closed subcategory
   eventually stabilizes.
5. On a subsequence as in 4 each IE-closed subcategory cuts
   out an interval of indices together with at most 2n−2
   extra indices, where n is the number of ordinary simple
   types. The interval may be empty or a tail.

In 5 quantify over all such sequences, taking n≥1, with
the zero algebra covered by vacuity. The test list (1) is taken in full regardless of its cardinality.

Suppose henceforth that A is E-finite. Let 𝔐 be the maximal
intervals I=[u_I,s_I] of tors A avoiding functorially finite
points. Write W_I=s_I∩u_I^⊥ and F(t)={I∈𝔐:t∈I}.

## The boundary and the two directions

For p∈X define

    t(p)=⋂{b : b true at p},         s(p)=⋁{a : a^⊥ true at p}.

On finite bricks this is (tors B,{}^⊥B). On ∂X we always have
t(p)⊆s(p) and [t(p),s(p)] has no functorially finite point.
The map to the pair is continuous for the ordinary membership
topology on tors A. Each fiber has cardinal at most

    2^{|F(t)|+|F(s)|}.

Over each maximal interval (u_I,s_I) there are precisely two
maximal points I⁺, I⁻, with truth table

| point | b | a^⊥ |
| --- | --- | --- |
| I⁺ | u_I⊆b | a⊆s_I and u_I⊈a |
| I⁻ | u_I⊆b and b⊈s_I | a⊆s_I |

These are respectively limits of growing simultaneous positive
and negative labels at I. They are exactly the **maximal**
points of the boundary for inclusion of tests. Every p∈∂X is
below at least one, and at most 2⌊n/3⌋, of these maximal points.
More precisely, take all I containing [t(p),s(p)]. For each such I,

    p≤I⁺   iff   u_I^⊥ is false at p,
    p≤I⁻   iff   s_I is false at p.                               (2)

At least one of the two comparisons holds for **each** I.
No other signed points are above p. A maximal point here
describes the sets containing a tail of the corresponding
sequence of bricks. It need not belong to a prescribed closed
subset in the product topology containing p.

## Topological proof

Take the finite brick set as a dense subset of X. On X a
torsion-class test remains increasing in the class, and testing
an intersection of finitely many classes is the conjunction of
their tests. Dually for the free side. Therefore truth of the
test for any cocompact c∈tors A is equivalent to t(p)⊆c,
and that of c^⊥ for any compact c to c⊆s(p). Here compact
and cocompact are both equivalent to functorial finiteness.

The maps t,s are continuous. For s use the tests (tors M)^⊥
for finite M, since tors M is compact. For t, one can read
t(p)^⊥ by the tests {}^⊥M, which are cocompact, and then
pass to the torsion side. The two membership topologies agree
since membership of each M on the free side is clopen on the
torsion side by comparison with {}^⊥M and dually. These
topologies have countable bases: the brick tests suffice
by brick filtrations and compactness, with only finitely many
bricks of each length.

At a fixed pair (t,s) all other tests are determined by the
additional bits

    s_I for I∈F(t),               u_I^⊥ for I∈F(s).             (3)

Indeed for a torsion class b containing t use its finite
[canonical meet](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md).
Its finite-brick factors are cocompact. Each other factor is
s_I. If t∉I there exists a functorially finite c in [t,s_I].
Otherwise by [interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md)
this interval is contained in a maximal such interval, necessarily
I by F(s_I)={I} from the [component theorem](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md).
Hence this factor is automatically true. The remaining factors
are tested by (3). The free case is dual. Both lists in (3)
are finite by the component theorem.

This proves the fiber bound. Each p is cut out by countably
many clopen tests, using those for the pair and (3). Their
finite intersections form a neighborhood basis by compactness.
This gives 1⇒2, then 2⇒3⇒4. For 4⇒1 take in E-infinite type
a countably infinite semibrick by Claim 9. Any subset of it
is cut out by the torsion class it generates, by orthogonality.
No subsequence can work.

## A uniform form of extraction

For 1⇒5 use join and meet breadth n by Claim 196. On any
increasing (n+1)-tuple of indices mark a position whose brick
belongs to the torsion class of the others. Also mark such a
position for torsion-free generation. Thin by infinite Ramsey
to keep both positions fixed. If the first is r, no membership
pattern in a torsion class on the thinned sequence can have a
zero with r−1 earlier and n+1−r later ones. For a finite set
of ones, delete the first r−1 and last n+1−r, as available.
What remains is an interval, since no gaps can occur there.
For infinitely many ones, deleting the first r−1 gives a tail.
Dually obtain an interval and at most n−1 exceptions on the
other side. Intersecting proves 5 and 5 implies 4.

## Proof of the boundary description

Take a sequence of distinct bricks tending to p∈∂X by first
countability. The modules X with Hom(X,B_i) eventually zero
are exactly s(p), by testing (tors X)^⊥. Dually the eventual
zero output list is t(p)^⊥. Thus t(p)⊆s(p) by
[the two-list extraction argument](2026-12-22-030824-finite-hom-conditions-on-bricks-and-completion-of-semibricks.md#a-compactness-argument-using-finite-bricks).
Briefly a shortest nonzero Q in t(p)∩s(p)^⊥ would be a brick.
Its proper quotients lie in s(p), its proper subobjects in
t(p)^⊥. Nonzero maps Q→B_i and B_i→Q exist on a tail and
are respectively monic and epic, by finite brick filtrations
of the bounded proper sections in the respective classes.
This contradicts brickness of B_i. A functorially finite c
in [t(p),s(p)] would make both c and c^⊥ true, impossible.

Fix I=[u,s]∈𝔐. Use simultaneous negatives N of growing
dimension at I as in [the directional theorem](2026-12-22-134258-a-directional-brauer-thrall-theorem-for-every-torsion-interval.md).
They belong to s^⊥ and have all proper quotients in u.
Their input Hom from any fixed module outside s eventually
does not vanish. Dually their output Hom to any fixed module
outside u^⊥ eventually does not vanish. These are the finite
estimates at I. Thus a^⊥ is eventually true exactly for a⊆s.
Membership in b is impossible for b⊆s, and eventually false
if u⊈b by testing an object of b^⊥ outside u^⊥. If u⊆b
and b⊈s there is a functorially finite c in [u,b] by the
same interpolation using F(u)={I}. All sufficiently long N
belong to c by the finite cogenerator of c^⊥⊆u^⊥. This gives
I⁻ and the opposite proof gives I⁺. Their pairs are (u,s)
by the fixed finite input and output tests.

Now for p∈∂X and I containing [t(p),s(p)] every b true at p
contains u and every a^⊥ true at p has a⊆s. The table gives
(2) since truth is monotone. Both tests s and u^⊥ cannot be
true at p. Otherwise the approximating bricks eventually lie
in W_I. This wide category has two finite Hom tests defining
it and defining Ind W_I on all modules, by
[the wide support theorem](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md).
The input test would belong to s(p)⊆s and the output test
to t(p)^⊥⊆u^⊥. So the entire nonzero common core D(I) would
belong to Ind W_I, whereas their intersection is zero by
that same theorem. Conversely if p is below a signed point
its pair interval is contained in I by taking meets and joins.

Finally, if a point is above I⁺ or I⁻ in the boundary,
its interval contains I, hence equals I. The only unknown
bits are s and u^⊥ by (3). They cannot both hold, and each
signed point already has one. Thus the signed points are
maximal. The bound on the number of maximal
points above p follows from |F(t(p))|≤⌊n/3⌋ by Claim 196.

Over (u,s) the only other possibility is a third, nonmaximal
point with both bits false. This occurs exactly if the finite
bricks outside s and outside u^⊥ simultaneously admit sequences
with pairs tending to (u,s), by compactness and continuity.
It would lie below both I⁺ and I⁻. We do not assume that such
a point exists or rule it out.
