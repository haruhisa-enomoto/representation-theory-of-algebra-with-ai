# Open boundary labels in unbounded-witness specializations

Date: 2026-11-11T05:18:10+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

All algebras are finite-dimensional and split basic unless stated
otherwise; fields used in the parameter spaces are algebraically closed.
Modules are finite-dimensional left modules. Write

    W_A(M,N)={X : Hom_A(M,X)=0=Hom_A(X,N)}.

The [uniform-detection theorem](2026-11-11-003725-bounded-silting-certificates-and-uniform-bicompact-detection.md)
equates full Asai with a bound on the least dimension of a nonzero
object of W_A(M,N), uniform in bounded A,M,N with Hom(M,N)=0. This
note shows that the bound need only be tested on much more restrictive
controllers, and even there only over algebraic closures of finite fields.
The bound itself is not proved.

## The restricted test

Call the following the controller conditions. Write

    M=direct-sum_i D_i,       N=direct-sum_j U_j,

with both lists finite and nonempty, and require:

1. The D_i form a semibrick, as do the U_j.
2. Hom_A(M,N)=Ext^1_A(M,N)=0.
3. Every D_i and U_j has an open orbit in its reduced representation
   variety. This does not mean that its self-Ext^1 vanishes.
4. No D_i or U_j is an ordinary simple A-module.
5. M direct-sum N is faithful.

**Theorem 1.** Full Asai over all fields is equivalent to the following
restricted uniform bound: for every d,m,n there is an integer h such
that, over every algebraic closure of a finite field, controllers
satisfying conditions 1--5 with dimensions bounded by d,m,n have a
nonzero common-orthogonal module of dimension at most h whenever they
have any nonzero common-orthogonal module.

Thus the absence of a small witness cannot be dismissed merely because
the controllers are semibricks, their cross-Ext^1 vanishes, their
constituents have open orbits, or their sum is faithful. A proof of
the bound for this restricted class would settle full Asai.

