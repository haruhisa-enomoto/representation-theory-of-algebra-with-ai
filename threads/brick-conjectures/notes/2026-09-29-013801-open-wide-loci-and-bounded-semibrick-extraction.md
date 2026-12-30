# Open wide loci and bounded semibrick extraction

Date: 2026-09-29T01:38:01+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Statement and scope

Let A be a nonzero finite-dimensional algebra over an algebraically
closed field k of arbitrary characteristic. All modules are finite
left A-modules. Write Rep_d(A) for the reduced affine variety of
unital A-actions on k^d. A subcategory has open membership in
dimension d if its set of points in Rep_d(A) is open. This concerns
the reduced variety, not formal smoothness or vanishing of Ext^1.

A semibrick is a set of pairwise nonisomorphic bricks with both
cross Hom spaces zero. Filt(S) consists of modules admitting finite
filtrations with factors in S. By the semibrick--wide correspondence
it is wide, its simple objects are S, and every wide subcategory is
obtained this way. The correspondence also permits infinite S.

**Theorem 1.** Suppose S is a finite semibrick and Filt(S) fails to
have open membership at some module of dimension d. Then every
finite semibrick S' containing S extends to a semibrick

    S' union {C_1,C_2,...},

where all C_i have dimension at most d. In particular, there is an
infinite semibrick of one fixed dimension at most d, Hom-orthogonal
to S'. No uncountability assumption is needed.

**Theorem 2.** The following conditions are equivalent.

1. A is brick-discrete: it has only finitely many brick classes in
   each dimension.
2. Every brick has an open orbit.
3. Filt(S) has open membership in every dimension for every finite
   semibrick S.
4. Every wide subcategory has open membership in every dimension.
5. Every torsion class has open membership in every dimension.
6. Every torsionfree class has open membership in every dimension.

In particular, the finite-size uniqueness hypothesis U(A) forces all
these conditions. If a finite semibrick is contained in a finite
maximal semibrick, its extension category has open membership in
every dimension, even without assuming U(A) or brick-discreteness.

Theorems 1--2 are a geometric test and a stronger consequence of the
existing discrete reduction. They do not show that brick-discreteness,
or U(A), implies brick-finiteness.

## Minimum endomorphism images and Hom detection

**Lemma 3.** Every nonzero finite module M has a brick which is both
a quotient and a submodule of M. More precisely, choose a nonzero
endomorphism f of M of least positive rank; its image I is a brick.

**Proof.** If I had a nonzero noninvertible endomorphism h, compose
M->>I, h, and I->M. The composite is a nonzero endomorphism of M
of rank strictly less than dim I. This contradicts minimality. QED.

Consequently, for any collection E, if a nonzero M satisfies

    Hom_A(E,M)=0=Hom_A(M,E),

then so does a brick of dimension at most dim M. The first vanishing
passes to submodules of M and the second to quotients of M.

In particular, a finite maximal semibrick detects every nonzero
module in at least one Hom direction. Otherwise Lemma 3 gives a
brick which could be added to it. This detection statement alone
does not give a generator or cogenerator lying in its extension
category.

## Good maps form an open condition

Fix a finite semibrick S, put W=Filt(S), and assume W has open
membership in every dimension strictly less than a positive integer
m. Let M_0 be an m-dimensional object of W.

For each B in S, there is an open neighborhood V_B of M_0 in
Rep_m(A) such that, for every X in V_B,

- every nonzero B->X is monic and its cokernel belongs to W;
- every nonzero X->B is epic and its kernel belongs to W.

Here an assertion is vacuous if its Hom space is zero.

We give the construction in the first direction. Put b=dim B and
V=Hom_k(B,k^m). The incidence space

    H_B={ (X,[f]) in Rep_m(A) times P(V) :
                         f is a nonzero A-map B->X }

