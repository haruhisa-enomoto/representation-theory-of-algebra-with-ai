# Keeping a specified label when two choices are free

Date: 2026-12-28T23:17:26+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use [the AR hypotheses](../CLAIMS.md#114-equidistribution-with-full-hull-under-ar-duality)
over a local Artinian base with maximal ideal m and residue field k.
Put κ = max(ℵ₀,|k|), Z=Q(0), Z′=S(0), r=|ind Z| finite.
Call a finite closed family one-sided if its hull is not
functorially finite.

Start at a one-sided deflation-closed family T of size r+2.
Use the [two-vertex notation](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#2-two-surviving-vertices)
after [central reduction](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#5-passing-through-the-central-radical).
Thus a,b are the two surviving objects and also their representable
projectives over the basic algebra A of T/[Z] reduced modulo m.
The sincere test module W over A is the m-socle of
D Hom(p,−) restricted to T for p projective deflating onto a
generator of T. Only the simple at a occurs in its socle.
Use dimensions over k on projective evaluations and let

    s/t = max {dim N(b)/dim N(a) : 0 ≠ N ⊆ W},       gcd(s,t)=1.

Consider the following extra hypothesis.

    Some maximizing N has N(b) rad End_A(b) = 0.                   (1)

It holds in particular when End_A(b) is a division algebra.

**Result.** Under (1) there are κ distinct labels outside Z′
whose arbitrary subsets together with Z′ are inflation-closed,
even when one also adjoins the first term L_b of

    L_b → b → z_b,

for a minimal left Z-approximation b→z_b. In the exact case L_b=b.
The number of one-sided deflation inputs satisfying (1) is at most
the total inflation count at r+2. The dual statement holds. In
particular the totals agree at r+2 without any cardinality bound if
all one-sided inputs on the two sides satisfy their respective (1).
For this last conclusion it suffices that (1) hold on the larger
side of any proposed discrepancy.

## Splitting with an extra shift

Work first over k. In the category D of two-term projective
complexes with injective evaluation on W, the
[two-vertex result](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#6-consequences-for-counting)
gives κ indecomposables fᵢ with splitting on all sums, of classes
positive multiples of θ = t[b]−s[a]. Their minimal representatives
have only a in the source and b in the target. The construction
gives the following stronger property. Every triangle of two-term
projective complexes with middle a sum of the fᵢ and **both end
classes proportional to θ** splits, even without an injectivity
assumption at the ends. Indeed as soon as proportionality holds
the last two paragraphs of
[the field descent](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#4-separability-and-splitting)
give acyclicity at the ends on all the finite semistable tests
and split the triangle.

We claim that all triangles in D with middle a sum of fᵢ and
B=b[1] also split. Write their ends as g,h and use radical
representatives throughout. The degree-zero term of a radical
complex x in D has only b-summands by the socle of W. Write
its terms as

    a^u ⊕ b^v → b^w.

Then w ≤ tu/s. In fact the b-to-b block is radical and vanishes
on N(b) in (1). Injectivity on N gives w dim N(b) ≤ u dim N(a).

Represent the triangle by a block upper triangular differential
with g,h on the diagonal. This follows by representing its
connecting map by a map from the source of h to the target of g.
In passing to the minimal middle no a can cancel. Thus u_g+u_h
equals the u for the middle, while w_g+w_h is at least its w.
The middle has equality w=tu/s. Consequently equality holds
for both ends and there are no cancellations.

By isomorphism with the specified minimal middle, there are
v_g+v_h split source columns of type b killed by the differential.
Project them onto the source of h. Their matrix on the b-summands
has full row rank modulo the radical, since the other columns of
the isomorphism have type a. Choose v_h columns inducing an
isomorphism onto those b-summands. In h they therefore split off
a zero differential with source b^v_h. In the triangle itself
their lifts to the middle split off the identity from B^v_h to
B^v_h. One may see this directly on the degreewise split sequence
of complexes by projecting h onto that summand and taking the kernel
of the composite projection from the middle.

Now h has no b in its source. In the remaining triangular
differential delete the b^v_g from the source of g, obtaining a
triangle g′ → f′ → h. The middle f′ is isomorphic to the original
sum of fᵢ alone. Indeed compose its inclusion in the remaining
middle with an identification of that middle with the sum of the
fᵢ and B^v_g, then project off B^v_g. On degree zero this is
invertible, and on degree minus one it is the a-to-a block of
an isomorphism, again invertible by reduction modulo the radical.
Both end classes now have the required proportionality to θ.
Hence f′→h has a section. It gives a section from h into the
remaining middle too. This proves the splitting claim.

## Returning to the category and counting

The claim lifts over the central radical by the same
[subsum argument](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#5-passing-through-the-central-radical)
as for the original family. Apply the
[minimal lift construction](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#1-lifting-a-family-from-the-homotopy-category)
to this augmented family. The shift B gives precisely L_b.
The construction proves indecomposability of L_b even if it
belongs to Z′. The diagonal argument leaves κ distinct other
labels Lᵢ outside Z′, discarding also any repetition of L_b.
The closure assertion follows for each subset with or without L_b.

Let μ be the total inflation count at r+2. If even one T as above
exists, μ≥κ by taking two distinct Lᵢ. The set of all labels in
those μ families has cardinal at most μ. It contains every Lᵢ
and every L_b outside Z′ above. Thus there are at most μ choices
of L_b, including the finite exceptions in Z′. Each b is the
middle of an extension of z_b in Z by L_b. There are countably
many choices at most for z_b and at most κ extensions for fixed
ends by AR duality. Hence at most μ choices of b occur. Likewise
the conflation for any Lᵢ has middle a positive sum of copies of a
and last term in add(b,Z). Counting the same way bounds the
possible a by μ. This proves the claimed bound on T.

## Canonical implications

The functorially finite hulls match by claim 114. A strict
discrepancy with the deflation side larger therefore requires a
one-sided input there for which **every** maximizing submodule
has nonzero radical action at b, as well as a one-choice count
greater than κ by claim 119. The analogous constraint holds on
the opposite side. Over a general Artinian base one may apply
the sufficient criteria factor by factor before convolving.
