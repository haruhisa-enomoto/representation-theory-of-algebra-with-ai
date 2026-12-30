# Orthogonal lists and the shortest successor preserving a list

Date: 2026-12-29T12:47:02+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Correction (2026-12-29T14:07:51+09:00, brick subagent).
The full endpoint lists may have extra labels below members of the
initial antichain. The monomorphism and epimorphism tests below
replace the earlier assertion about the full lists. The descriptions
of their maximal elements and the generation formulas remain valid.

Use the algebraically closed [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
of rank n, strict torsion pair (t,f), and separator θ. Work in ordinary
finite left modules. Write |X| for dimension and p(X)=|θ[X]| for either
sign. A negative N lies in f and all its proper quotients belong to t.
A positive P lies in t and all its proper submodules belong to f.
Both labels are nonzero. Order the negatives by embeddings, and order
the positives by putting P below P′ when P′ surjects onto P.

Use the [oriented equal-class test](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md)
for 𝒦, including independence and simultaneous stability of semibricks
in 𝒦. The class contains t and every sufficiently long negative label.
We use that both lists have arbitrarily long members, p tends uniformly
to zero on long labels, and a fixed negative maps to every sufficiently
long label while a fixed positive receives a map from every sufficiently
long label, by the [linear estimates](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md).
In particular any finite f-object of sufficiently small p belongs to 𝒦,
by its filtration by negatives. All initial lists below have sufficiently
long members. There are opposite orthogonal pairs with arbitrarily large
lengths by the [finite cutoff argument](2026-12-20-053415-opposite-labels-with-large-spaces-and-zero-mixed-products.md).

## Two finite orders

For a finite nonempty positive antichain 𝒫 put

    d = t ∩ {}^⊥𝒫.

The negative labels at d are the members of 𝒫 together with
those negatives N at t for which every nonzero map N→P to a
member of 𝒫 is monic. In particular the extra labels with such
a nonzero map lie strictly below a member of 𝒫 in the embedding
order. Here and below orthogonality of a negative N to 𝒫 means
Hom(N,P)=0 for every P in 𝒫. The reverse maps are always zero.

Indeed if a negative at d has a nonzero f-quotient that quotient
must be the whole module. It is then negative at t. Its proper
quotients lie in d, which gives the stated monomorphism test.
Conversely for a negative at t this test says that all its proper
quotients have no maps to 𝒫 and hence lie in d. A negative at d
belonging to t must map onto a member of 𝒫 since it is outside d,
and hence equals this member up to isomorphism. Every proper
quotient of a member of 𝒫 lies in d by brickness and the
antichain condition.

The negative labels at t orthogonal to 𝒫 form a finite order.
Indeed the fixed-label bounds make all their lengths bounded
above, and for sufficiently long initial lists the dual bounds
also force all these labels to be long, hence in 𝒦. Use bounded
brick finiteness there. Write 𝒩(𝒫) for all maximal elements
of this order. The maximal negative labels at d are precisely

    𝒫 ∪ 𝒩(𝒫).

Indeed no member of 𝒫 embeds in a negative at t, and a negative
orthogonal to 𝒫 cannot embed in one of the extra labels above,
by composition of embeddings.

Dually for a nonempty negative antichain 𝒩 put g=t∨tors 𝒩,
where tors denotes torsion generation. The positive labels at g
are the members of 𝒩 together with those positives P at t for
which every nonzero map N→P from a member of 𝒩 is epic.
Write 𝒫(𝒩) for the maximal elements of the finite order of
positives at t orthogonal to 𝒩. The maximal positive labels at g
are precisely 𝒩∪𝒫(𝒩). For long initial lists the members of
both maximal lists are long.

These lists generate the two ends. More precisely,

    d = {}^⊥(𝒫 ∪ 𝒩(𝒫)),            g = tors(𝒩 ∪ 𝒫(𝒩)).

Every object outside d has a negative quotient for d, and every such
negative embeds in a maximal one. Dualize for g. Both ends are
functorially finite by the oriented test.

## Simultaneous maximality is impossible

Suppose the nonempty lists satisfy 𝒩=𝒩(𝒫) and 𝒫=𝒫(𝒩).
Then S=𝒩∪𝒫 is a semibrick, d={}^⊥S and g=tors S. In this situation

    g ∩ d^⊥ = Filt S.

For the nontrivial inclusion take a nonzero object X in the intersection.
It receives a nonzero map from some member Sᵢ, necessarily monic because
every proper quotient of Sᵢ belongs to d. If X/Sᵢ has a nonzero
d-subobject its preimage Y lies in d^⊥ and must admit a nonzero map
to some member of S. Such a map cannot kill Sᵢ, so it splits that
inclusion, impossible. Hence X/Sᵢ lies in the intersection and one
concludes by induction.

All sufficiently long positives map onto a member of 𝒫. They belong
to g and lie in d^⊥ since a nonzero map from d to a positive is epic.
All sufficiently long negatives contain a member of 𝒩. The cokernel
lies in t, so these negatives belong to g and are automatically in
d^⊥. Thus S filters a tail of both lists. The [tail lattice theorem](2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md)
forces at least n members. Independence and simultaneous stability
would make their common weight zero and all of them ordinary simples,
a contradiction.

This extends the [rank-three alternating argument](2026-11-18-184140-embeddings-and-surjections-across-a-three-simple-nonfinite-torsion-pair.md).
For example start with any sufficiently long mixed orthogonal pair,
take all maximal compatible positives, and then take all maximal
compatible negatives. Each old negative embeds into a new one.
Maximizing positives next, each old positive is a quotient of a new
one, and so on. Each change after the initial choice is strict since
otherwise both lists would be maximal. The intervals [d,g] shrink
by inclusion. Indeed a negative receiving an embedding from an old
one lies in the old upper bound, and one uses the dual argument for
the lower bound. All lengths tend uniformly to infinity. Otherwise
a fixed member recurs on a subsequence. Each opposite list at those
steps would lie in a single finite set, so a pair of successive lists
would recur. This contradicts strict growth in the order on antichains
given by inclusion of their downward closures.

## A shortest compatible enlargement

Fix 𝒩, let 𝒫=𝒫(𝒩) be nonempty and use d,g as above. If all members
of 𝒩 were maximal among the compatible negatives, the full list 𝒩(𝒫)
would contain 𝒩. Its maximal compatible positives would still be 𝒫,
which is impossible. Thus choose N′ of least dimension among the
negative labels still orthogonal to 𝒫 containing some N∈𝒩 properly.
One may choose any such N in N′. Put q=N′/N. Then

    q is a positive label for d,
    hom(N,N′) = ext¹(q,N) = 1,     hom(N,q) ≤ 1.                 (1)

In fact q belongs to d. A nonzero proper d-subobject A of q would give
an intermediate E in f still orthogonal to 𝒫. A shortest nonzero
f-quotient of E is a negative at t. It receives N monically because
A lies in t, and strictly because a retraction would split the sequence
with nonzero quotient A. This contradicts minimality of N′. Applying
this to the torsion radical of any proper subobject proves the label
assertion.

For every nonzero map N→N′ the cokernel is in d and has the same
composition class as q. The equal-class test gives a nonzero map
to q, necessarily epic and thus an isomorphism. Every nonzero map
N′→q is epic by their opposite signs at d and their dimensions.
If hom(N,N′)≥2,
the dual [projective pencil calculation](2026-12-16-093848-pencils-of-quotients-and-joint-injectivity-across-a-wall.md#the-pencil-calculation)
would give [N]=m[q] for an integer m≥0, contrary to the opposite
signs. Now every nonsplit extension of q by N has negative θ and
thus a nonzero f-quotient. A shortest such quotient is negative at t
and orthogonal to 𝒫. It contains N strictly, since a retraction
would split this extension. By minimality the entire middle is this
negative quotient. The equal-class test makes it isomorphic to N′.
Uniqueness of the embedding up to scalar and brickness of q give
ext¹(q,N)=1.

The generating class in Ext¹(q,N) acts injectively by pullback on
Hom(N,q) because hom(N,N′)=1. Nonzero maps N→q have one common
orientation, monic or epic, since the labels have opposite signs
at d. The [mixed-products test](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md#both-radicals)
now gives the last assertion of (1). In the epic case its equal-class
test on the kernels is available since they lie in f and have
p=p(N)+p(q)<2p(N).

## An ordinary filtration with one proper quotient

Let S=𝒩∪𝒫. Every positive label X at d with |X|<|N′| is filtered
in ordinary modules by members of S followed by a single nonzero
proper quotient R of one member S₀ of S. Here R itself is a positive
label at d. In particular this applies to q in (1).

Indeed X belongs to t⊂g=tors S and receives a nonzero map from a
member Sᵢ of S. Since Sᵢ is negative at d, the map is monic or epic.
In the epic case we are done. Otherwise we show X/Sᵢ is again a
positive label at d. Suppose it has a nonzero proper d-subobject D
and let E be its preimage. Then E⊊X, so E∈d^⊥. If Sᵢ belongs to 𝒫,
then E∈t and so admits a nonzero map to some member of 𝒫. Such a
map would split the inclusion of Sᵢ, impossible. If Sᵢ belongs to
𝒩, then E has no maps to 𝒫 and so cannot belong to t. A shortest
nonzero f-quotient of E is a negative at t, orthogonal to 𝒫 and
strictly containing Sᵢ as before. This again contradicts minimality
since |E|<|N′|. This proves the assertion and induction gives the
filtration.

Equivalently there is a diagram of ordinary short exact sequences

    0 → K → E → N′ → 0,
    0 → K → S₀ → R → 0,

where E belongs to Filt S, K∈g^⊥ is nonzero and the first row is
obtained from the second by pullback along the final map N′→R.
In fact all proper subobjects of S₀ lie in g^⊥ by positivity at g.
The module E belongs to f. Its socle in Filt S consists of at most
one copy of each member of 𝒩 embedding in N′, and no other simples.
For this, Hom(Sᵢ,E) injects into Hom(Sᵢ,N′) since K∈g^⊥. For the
chosen N the embedding lifts. More generally an embedding Nᵢ→N′
lifts whenever its composite to R lifts to S₀. Without making a
choice of the filtration this gives the bound of at most one copy
of each member of 𝒩 by (1), with the chosen N present and no
positive socle. In particular E embeds in the injective envelope
of the sum of the members of 𝒩 in Filt S, a finite module by the
oriented semibrick theorem.

## The whole interval as extensions of two orthogonal subcategories

Retain 𝒩,𝒫,d,g with 𝒫=𝒫(𝒩). Write

    H = g ∩ d^⊥,     W = Filt 𝒫,
    D = H ∩ {}^⊥𝒫 ∩ 𝒫^⊥,     A = D ∩ f.

Each category is closed under images and extensions. The categories
D and W have zero Hom in both directions. Both have finitely many
bricks. For D use the finite partner property of the minimum model
and membership in g⊆𝒦. For W one can use any member of 𝒩 as
the fixed partner.

Every X∈H has a filtration, with factors allowed to vanish, from
bottom to top of the form

    W,    D,    W.                                              (2)

Indeed every nonzero map X→P for P∈𝒫 is epic since P is positive
at g. Its kernel K still belongs to g. To see this let R=K/t_g K
be the torsion-free quotient at g. If nonzero, the quotient
X/t_g K is an extension of P by R and receives a nonzero map
from a member of S=𝒩∪𝒫 since g=tors S. Such a map splits off P
since R∈g^⊥, which is impossible. Thus K∈H. Repeat this operation
until the remaining subobject Y lies in {}^⊥𝒫. Every nonzero
map P→Y is monic since P is negative at d. Its cokernel remains
in H by the dual argument with the generating list for d^⊥.
Repeat until the quotient also has no maps from 𝒫, giving (2).

All sufficiently long labels X of either sign lie in H and have
zero Hom from 𝒫 and nonzero Hom to 𝒫. Thus they have a sequence

    0 → A_X → X → B_X → 0,       A_X∈A,   0≠B_X∈W.              (3)

Here A_X belongs to f because X is negative or it is a proper
subobject of the positive X. It is the kernel of the universal map
to W since Hom(A,W)=0. It is nonzero for sufficiently long X
by brick finiteness in W. In particular the left term is also the
trace in X of all objects in A.

The left terms A_X for all sufficiently long X fail to admit
a filtration by a single semibrick from D.
Indeed there are finitely many candidate semibricks and adjoining
𝒫 to any gives a semibrick in 𝒦. Its filtration category has
finitely many bricks as soon as its rank is less than n. To see
this, use its equivalence to a finite module category and the
oriented equal-class test, which transfers by the full exact
inclusion. Rank minimality then applies. A semibrick with n members
would consist of the ordinary simples, impossible since it includes
𝒫. Thus a filtration of A_X of this kind would leave only finitely
many possibilities for X.

## Morphisms of the label extensions

For any A∈A the functor Ext¹(−,A) on W is contravariant left
exact since Hom(W,A)=0. Thus it is represented by a finite J_A
in W, naturally in A. This follows by taking W to a finite module
category by the oriented semibrick theorem, evaluating at its
regular module and using free presentations. Sequence (3) of
class ξ_X therefore corresponds to an embedding

    b_X:B_X → J_(A_X)

in W. In fact a simple subobject in its kernel would lift into X,
contrary to Hom(𝒫,X)=0. For two such labels,

    Hom(X,Y) ≅ {a:A_X→A_Y : J_a(b_X B_X) ⊆ b_Y B_Y}.

The induced map on the quotients is uniquely specified by the
containment, and the lift is unique by Hom(W,A)=0. For such X,

    ext¹(B_X,A_X) = end(A_X)+end(B_X)−1.                       (4)

Indeed all extensions with these ends have the same composition
class and are in 𝒦. In the vector space of extension classes the
locus with brick middle is nonempty open by the matrix endomorphism
test and the usual off-diagonal cocycle model. There are finitely
many middle brick types by bounded brick finiteness. Two extensions
with isomorphic middle terms are in the same Aut(A_X)×Aut(B_X)
orbit by the description of A_X as a trace. The stabilizer for
each such orbit is the common scalar group by brickness and the
two Hom vanishings. The dimension of the open set gives (4).

Finally, for fixed Y∈A and X sufficiently long, every nonzero
map a:A_X→Y yields a nonzero composition J_a b_X. Otherwise a
would extend to X, and Hom(X,Y)=0 by the two label tests.
Put R=image(J_a b_X)⊂J_Y. If a is epic then the extension of R
by Y corresponding to the inclusion R⊂J_Y lies in t. Indeed the
pushout of (3) along a maps onto this extension, hence X maps
onto it. Its size is bounded by |J_Y|+|Y|, so it is a proper
quotient of X. In particular p(Y)<p(R)≤p(J_Y).

## Removing the negative list as well

Write 𝒱=𝒩(𝒫). Each of its members embeds in every sufficiently
long label X and has zero Hom to B_X. Hence there is a filtration

    0 ⊊ C_X ⊊ A_X ⊊ X,      C_X∈Filt 𝒱,

with Hom(𝒱,X/C_X)=0 and X/C_X∈d^⊥. Indeed 𝒱 consists of
maximal negatives at d. Remove successive copies as subobjects
of X using the dual argument for (2) and the generating list
𝒱∪𝒫 at d. All such steps take place within A_X by orthogonality.
Equality C_X=A_X would give X∈Filt(𝒱∪𝒫), excluded for long X.

The middle M_X=A_X/C_X has no maps from 𝒱 or to 𝒫. But it has
a nonzero map to 𝒱, since M_X∈d^⊥ and has no maps to 𝒫.
In fact a negative quotient of M_X for d must be negative at t
and embed into a member of 𝒱. A quotient among the extra labels
in the two finite orders would give a nonzero map to 𝒫 by
composition with an embedding. Also X/C_X∈t and A_X∈f.
Thus A_X cannot itself be negative at t, since its quotient
M_X is nonzero in d^⊥ and has no maps to 𝒫, hence is outside t.
