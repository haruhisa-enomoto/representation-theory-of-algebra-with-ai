# Escape or stabilization of all interval simples at a strict cut

Date: 2026-12-12T20:56:17+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

## Statement

Use the [minimum-rank model](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
over an algebraically closed field, minimizing also the dimension
of B at the given rank. Write K for the chosen functorially finite
torsion class in mod B, (t,f) for the non-functorially finite pair
with t⊂K and θ for a nonzero weak separator. Use finite left
modules. Call the relative simples of t positive and those of f
negative. A positive label is a nonzero t-module with every proper
submodule in f. A negative label satisfies the dual conditions.
Use |X| for vector-space dimension.

Take any nested cofinal sequence of
[faithful classical intervals](2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md)
at this cut. Write L_i⊂t⊂V_i for the endpoint torsion classes,
F_i=V_i^⊥, H_i=V_i∩L_i^⊥ and S_i for the algebra of natural
operators on H_i. Thus L_i increase to t, F_i increase to f, and
we may assume V_i⊆K. Use restriction of natural operators as
transition maps and put R=colim S_i. Then exactly one of the
following holds.

* The minimum dimension of an S_i-simple tends to infinity. Then
  the [conditional conclusions of Claim 71](2026-12-12-202328-correction-to-the-short-extension-argument-for-torsion-intervals.md#canonical-implications)
  apply.
* After a finite stage, **every** simple remains simple under
  restriction to earlier stages of that tail. The semisimple
  quotients agree with R/rad R. For each i on the tail, all
  relative simples of the induced torsion pair on mod S_i lift
  uniquely to R, and all S_i-maps between those labels are R-linear.

In either case B⊆R, K₀(proj B)→K₀(proj R) is an isomorphism,
and R as a left B-module belongs to t^⊥. The opposite assertion
uses the pair (D f,D t) for vector-space duality D. In particular
the alternative is independent of the cofinal sequence. The
second alternative gives a finite nonzero semisimple quotient,
whereas the first precludes all nonzero finite representations.

## Finite and exterior labels

We specify which inputs precede the open escape question.
The map from B to the natural operators is injective at
each stage by faithfulness. The
[interval theorem](2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md)
gives unimodular restriction matrices on simple classes by the
chamber star argument at the beginning of the faithful classical
interval construction. In detail,
given H_i, all sufficiently long relative simples in K belong to
H_i by the finite generator and cogenerator test in that construction.
The star argument uses finitely many bounded tests at the endpoints
and the strictness of every nonzero separator. We discard a prefix
if needed. Dualizing on the projective lattice and taking the
filtered colimit gives the K₀ assertion. Here idempotents and their
equivalences descend to finite stages.

By the [relative bimodule theorem](2026-12-07-055502-the-relative-bimodule-of-an-interval-algebra.md)
and the regular module calculation of the interval theorem,

    S_i/B ∈ L_i,       D(S_i/B) ∈ F_i,       S_i ∈ L_i^⊥,

where the middle test uses the right action. The last assertion
on each tail gives R∈t^⊥ by finite presentation. Use duality for the
opposite side. For S_i-modules, a B-submodule in V_i is S_i-stable,
and a quotient in L_i^⊥ is an S_i-quotient. Maps with source in V_i
or target in L_i^⊥ are S_i-linear. See the
[finite tests](2026-12-12-203404-lifting-the-maximal-labels-of-a-length-cutoff-to-the-interval-algebra.md#5-which-labels-are-simple)
or factor the defect of linearity through (S_i/B)⊗_B source.
Consequently the ordinary t-radical defines a torsion pair on
mod S_i, and the relative simples of that pair are precisely the
modules restricting to labels. In particular all S_i-simples are
labels of one sign or the other.

The minimum-rank theorem gives strict separation and θ[X]→0 on
growing labels inside K. Every label outside K is negative and
belongs to K^⊥. Indeed the nonzero K-torsion-free quotient must
be the label itself since all proper quotients are in t. It embeds
in the fixed finite cogenerator N of K^⊥, by taking any nonzero
map to N. Thus the weight limit applies to all growing labels.

For each **fixed** negative label E, every sufficiently long label
X admits a nonzero map E→X. For fixed positive D₀ the dual assertion
is a nonzero map X→D₀. In K these follow from
[proportional multiplicity](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md#proportional-embeddings-and-quotients)
as transferred to the minimum-rank model above. In the exterior case
we give the part of the [extension to exterior labels](2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md)
which works without escape.

In the large tilted heart at (lim→ t,t^⊥), E[1] is nonzero finitely
presented and so has a simple quotient G[1]. Here we use only the
[first two heart arguments](2026-12-07-070703-no-finite-modules-in-the-epimorphic-extension-of-the-minimal-model.md)
before any claim about the R-action. In brief a finite simple would
give a nonzero integral weak separator by taking the maximum
multiplicity in finite chains, bounded by the strictly positive
additive function from θ. There is no such separator. Degree-zero
simples would be finite, so G is infinite in t^⊥ and every proper
quotient of G belongs to lim→ t. In particular Hom_B(G,f)=0.
The nonzero map E→G is monic. For fixed i the module G is a union of
finite H_i-submodules by the [tilting test](2026-12-07-062106-simple-actions-and-the-category-of-all-modules-at-a-cut.md#absorption-and-the-perpendicular-category)
for the two Hom perpendiculars, which does not use absorption in
this direction. Choose one containing E. Enlarge it to a finite X
in G with X/E in t using the directed union G/E. Then X∈K∩f by
extension closure of K. A shortest nonzero f-quotient E' of X is
a negative label in K. The map E→E' is nonzero since X/E∈t,
hence monic. Nonzero maps from E' to long negative labels are monic,
so their composites with E→E' suffice for the same-sign assertion
used below. For arbitrary long labels the proportional embedding
version of the cited result gives the same conclusion.

## One bounded simple forces all simples to be bounded

Suppose some sign occurs in bounded dimension cofinally. Take d
the smallest such cofinal dimension for that sign. Beyond a prefix
there are no smaller simples of that sign. At stages with a simple
of dimension d of that sign, restriction of such a simple to any
earlier stage of the tail is simple. In fact if positive it has a
positive simple quotient over the earlier algebra, since t is
quotient closed. If negative take a negative simple submodule.
The lower bound d forces equality. Fixing one earlier stage leaves
just finitely many possible B-isotypes. Pass to a subsequence with
a fixed restriction E.

All simples of the same sign as E are uniformly bounded along
this subsequence. Otherwise the preceding fixed-label maps are
S_i-linear by the finite tests, impossible between simples of
different dimensions. By strictness the absolute θ-values of the
bounded simples have a uniform positive lower bound. All of those
of positive sign belong to L_i for i sufficiently large, and all
of negative sign to F_i. Indeed the chamber points approach θ
and strict positivity on every nonzero quotient or strict negativity
on every nonzero submodule concerns only finitely many vectors for
a bounded dimension.

At each sufficiently late such stage there is a nonsplit extension
over S_i of a positive simple P by a negative simple U. To see this,
if the positives are the bounded sign, H_i has no positive simple
subobject, and contains modules with positive composition factors,
for example a long positive label. Take a shortest S_i-submodule W
of such a module with a positive factor. It is nonsimple, so for
a maximal submodule A and a maximal submodule A' of A we have
W/A=P positive and A/A'=U negative. The extension W/A' cannot
split by minimality of W. For the other bounded sign take the dual
argument. Long labels on both sides exist by the relative-simple
construction in the minimum-rank model.

The middle Z of this extension is a label. Its only nonzero proper
S_i-submodule belongs to f, and its only nonzero proper quotient
to t. The finite tests, applied to a t-radical or an f-quotient,
give the ordinary conditions. In particular Z itself is in t or f.
We make no assertion Z∈H_i. If the other endpoint had unbounded
size, along a further subsequence its θ-value and θ[Z] would both
tend to zero, contradicting the lower bound at the bounded endpoint.
So the opposite sign also occurs bounded cofinally. Repeat the
fixed-label argument for it within this subsequence. We now have a
cofinal subsequence with a bound for every simple.

The sum of the simple dimensions is nondecreasing, by the nonnegative
unimodular transition matrices. Equality requires a permutation,
since every old simple occurs at least once. Thus the bases stabilize
and all the simple restrictions agree up to permutation on a tail.
At each step of this tail the map induces an isomorphism of split
semisimple quotients, by the common simple representations.
The union in R of the radical images is a locally nilpotent ideal
and the quotient is the same finite semisimple algebra. This ideal
is rad R. Cofinal sequences can be interleaved after taking
subsequences, using finite generators of the lower classes and
finite cogenerators of the upper perpendiculars.

## Lifting all relative simples in the stationary case

We detail a first-extension comparison used in this argument.
For an interval as above write S=S_j, V=V_j, F=F_j, L=L_j.
For S-modules X∈V and Y∈F the map

    Ext¹_S(X,Y) → Ext¹_B(X,Y)                                      (1)

is an isomorphism. This is the comparison at the start of the
[conormal note](2026-12-07-062716-interval-conormals.md), independent
of the incorrect short-object inference there. Let T be the classical
tilting generator for V and Q=T/(L-radical of T). By the
[quotient between tilting equivalences](2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md#a-quotient-between-two-tilting-equivalences)
Q is tilting over S and End_B(T)ᵒᵖ surjects onto End_S(Q)ᵒᵖ.

For clarity the natural comparison from RHom_S(Q,−) to RHom_B(T,−)
on restricted modules is an isomorphism after restriction of scalars
on the endomorphism side. On each injective S-module I the dual of
sequence (6) in the [finite calculation](2026-12-12-203404-lifting-the-maximal-labels-of-a-length-cutoff-to-the-interval-algebra.md)
presents a sum of copies of D S by terms in H_j, with kernel in H_j.
Use first I=D S and then summands of sums. Maps from T to D S lift
through that presentation by Ext¹_B(T,V)=0, hence kill the L-radical
of T. All induced maps Q→D S are S-linear by the source test.
Also D S∈V, so higher Ext from T vanishes. This proves the comparison
using the same S-injective resolution, naturally on derived maps.
Under the two equivalences X and Y[1] go to ordinary modules by
the tilting tests on V and F. Thus (1) compares ordinary Hom along
a surjection, proving the assertion.

Fix i on the stationary tail. Induct on dimension to lift all
S_i-relative simples to R. The simple case follows from stationarity.
For a nonsimple label Z take a proper nonzero S_i-submodule U of
maximum θ-value. It is in f and Z/U is in t. Any proper nonzero
quotient of U by a nonzero submodule has nonnegative θ-value,
as does every nonzero quotient of that quotient. Strict separation
thus puts all such quotients in t. The dual argument puts every
proper submodule of Z/U in f. This gives an exact sequence

    0 → U → Z → X → 0

with U negative and X positive. Lift both ends by induction.
At all sufficiently late j we have U∈F_j and X∈V_j. Apply (1) to
the underlying B-extension to obtain an S_j-action on Z. The actions
on Z agree over all stages where defined, including S_i, by the
source or target test on its identity. Thus Z lifts uniquely to R.

Finally all maps among the labels are automatically R-linear except
possibly from a negative U to a positive X. A nonzero such map is
monic or epic since otherwise its image is both in t and in f.
In the epic case choose a simple S_i-submodule of its nonzero kernel.
This is an R-submodule by the target test for its inclusion into U.
The induced map from the quotient is R-linear since that quotient
belongs to t. Dually in the monic case take a simple quotient of the
nonzero cokernel. This proves the map assertion. The argument does
not give fullness for arbitrary finite modules.