**Theorem 2.** If Asai fails, there are fixed dimensions, fixed ordered
dimension vectors for D_i,U_j, and one finite-type parameter scheme
over Z on which the least positive witness dimensions are unbounded
at points over algebraic closures of finite fields satisfying 1--5.
For any fixed integer q, these points may additionally be required to
have exactly the same dimensions

    dim Ext^a_A(V,V'),       0<=a<=q,                   (1)

for every ordered pair V,V' of listed constituents, as one chosen
minimal-rank, then minimal-dimension counterexample.

If that counterexample has characteristic p>0, all the points can be
taken in characteristic p. If it has characteristic zero, their
characteristics can avoid any prescribed finite set of primes; in
particular one can choose a sequence of distinct primes tending to
infinity while the minimum witness dimensions tend to infinity.

The controllers at these finite-field points generate two ends of a
proper torsion interval, not a bicompact pair. Calling them the two
canonical boundaries of one torsion pair would be incorrect.

## 1. Open orbits form an open locus while the algebra varies

Fix a dimension vector v. Let R_v->S_alg be the relative representation
scheme over one of the finite-type algebra parameter schemes used in
Claim 170. The vertex base-change group G_v is a product of general
linear groups, of constant dimension g=sum v_i^2.

At a geometric point B of a fibre, its stabilizer is Aut_A(B), an
open subset of the vector space End_A(B). Thus

    dim(G_v B)=g-dim End_A(B).                          (2)

Let delta(B) be the dimension of the representation fibre at B, using
the dimension of its reduced underlying space. Then

    delta(B)+dim End_A(B)-g >= 0.                       (3)

Equality holds exactly when the orbit is open in the whole reduced
fibre. To verify the nontrivial direction, the connected group G_v
preserves every irreducible component. Each component through B
therefore contains the orbit closure. Under equality in (3), its
dimension equals that of the orbit, so it is that orbit closure.
There is a unique component through B, and the locally closed orbit
is open near B. Removing the other components and translating this
neighborhood proves that the orbit is open in the fibre.

The function delta is upper semicontinuous for a finite-type morphism,
and its values are unchanged by field extension: see
[Stacks, Lemmas 29.29.3--4](https://stacks.math.columbia.edu/tag/02FW).
The dimension of End is upper semicontinuous because it is the kernel
dimension of a matrix of module-map equations. Hence the left side
of (3) is a nonnegative upper semicontinuous integer-valued function.
Its zero locus is open. This proves the assertion about open orbits
without assuming smoothness of the representation scheme or replacing
open orbits by rigidity.

This observation controls the labels themselves. It does not make the
relative projection for arbitrary common-orthogonal witnesses open.

## 2. The other controller conditions are finite-type conditions

Parametrize the ordered lists of modules separately, with their fixed
dimension vectors, over S_alg. Brickness is the open condition
dim End=1; the required inter-brick Hom vanishings are open as well.
The cross-Ext^1 condition is open, even when the algebra varies.

For completeness, use the bar resolution to compute Ext between two
module families. In each fixed cohomological degree its cochain space
has fixed dimension, and its differential has polynomial entries in
the algebra and module matrices. Thus

    dim Ext^a=dim C^a-rank(delta^a)-rank(delta^(a-1)).

Vanishing is open; fixing the value is constructible. This proves
constructibility of all the conditions in (1) for any finite q,
without projective-dimension or global-dimension assumptions.

Faithfulness of M direct-sum N is the open injectivity condition for

    A -> End_k(M) direct-sum End_k(N).

The absence of ordinary simple constituents is built into the fixed
dimension vectors. Since the algebra is split basic, a constituent
is ordinary simple precisely when its dimension vector is one of
the ordinary unit vectors.

Consequently conditions 1--5 define an open locus in the parameter
scheme for the chosen lists, or the empty locus if a forbidden
dimension vector was prescribed. Fixing (1) cuts out a constructible
subset of this locus.

## 3. A counterexample satisfies all the conditions

If Asai fails over an arbitrary field, Claim 88 transports a
counterexample to an algebraic closure. Among counterexamples there,
choose one of minimum rank and then minimum algebra dimension. Let
D,U be its lower and upper canonical semibricks, and set M=sum D,
N=sum U.

Both semibricks are finite and nonempty. An empty side gives either
the zero or the whole torsion class, which is functorially finite.
Claim 76 gives condition 2, and Claim 97 gives condition 3.

Claim 70 excludes an ordinary simple on either canonical boundary
of a minimum-rank counterexample. If ann M intersect ann N were
nonzero, Claim 89 would preserve and reflect the counterexample
after quotienting by this ideal. That ideal is in the radical, so
the quotient has the same rank and strictly smaller dimension.
This contradicts the second minimality choice and proves faithfulness.

These are uses of the recorded reduction theorems at their existing
evidence levels, not new independent audits of them.

The chosen algebra and modules give a point x of one finite-type
scheme S over Z with the prescribed ordered dimension vectors.
All membership assertions about this point are geometric and are
unchanged by extension of algebraically closed fields. In particular
no assertion here requires the original counterexample field to be
finitely generated.

## 4. Specializing an arbitrarily long list of witness exclusions

Let P be the controller locus from Section 2. Optionally intersect P
with the constructible conditions (1) taking their values at x.
The resulting P still contains x.

By Claim 170, the locus E of functorially finite torsion pairs
generated by the two controllers is constructible on S. For each
s>=1, the locus O_s admitting a nonzero common-orthogonal module
of total dimension s is constructible. These statements pull back
to the parameter scheme with the separately listed constituents.

For an arbitrary positive integer h put

    V_h=P minus (E union O_1 union ... union O_h).      (4)

The counterexample point x belongs to V_h, so this constructible
set is nonempty. A nonempty constructible subset of a finite-type
Z-scheme contains a closed point with finite residue field; this
is the Jacobson argument used in Claim 170, with its source
[Stacks, Section 10.35](https://stacks.math.columbia.edu/tag/00FZ).
Choose such a point y_h and pass to an algebraic closure of its
residue field.

At y_h there is no witness of dimension at most h, and conditions
1--5 hold. There must be a larger witness. Otherwise the common-
orthogonal criterion makes the controllers a bicompact pair. The
finite-field Asai theorem, Claim 83, then makes it functorially
finite, contradicting y_h outside E. This proves Theorem 2 except
for the assertions on characteristics.

If x has characteristic p, perform this construction in the closed
subscheme S over F_p. Its closed points have finite residue fields
of characteristic p. If x has characteristic zero, intersect V_h
with the open set on which any prescribed finite product of primes
is invertible. The intersection still contains x, so the same
argument gives y_h away from those primes. Successively excluding
all primes up to h and the previously used primes gives the claimed
sequence.

## 5. Equivalence and the fixed-characteristic form

If full Asai holds, Claim 170 bounds common-orthogonal witnesses for
all bounded orthogonal controllers. It therefore bounds them for
the restricted controllers of Theorem 1.

Conversely, if full Asai fails, Section 4 supplies one fixed triple
of dimension bounds and restricted controllers over finite-field
closures with unbounded least witness dimension. The restricted
bound fails. This proves Theorem 1.

For each fixed prime p the same proof gives the sharper equivalence:

    Asai over all fields of characteristic p
    iff the restricted uniform bound over the single field F_p-bar.

For the forward direction use the proof of Claim 170 on the
finite-type F_p parameter schemes: the bicompact locus equals the
constructible functorially finite locus, so compactness in the
constructible topology gives a uniform witness bound. For the
reverse direction choose a characteristic-p counterexample and
apply the characteristic-p version of Section 4. Claim 88 removes
the algebraically closed restriction on the conjecture side.

Claim 83 alone is not this uniform bound. It treats each algebra
and pair over F_p-bar separately; it does not bound minimum witness
dimensions uniformly as their algebra structures vary.

## Further finite conditions and limits

Any finite list of constructible conditions holding at x may be
included in P. For example, one may retain the canonical property
that every nonzero map U_j->D_i is monic or epic (Claim 76). The
bad maps are an existential rank-condition locus in a finite
relative Hom space, so their existence is constructible. Its
complement is therefore constructible as well.

One cannot impose infinitely many conditions simultaneously in (4)
and still invoke this argument. In particular, (4) does not assert
that all the finite-field points are bicompact, nor that their
generated torsion classes are functorially finite. They have
nonzero witnesses and are deliberately outside the bicompact locus.

## Canonical implications

Claim 170's uniform-detection equivalence is strengthened to the
restricted test above. A construction intended to defeat the bound
may retain open boundary orbits, semibrick and cross-Ext conditions,
joint faithfulness and any fixed finite amount of homological data.
This is a reduction of the full conjecture, not its resolution.

The flat-family example with a non-open witness projection does
not decide this restricted bound. Conversely, the openness of the
label conditions proved here does not repair that witness projection.
The remaining task is to prove the restricted uniform bound or
construct an unbounded sequence meeting these conditions.
