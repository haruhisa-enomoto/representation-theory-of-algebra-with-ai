# Whether the bounded derived category admits a duality is undecidable

Date: 2027-01-01T09:36:02+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Over every field the following questions are undecidable
for connected split basic finite-dimensional algebras,
even with a fixed number of simples and bounded Loewy length.

* Is A derived equivalent to Aᵒᵖ?
* Does Dᵇ(mod A) admit a k-linear triangle anti-equivalence
  to itself? Does it admit a duality squaring coherently
  to the identity?
* Is A derived equivalent to some algebra admitting an
  anti-involution?

These problems have identical answers on our input
sequence. All positive instances are derived equivalent
to a **single fixed** algebra with an explicit
anti-involution. The questions about self-duality
also work for perfect complexes, using dualization
into the regular module on perfects.

## 1. Joining two copies

Use [the additional objects fixing the regular algebra](2027-01-01-093253-all-tilting-distances-and-derived-automorphisms-along-a-syzygy-orbit.md),
including the conventions on modules, for two
Gorenstein-projectives M,N over the same R. Take the
projective category defining B(M) and the **opposite**
of that defining B(N), with added objects written
t_i and u_i respectively. Call their old parts
positive and negative. Between the two parts allow
only

    Hom(t_i,u_i)=k,

one line for each i, killed on either side by all
radical maps. This rule is associative since radical
maps compose into the radical. Write Δ(M,N) for
the endomorphism algebra of the combined basic generator.
It is connected, is split basic, has twice the simple
count of one part and has the same uniform Loewy
bound after allowing the new arrows. By construction

    Δ(M,N)ᵒᵖ ≅ Δ(N,M),

and for equal modules this is an actual anti-involution
by interchanging the two copies and preserving the
chosen generators of the joining lines.

## 2. Derived equivalence remembers the ordered pair of orbits

The assertion is that

    Δ(M,N) ≃_der Δ(M′,N′)

if and only if the first entries are on one syzygy
orbit and the second entries are on one syzygy orbit.
For sufficiency perform the one-step tilting changes
of the cited note on the first side and their opposites
on the second. In passing to opposite complexes reverse
degrees with the usual differential signs. The additional
objects remain unchanged, and the only new Hom complexes
involving both sides are the joining lines in degree zero.
They remain annihilated by all radical maps. Indeed
nontrivial composites through the changed complexes
are excluded by their having only old terms. This
proves the endomorphism and tilting assertions.

For necessity use the equivalence from the primed
side to the unprimed side. Repeat §2 of that note.
Projection at any one added object is still a functor.
Its radical still kills all maps involving another
indecomposable. This puts all occurrences of that
object in one degree. None occur in images of the
regular R on either side by the dimension bound on
its indecomposable summands. None occur in the image
of M′ since the cycles supported on these occurrences
annihilate all maps from the positive regular. On N′
use maps **to** the negative regular, the same faithful
test in the opposite category. Thus old categories
correspond by applying this in both directions.

The K₀ block on added objects is unimodular. Each row
is supported in just one column, since a shared object
would give nonzero maps both ways by the radical cycles,
impossible between distinct added objects on the source
side. Hence it is a signed permutation with exactly one
term realizing each nonzero entry. The dimensions of
the respective radicals cannot decrease from a term
to the source object, by the same injection of cycles.
They must therefore match in this permutation. The
only remaining possibilities are exchanges within
pairs t_i,u_i.

An exchange is impossible. The image of t_i would
then involve u_i and possibly old negative terms
only, since any positive old terms would split off
as a separate complex. Likewise the image of u_i
could involve only t_i and positive old terms.
There are no maps from the former to the latter
in any degree, contradicting the joining line.

Now the image of t_i is left orthogonal to all old
terms and t_i by itself is left orthogonal to them.
Its single t_i term is a subcomplex, so its old
quotient is zero. Dually the image of u_i is a shift
of u_i. All shifts agree by the connecting lines.
Normalize to zero. Maps **into** t_i recover the
positive regular by Yoneda on the old category and
maps **from** u_i recover the negative regular.
The same lines within each copy fix the twists as
in §3 of the cited note. The image of M′ is in the
positive old part by indecomposability and its maps
from the positive regular. Likewise N′ goes to the
negative part. This also holds in reverse. Thus we
obtain equivalences of the individual perfect parts
and the claimed necessity follows from the cited
classification, on taking opposites for the second
part.

## 3. Consequences

Use [a fixed undecidable syzygy orbit](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md)
and keep N fixed as its representative. Then Δ(M,N)
is derived equivalent to its opposite exactly for M
in that orbit, in which case it is derived equivalent
to Δ(N,N). An anti-involution gives a duality on the
bounded derived category by vector-space duality
with action twisted back, and on perfect complexes
by regular duality with action twisted back. Transport
these dualities through an equivalence, including the
biduality constraint. Conversely any triangle
anti-equivalence to itself gives equivalence to the
opposite algebra by composing with the corresponding
ordinary duality to that opposite. This proves all
the assertions, with the same prime-field tables and
extension convention as in the orbit construction.