is closed: the module-map equations are polynomial in X and
homogeneous in f. Projection to Rep_m(A) is projective and hence
closed. The nonmonic locus in H_B is closed by the rank condition.
Its projection does not contain M_0, since B is simple in the
wide category W. Delete that projection to obtain an open
neighborhood on which all nonzero B-maps are monic. If b>m,
this neighborhood has no nonzero B-map and nothing further is needed.

If b<=m, the universal cokernel on this remaining incidence space
is a vector bundle of rank m-b with an A-action. The universal
source is B tensored with the tautological line bundle on P(V).
On local trivializations of its cokernel, the A-action gives a
regular map to Rep_(m-b)(A). Since W has open membership in this
smaller dimension, the locus where the cokernel is outside W is
closed in the remaining incidence space. Its projective projection
is closed in the chosen open neighborhood.

Delete this second projection too. It does not contain M_0:
cokernels of maps between objects of W belong to W. This proves
the first assertion. Apply the dual construction to nonzero
maps X->B, with the universal kernel, for the second assertion.
Intersect the two neighborhoods.

This is the proper-incidence argument used for canonical wide
categories in
[Four-target Claim 99](../../brick-semibrick-bicompact/CLAIMS.md#99-canonical-and-finite-wide-categories-have-open-loci-and-their-simples-have-open-orbits).
The additional step below provides Hom detection without a
bicompact torsion pair.

## Extracting bounded bricks from a failure of openness

**Proof of Theorem 1.** Choose the least positive m<=d for which W
fails to have open membership, and a point M_0 in W of dimension
m at which it fails. The zero-dimensional locus is open, so m>0.
Every smaller-dimensional W-locus is open.

Let S' be any finite semibrick containing S. Every member of
S' minus S is Hom-orthogonal in both directions to M_0, since M_0
is S-filtered. By upper semicontinuity, these vanishings hold on
an open neighborhood O of M_0.

Intersect O with the finitely many neighborhoods V_B constructed
above for B in S. This gives an open neighborhood V of M_0.
Since W is not open at M_0, there is an X in V outside W.

For such an X, both Hom directions with every B in S must vanish.
A nonzero map B->X would be monic with W-cokernel; extension
closure would then put X in W. A nonzero map X->B would similarly
put X in W using its W-kernel. This proves

    Hom_A(S',X)=0=Hom_A(X,S').

The module X is nonzero because m>0. Lemma 3 produces a brick C
of dimension at most m, Hom-orthogonal to S'. It is not isomorphic
to any existing member. Thus S' union {C} is a larger semibrick.

Repeat with this larger finite semibrick. The same S, m and M_0
work at every stage: each newly adjoined brick is Hom-orthogonal
to S and therefore to every S-filtered module. Only finitely many
open conditions are intersected at any one step. This produces
the asserted infinite semibrick with all new dimensions at most
m<=d. One dimension occurs infinitely often, giving the final
assertion. QED.

The argument also preserves any prescribed finite semibrick
completion of S. In particular, non-open membership of Filt(S)
precludes every finite maximal semibrick containing S.

## Openness of all wide subcategories

We first prove (1)--(4) of Theorem 2.

If A is brick-discrete, Theorem 1 excludes failure of openness for
any Filt(S) with S finite. This proves (1)=>(3).

Every object of an arbitrary wide subcategory W=Filt(E) is filtered
by a finite subset S of its possibly infinite simple semibrick E.
In each fixed dimension the W-locus is therefore the union of the
loci of Filt(S) over all finite S contained in E. Under (3) this
is a union of open sets, proving (3)=>(4).

For any brick B, the objects of Filt(B) having dimension dim B
are precisely the copies of B. Thus (4) makes its orbit open,
giving (4)=>(2).

Finally, each Rep_d(A) has finitely many irreducible components.
An open brick orbit is irreducible and has an irreducible component
as its closure; two different open orbits cannot be dense in the
same component. Hence (2) gives only finitely many brick orbits
in every dimension, proving (2)=>(1).

Here open orbit can equivalently be phrased as dense open in an
irreducible component. If the brick orbit closure is a component,
no different component can pass through a point of that orbit:
the connected group GL_d preserves each component, so such a
component would contain the whole orbit closure. Local closedness
of the orbit then makes the orbit open in the entire reduced
representation variety.

For U(A), every semibrick has cardinality at most n, as otherwise
two different n-element subsets contradict uniqueness. The bounded
extension constructed in Theorem 1 therefore cannot occur. Hence
(3), and all the equivalent conditions, hold. This also follows
from the brick-discreteness already recorded in Claim 17.

## Torsion and torsionfree classes

Suppose A is brick-discrete. Let (T,F) be any torsion pair, and
let B_d be the finite set of brick classes of dimension at most d.
For every module M of dimension d,

    M in T  iff Hom_A(M,I)=0 for every I in B_d intersect F,
    M in F  iff Hom_A(I,M)=0 for every I in B_d intersect T.       (1)

For the first equivalence, only the reverse implication needs
proof. If M is not in T, its nonzero torsionfree quotient f(M)
has dimension at most d. A minimum nonzero endomorphism image I
of f(M) is a brick by Lemma 3. As a submodule of f(M), it belongs
to F; as a quotient of f(M), it receives a nonzero map from M.
This contradicts the asserted vanishings. The second equivalence
is dual, or follows by applying Lemma 3 to the nonzero torsion
submodule t(M) when M is not in F.

Every vanishing condition in (1) defines an open set. There are
only finitely many of them. This proves (1)=>(5),(6) in Theorem 2.

Conversely, assume every torsion class has open membership.
Fix a brick B of dimension b. The projective-incidence argument,
using only invertibility rather than the inductive cokernel
condition, supplies an open neighborhood V of B such that
every nonzero map B->M for M in V is an isomorphism.

Every nonzero object of T(B) receives a nonzero map from B.
Indeed T(B)=Filt(Fac B): quotient closure of Fac B makes its
filtration closure a torsion class. The first nonzero factor in
such a filtration receives a nonzero B-map. Thus

    V intersect T(B) intersect Rep_b(A)

is exactly the orbit of B. It is open under (5), so every brick
has an open orbit. This proves (5)=>(2); duality proves
(6)=>(2). Theorem 2 follows.

The finite tests in (1) depend on d. They do not give a finite
Hom test valid in all dimensions simultaneously, nor do they
make every torsion pair functorially finite.

## Complete models of finite-semibrick categories

The openness theorem allows the existing complete-model obstruction
to apply without canonical-label hypotheses.

**Corollary 4.** Assume A is brick-discrete, and let S be any finite
semibrick. Let Gamma be the exact complete basic model of Filt(S),
with radical J, so that

    Gamma = inverse-limit_q Gamma/J^q,
    dim_k Gamma/J^q < infinity.

Its finite-dimensional radical-nilpotent left modules are exactly
equivalent to Filt(S). Then every continuous PI quotient of Gamma
is finite-dimensional. In particular, Gamma is finite-dimensional
if it satisfies a polynomial identity. It is also finite-dimensional
if its completed-path-algebra presentation is monomial.

If Gamma is infinite-dimensional, it has an infinite continuous
prime quotient Lambda with center k, without a polynomial identity,
and with every nonzero closed two-sided ideal of finite codimension.

**Proof.** We use the complete-model existence and relation theorem
in
[Four-target Claim 119](../../brick-semibrick-bicompact/CLAIMS.md#119-ambient-second-extensions-bound-the-relations-in-complete-semibrick-models),
and the algebraic reduction and central-parameter theorem in
[Four-target Claim 118](../../brick-semibrick-bicompact/CLAIMS.md#118-central-and-polynomial-identity-criteria-for-finite-canonical-models).
These are inherited agent arguments, used at their recorded evidence
levels rather than independently reaudited here.

If an infinite continuous PI quotient existed, that reduction would
give a further infinite continuous quotient Lambda finite free over
a central k[[t]]. Inflation and the equivalence for Gamma give a
fully faithful exact embedding of the finite-length Lambda-modules
into mod A. Its simple images form a subset E of S.

Theorem 2 gives open membership of Filt(E) in every dimension,
in particular at every object of add(E). The central-parameter
theorem of Claim 118 applies exactly with these hypotheses and
forces Lambda finite-dimensional, a contradiction. This argument
does not require inflation to be extension closed.

For the monomial assertion, Claim 119 makes the list of minimal
forbidden paths finite. The periodic-path argument in the evidence
for Claim 118 gives an infinite continuous PI quotient from any
infinite complete monomial algebra with this finite list. That is
excluded by the preceding paragraph.

For arbitrary infinite Gamma, the same algebraic reduction gives
an infinite continuous prime quotient Lambda all of whose nonzero
closed ideals have finite codimension. If its center met its radical
nontrivially, the central-parameter argument would again make it
finite free over k[[t]], which has just been excluded. Its center
therefore injects into the finite-dimensional semisimple quotient.
Primeness makes that center a domain, and algebraic closure forces
it to be k. Rowen's theorem then excludes PI, exactly as in the
proof of Claim 118. QED.

Finite-dimensionality of Gamma gives a finite projective generator
of Filt(S) and makes its inclusion functorially finite, by the finite
model argument in Claim 118. No polynomial identity is asserted for
an arbitrary Gamma. A polynomial identity of the ambient
finite-dimensional algebra A is not automatically an identity of
this intrinsic complete model.

The existence of open, one-simple wide categories without finite
generators was already recorded in
[Four-target Claim 107](../../brick-semibrick-bicompact/CLAIMS.md#107-a-one-simple-open-wide-category-can-fail-both-approximation-properties).
Its ambient algebra is not brick-discrete. That example excludes a
purely local inference from open membership to functorial finiteness;
it does not refute Theorem 2 or U(A).

## Sources and provenance

The new arguments are the bounded extraction in Theorem 1, the
equivalences in Theorem 2, and their application to all finite
semibrick models. Their incidence construction extends the
[canonical-wide proof](../../brick-semibrick-bicompact/notes/2026-09-08-230439-canonical-wide-loci-are-open-and-the-cubic-completion-is-excluded.md).

For the semibrick--wide correspondence, the versioned source is
Haruhisa Enomoto, *Monobrick, a uniform approach to torsion-free
classes and wide subcategories*,
[arXiv:2005.01626v3](https://arxiv.org/abs/2005.01626v3),
local source `arxiv-source.tex`, lines 548--557 and 618--619.
It identifies simples and filtration closure as inverse maps and
attributes the wide part to Ringel. This is background, not a claim
that the source contains the new openness theorem.

The individual-brick conclusion for finite maximal semibricks is
already in Sota Asai, *Maximal finite semibricks consist only of
open bricks*,
[arXiv:2501.13476v3](https://arxiv.org/abs/2501.13476v3),
local `max_semibrick4_arXiv3.tex`, lines 247--291. Theorem 1
extends the detection to filtration categories and bounds the
new bricks by a dimension where openness fails. No literature
priority claim is made.

## Canonical implications

[Claim 57](../CLAIMS.md#57-open-wide-loci-characterize-brick-discreteness-and-failure-produces-bounded-semibricks)
records the geometric equivalences, bounded extraction, and
complete-model consequence.

The finite-size campaign now forces openness of every torsion,
torsionfree and wide category in every dimension. The non-left-finite
semibrick supplied by Claim 56 would still have an open filtration
category. If that wide category lacks a finite generator, Corollary 4
requires its model to have a non-PI prime quotient with center k.
Even if its wide category has a finite generator, left finiteness
of the semibrick does not follow without an additional argument.
Neither the existence of the prime quotient nor open membership
is a proof of brick-infinitude or of a violation of U(A).

The bounded-step obstruction of Claim 56 remains: finite-size
uniqueness has not been shown to force left or right finiteness of
every semibrick. Establishing that implication would itself still
leave the unrestricted all-wide conjecture to be resolved.
No full campaign target is resolved, and the active goal remains
unchanged. No computation or data artifact is part of this proof.
