# Relative simples at both ends of a wide coatom

Date: 2026-12-22T06:32:36+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field, I=[u,s] a maximal interval
of tors A avoiding functorially finite classes, W=s∩u^⊥,
d=n−rank W with n the number of ordinary simple types.
Write |X|=dimₖ X, hom and ext for k-dimensions in degrees
zero and one. By [coatom separation](2026-12-22-063043-wide-intervals-and-multiplicities-of-simples-in-the-tilted-heart.md) take θ
zero on W, strictly positive on nonzero u and strictly negative
on nonzero s^⊥. Set p(X)=|θ[X]|.

At t a positive label is a nonzero object of t with all proper
submodules in t^⊥ and a negative label a nonzero object of
t^⊥ with all proper quotients in t. These are relative simples.
A nonzero map from t to a positive label is epic and one from
a negative label to t^⊥ is monic. They are bricks. Every member
of t is filtered by positive labels by taking a smallest nonzero
subobject in t, and dually for t^⊥ and negative labels.

Use the following two sets:

    P(u) = positive labels at u,        N(s) = negative labels at s.

They contain every corresponding label at any t∈I outside W.
Indeed a positive label in s outside W has nonzero u-radical,
which must be the whole label if it is positive at t. Dualize
for negatives. Both lists have p>0. A label of one sign is
called simultaneous if it has that sign at every point of I.
For the positive sign one need only check membership in P(u)
and positivity at s, for the negative sign membership in N(s)
and negativity at u.

## Bounded changes make the labels simultaneous

For all sufficiently long N∈N(s) and P∈P(u) there are sequences

    0 → N′ → N → T → 0,           0 → L → P → P′ → 0,             (1)

where N′,P′ are simultaneous of the same signs as N,P and
Hom-orthogonal to W in both directions, with L,T∈W of uniformly
bounded dimension. In particular the changes preserve the
weights. For each fixed B∈W the four dimensions of Hom and
Ext¹ between B and an arbitrary member of P(u) or N(s) are
uniformly bounded.

Indeed whenever N surjects onto a nonzero object of W, its
kernel is nonzero and still in N(s). Every proper quotient
of this kernel is the kernel of an epimorphism from an s-object
onto that member of W. Use the
[kernel property for wide intervals](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md#from-an-interval).
Continue until no such epimorphism exists, accumulating T by
extensions. If the final N′ has a nonzero map to W then it
has one into some W-simple S, by a filtration. Such a map is
monic since otherwise its image would be in s∩u^⊥=W and be a
nonzero W-quotient. In this case |N′| is bounded. Otherwise N′
is Hom-orthogonal to W, and its proper quotients are in u since
they are in s and have no maps to W.

For each W-simple S we have hom(S,T)≤ext(S,N′).
The latter is bounded in the bounded-size case, and also for
Hom-orthogonal N′ by the [orthogonal extension bound](2026-12-22-015310-the-finite-annihilator-of-every-infinite-almost-torsion-brick.md#imposing-two-extension-tests)
and [Claim 10](../CLAIMS.md#10-endolength-and-scalar-extension).
Throughout we use a uniform bound D for the k-dimension of
finite brick endomorphism rings, so the orthogonal bound D²
suffices. Since W is a finite module category up to equivalence,
a bound on its socle multiplicities bounds |T|, using injective
envelopes in W. Thus |N′| tends to infinity with |N|. This
proves (1) on one side. The other follows by duality. The four
bounds first hold for the simultaneous terms by filtering B
by W-simples. The sequences give them on both whole lists.
In particular the bounds can also be used uniformly for
varying B∈W of bounded dimension.

## The two finite semibricks at small weights

At the pair s retain all labels with p≤r, for r>0. Let
𝒫_r consist of retained positives with no proper retained
positive label quotient and 𝒩_r of retained negatives with
no proper retained negative sublabel. Use the classes

    V_r=tors(s,𝒩_r),        G_r=torf(s^⊥,𝒫_r),
    L_r={}^⊥G_r,            H_r=V_r^⊥.

Here torf generates a torsion-free class. We have the following.

1. Both lists are finite semibricks separately, V_r and L_r
   are functorially finite and V_r∩G_r is filtered by the two
   lists together. Each member of 𝒫_r has no nonzero proper
   quotient in this intersection and each member of 𝒩_r has
   no nonzero proper subobject there.
2. As r decreases to zero, L_r increases to u and H_r increases
   to s^⊥. As dimensions grow in P(u) or N(s) the absolute
   weights p tend to zero **without normalization**.
3. For r sufficiently small the positive list is the W-simples
   together with a semibrick of at most d−1 simultaneous
   positives Hom-orthogonal to W. The negative list consists
   of at most d−1 simultaneous negatives Hom-orthogonal to W.
   The minimum m(r) of the dimensions outside W tends to infinity.
4. Every growing family in either P(u) or N(s) has all its
   cluster profiles on

       C_I = {h : h(s)=0=hᵒ(u^⊥)},

   where h_X(Z)=hom(Z,X)/|X|, h_Xᵒ(Z)=hom(X,Z)/|X|.
   Every h on C_I lies in the closure of the profiles of
   V_r∩G_r for each r>0. In the filtrations of these
   approximations the total dimension of the W-factors is
   negligible as one first approaches h and then takes r to zero.

For 1, [finite enlargement with weak signs](2026-12-22-003426-branching-of-relative-simples-at-every-infinite-torsion-cut.md#a-finite-enlargement-allowing-zeros-of-either-sign)
gives the semibricks, functorial finiteness and filtrations of
all retained labels. Here are details for the full intersection.
For 0≠T∈s∩G_r there is a nonzero map onto some P∈𝒫_r.
Otherwise T lies in L_r, and any nonzero map is epic. For its
kernel K the quotient T/sK has nonnegative weight, being in s,
and is an extension of P by K/sK in s^⊥. Thus p(K/sK)≤r.
The negative label factors of K/sK are retained and sK is
shorter in s∩G_r. Dualize for s^⊥∩V_r. Both parts of the
s-decomposition of an object of V_r∩G_r still belong to it,
proving the filtration. A nonzero quotient of a 𝒫_r-member
in this intersection would be in s∩G_r, hence surject onto a
𝒫_r-member, forcing an isomorphism. Dualize for 𝒩_r.

For 2, a positive label at s belongs to G_r iff it is retained.
Indeed the epimorphism just used has kernel in s^⊥ for such
a label, so bounds its weight by r. The dual statement holds
for negatives in V_r. Test against a finite generator of L_r
and a finite cogenerator of H_r. By epicity and monicity all
sufficiently long labels at s therefore have p≤r. In particular
this works for N(s), and the dual argument at u handles P(u).
The zero-weight labels at s are just the W-simples on the
positive side by the wide interval description. They belong
to G_r. Hence L_r⊆u. As r decreases, retained labels outside
W grow uniformly by finiteness of bricks in each bounded
dimension. Every fixed object of u therefore eventually has no
maps to the retained positives, by the quotient test and
orthogonality to W. Similarly each fixed member of s^⊥ eventually
receives no maps from retained negatives. This proves the
exhaustion assertions.

For 3, each W-simple is minimal for small r, since its proper
quotient cannot be W-simple and every other retained positive
is long. Every other positive on the list is simultaneous,
and Hom-orthogonal to W for small r by testing against the
W-simples and using epicity. For the negative list, (1) and
minimality imply N=N′. Thus one can add all W-simples to each
of the two lists outside W. Neither enlarged semibrick can have
size n if there is a long member, by uniqueness of the n-term
semibrick. This proves the stated bounds, also in the empty case.
The weight-decay argument and the unbounded labels at both
endpoints ensure long labels of both signs occur after (1).

For 4 the two tests vanish eventually on long simultaneous
labels in each fixed coordinate, by the label property at the
two endpoints. Bounded changes in (1) do not affect the limits.
For h_M→h in C_I and fixed r, the finite generator and cogenerator
as above give

    |L_r M|+|M/V_r M| = o(|M|).

Replace M by V_r M/L_r M. This has the same limit, using the
long exact sequence on fixed Hom tests. For the last assertion
take a finite projective generator B of W, using B=0 if W=0.
The function hom(B,−)−ext(B,−) is superadditive on short
exact sequences by the long exact sequence. It is at least one
on W-simples since W is extension closed, and at least −C on
the other labels by the orthogonal estimate. Thus in **any**
of the stated filtrations of X∈V_r∩G_r the number of W-simple
factors is at most

    hom(B,X) + C |X|/m(r).                                      (2)

Multiply by the maximal dimension of a W-simple, with zero for
the empty list, and use h(B)=0. This proves 4.
