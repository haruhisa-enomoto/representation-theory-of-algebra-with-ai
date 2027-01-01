# All Auslander–Reiten cutoffs on one algebra with correct halting answers

Date: 2027-01-01T10:22:54+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let T be a computably axiomatized extension of ZFC. Write T⁺ for T
with all true Π⁰₁ arithmetic sentences added, and assume T⁺ consistent.
Thus all models used here give the correct answer to every ordinary
halting question on standard data. See [the logical argument](2027-01-01-102118-independence-with-all-ordinary-halting-questions-settled-correctly.md).
One may simultaneously take any uniformly computable list of such
theories with this hypothesis for each.

## 1. Result

All modules in the questions are finitely generated. For one side of
a finite-dimensional algebra A define c as the least n≥0 at which
the following implication fails, using ∞ if it never fails.

    Extⁱ(M,M⊕A)=0 for every i>n   ⇒   pd M≤n.                          (1)

A failure has infinite pd, by the last regular Ext of a module of
finite positive pd. Thus ARC means c≠0 and GARC means c=∞. Write g
for the same minimum restricted to Gorenstein-projectives. The
following letters here denote **failures**.

* W. Some M with all positive regular Ext zero is not Gorenstein-projective.
* S. Some nonzero M has Extⁱ(M,A)=0 for every i≥0.
* G. Some simple has the same vanishing.

Thus their absences are weakly Gorenstein, Strong Nakayama and
Generalized Nakayama, respectively.

There is **one connected algebra over 𝔽₂** for which all the
following choices are jointly consistent with T⁺.

* Choose any g in {0,1,2,…,∞}, common to the two sides.
* On each side separately choose c in the same range and choose
  the two truth values S,W, subject just to

      S ⇒ W,         c≤g,          c<g ⇒ W.                            (2)

* G is provably false on both sides. Alternatively one can fix its
  value on either side before building the table. Require also G ⇒ S.

There are no omitted restrictions. With g=∞ prescribed in advance
the algebra can be made CM-free on both sides, so all its finite
Gorenstein-projectives are projective. A separate **symmetric**
connected algebra admits every g=c. These versions use free integral
tables and the prescribed answers can hold over **all fields at
once**. The theory-dependent input is finite program code.

For example with the CM-free version and G absent, disregarding the
exact number at a finite positive c gives **seven** choices per side.
If W is absent all tests pass. If W occurs, choose S freely and
choose any of the three possibilities c zero, finite positive,
infinite. This gives 49 simultaneous answers even with all ordinary
halting answers fixed. G is necessarily settled by T⁺ on any
specified finite-field table. Indeed there are only finitely many
simples, and a nonzero Ext in some degree for one of them is a
halting test. With only consistency of T and without adding true
Π⁰₁ statements the [100 possibilities of Claim 10](2027-01-01-100525-finitely-generated-modules-and-simultaneous-independence-over-zfc.md)
allow G to vary too.

In ordinary mathematics the default construction with no G has no
S or W, and c=g=∞. Thus in this construction it is the *existence*
of homological counterexamples on a fixed algebra that can require
nonstandard sizes. There is no change of any standard calculation
on any specified finite module.

## 2. Ingredients

Regular duality on Gorenstein-projectives interchanges the sides
and preserves positive self-Ext by dualizing complete resolutions.
Every nonzero Gorenstein-projective embeds in a projective. If W
is absent, taking the nth syzygy of a counterexample to (1) gives
a Gorenstein-projective with the required self-Ext vanishing
above n. In fact first shift the source to ΩⁿM and then use the
syzygy sequences in the target with regular vanishing. These
arguments prove necessity of all the restrictions, including
G ⇒ S. See [the join and necessity proofs, §§2–3](../../auslander-reiten-counterexample/notes/2026-12-24-171925-prescribing-homological-failure-sets-on-both-sides-at-once.md).

We use the following interface of [selection](../../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md),
[the integral construction](../../auslander-reiten-counterexample/notes/2026-12-24-161032-one-multiplication-table-for-selection-in-all-characteristics.md)
and [the calculation for the ten rows](../../representation-at-infinity/notes/2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md) by Codex
/root at proved/agent status. The fixed starting algebra is given
by [the finite preparation in §4](2027-01-01-100525-finitely-generated-modules-and-simultaneous-independence-over-zfc.md).
For an input finite algebra C impose the allowed invertibility
tests on modules by a computable print stream, and optionally
vanishing at specified vertices. Let 𝒟 be the bounded derived
objects whose cohomologies pass all tests.

* In the ordinary output the singular objects with bounded derived
  regular dual identify with 𝒟 on the left, and are zero on the
  right. The algebra is CM-free by the shift argument of the
  ten-row proof. Hence W on the left is precisely 𝒟≠0. The cutoff
  c on the left is the minimum bound on positive self-map degrees
  of a nonzero X in 𝒟. Indeed the full subcategory with positive
  regular vanishing modulo projectives preserves all positive Ext
  in the singularity category, and any such X can be shifted to
  give such a module. For the converse take ΩⁿM as above.
* With empty list of shifts, modules of infinite grade on the left
  are exactly the passing modules, inflated from C. With list {1}
  there are none, since a degree-zero nonzero input has also a
  nonzero component in degree −1. Neither list changes 𝒟 or c.
* In the symmetric output a nonprojective with eventually zero
  self-Ext reduces to a nonzero X in 𝒟. If the extreme cohomology
  degrees of X are l,u then for j>u−l its stable self-maps in
  degree j agree with those of X. This follows from
  [the exact sequence (3)](../../representation-at-infinity/notes/2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md) since the adjacent
  terms involve duals of self-maps below l−u. Each passing
  module is realized with its positive self-Ext by inflation.
  Off the subcategory in that calculation, all sufficiently
  high self-Ext groups of a nonprojective are nonzero.

We describe how to turn events ∃a ∀b R(a,b) with ordinary computable
R into inputs for this interface. In particular [§§2–3 of the
logical argument](2027-01-01-102118-independence-with-all-ordinary-halting-questions-settled-correctly.md) permit a prescribed legal tuple
from a single oracle program, using only ordinary enumerations to
build the algebras.

## 3. A piece with first failure at zero or one

Use [the six-vertex cycle algebra, §§1–5](../../representation-at-infinity/notes/2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md).
It has three layers of two vertices, with arrows between successive
layers, radical cube zero and global dimension at most two. Modules
passing the initial tests have the same dimensions (e,b) on each
layer, with e>0 for every nonzero such module. Write u₀,z₀ for the
first vertex of the first and last layer respectively.

For an event as above, take a stream finite exactly on that event.
Print one more of the return tests in order each time. We only need
one unparameterized list. In the cited §5 simply use the original
tests (2) or take the scalar specialization at a single index.
If the stream is infinite no nonzero module passes. For a finite
stream of length t there is a passing exceptional module P_t, with
e=1. No nonzero passing module is simple since its links are
isomorphisms between the three layers. This gives cutoff **zero**
when the event holds, and empty selection otherwise.

For cutoff **one** add two free arrows u₀→z₀. There are no paths
extending them. Use exactly the old tests, leaving their actions
unrestricted. A homological detail is needed to exclude exceptional
*complexes* in the new selection.

For two passing modules U,V over the old algebra C with respective
layer dimensions (e,b),(e′,b′), their Euler form satisfies

    χ_C(U,V) ≤ ee′.                                                   (3)

Indeed polarizing the arrow and relation **count** in §4 of the
six-vertex proof, with sources on U and targets on V, gives

    ee′ + bb′ − (e+b)(e′+b′) − 4bb′ − (eb′+be′)
                         + (e+2b)(e′+2b′) = ee′.

The links have already been accounted for in the first two terms.
Each auxiliary definition cancels its letter. The number of minimal
relations is bounded above componentwise by the listed relations.
This uses the bilinear count itself, without presuming symmetry of
the Euler form.

Write C′ for the enlarged algebra and restrict X to C in the next
formula. There is a triangle

    RHom_{C′}(X,X) → RHom_C(X,X)
       → RHomₖ(X_{u₀},X_{z₀})² → .                                   (4)

For instance use the normalized relative bar over the vertex fields.
A word involving a new arrow can only have length one, since its
source is a source and its target a sink. Thus the cochains supported
on those arrows are the shifted last complex, with quotient the
old cochains. The connecting map on unshifted derived maps is the
pair of differences of composites with the two arrows.

For a selected nonzero X write l,h for the extreme cohomology
degrees, w=h−l. We claim a self-map in some degree **greater
than w**. If this holds on restriction to C, (4) lifts it since
the last term vanishes above w. Otherwise let U=H^l X, V=H^h X,
restricted to C. Both Ext²_C(U,V) and Ext¹_C(U,V) vanish.
Indeed in the cohomology spectral sequence with terms

    E₂^{p,q} = ⊕_i Ext_C^p(H^i X,H^{i+q} X)

the positions (2,w) and (1,w) have no incoming or outgoing
differentials by q≤w and global dimension ≤2. They survive to
the corresponding positive total degrees. Consequently by (3)
dim Hom_C(U,V)≤ee′. In degree w the middle-to-last map in (4)
factors through this space, since on the two vector spaces it
uses only the map from bottom to top cohomology. But the target
has dimension 2ee′. The nonzero cokernel gives the desired
self-map in degree w+1.

Conversely P_t with both new arrows zero has no self-maps above
degree one by (4), and does have one in degree one. This proves
the precise cutoff, even on the symmetric output by §2.

## 4. A piece with no finite failure

For the S and W choices one also needs a nonempty selection whose
nonzero complexes never have eventual self-map vanishing. Here is
a small modification of the six-vertex input. Keep the old tests
and add a seventh vertex v, arrows u₀→v→z₀ and a loop at v. Kill
all products of two arrows through v. Require cohomology zero at v.
Again the selection is nonempty precisely for a finite stream and
contains no simple modules.

Write P_i for a left vertex projective and L_v for the new simple.
We have ΩL_v=L_v⊕P_{z₀}. If X is a nonzero selected complex then
RHom(P_v,X)=0. The triangle for this syzygy gives

    Hom(L_v,X[j]) ≅ Hom(L_v,X[j−1]) ⊕ H^{j−1}(X)_{z₀}.

Hence these spaces are nonzero for all sufficiently large j.
Moreover X cannot be perfect. If its bounded minimal projective
complex existed, restrict to v. The result is acyclic over the
loop algebra k[ε]/ε². The P_{u₀} summands form a subcomplex with
zero differentials because u₀ is a source and the complex is
minimal. There are nonzero such terms since X has nonzero
cohomology at u₀. On restriction these terms are copies of the
simple at the loop. The quotient complex consists of free modules
from P_v. This would make a nonempty finite sum of shifts of the
loop simple perfect, impossible by its periodic resolution.

Finally, after two syzygies of a module only semisimple terms
at v and the last layer remain. Indeed a first syzygy is supported
at the middle and last layers and v, and the radical of their
projectives is semisimple with precisely these possible terminal
supports. For a bounded complex take a sufficiently early cut in a
bounded-above projective resolution, leaving a module up to shift
and a bounded projective part, and then take two more syzygies.
It follows that X agrees with a nonzero sum of shifts of L_v up
to a perfect cone, discarding the last-layer projectives. Maps
out of the perfect parts to X[j] vanish for j large. The displayed
recursion therefore gives positive self-maps of X in all
sufficiently high degrees. This proves the claim.

## 5. All the larger numbers on a single piece

For numbers m≥2 use [the last-extension construction,
§§1,3–5](../../auslander-reiten-counterexample/notes/2026-12-24-170729-prescribing-the-last-nonzero-self-extension.md)
with no parameters. Here are the exact choices. Index the
construction by candidate transcripts for return of a valid tuple
requiring such an m on this piece. The output m of a candidate
can be read by an ordinary finite test. Use 2 for a malformed
candidate and reject it. At each index use no unknowns and no
field constraints. Upon any finite refutation of that transcript
print the impossible test 0≠0 there. Thus a qualifying index is
exactly a correct transcript. All qualifying indices for the
piece have the same m, by determinism.

In the ordinary version impose also the single-module tests of
[§§5–6 of the assembly proof](../../auslander-reiten-counterexample/notes/2026-12-24-171925-prescribing-homological-failure-sets-on-both-sides-at-once.md).
In this specialization they exclude each rejected cycle size on
the first block by invertibility on the corresponding complement
of its return projection, as well as imposing the initial size
and instruction tests. Hence no nonzero module passes if there
is no qualifying index. An accepted single-size witness passes
them. By the cited calculation a nonzero selected complex with
eventually vanishing self-maps has its last one exactly at
w+m with w the difference of its extreme cohomology degrees.
An accepted index gives a module with last degree m. Thus this
piece gives that cutoff when requested, and otherwise has empty
ordinary selection. On the right the ordinary piece has no
nonzero singular object of bounded regular dual. For the symmetric
version the same last-degree calculation suffices.

## 6. Putting all the choices in one table

Use a single address of the oracle proof search and decode its
output as any proposed valid tuple of §1, with symbols for ∞.
If there is no valid output take g=c=∞ and G=S=W absent, except
for sides with G fixed present where S and W must also be present.
Every request for a piece below, apart from fixed choices, is a
positive assertion of existence of a correct transcript with a
decidable output condition, hence has the enumeration required.

On each side make the following separate ordinary pieces.

* Request the zero, one or variable ≥2 piece when W holds and c
  is the corresponding finite number. Use shift list {1}, so
  no infinite-grade module comes from these pieces.
* Request the piece of §4 with shift list {1} when W holds, and
  a second with empty list when S holds. The second contributes
  no infinite-grade simple.
* If G is fixed present, include unconditionally the third
  small input of [the ten-row proof, §§1–2](../../representation-at-infinity/notes/2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md) with
  empty list. It forces G,S,W and has no finite failure. In
  this case one may omit the two pieces of the preceding item.

Thus the ordinary cutoff is c when W holds and ∞ otherwise. W,
S and G are precisely the requested failures. For a symmetric
piece use the product of the three cutoff inputs of §§3 and 5
with separate tests according as g is zero, one or a finite m≥2.
Use all three as inactive when g=∞. Tests on separate factors
have their own projective shapes, and streams are interleaved.
A selected complex splits componentwise before the stable lift.
If a nonzero component has self-maps in arbitrarily high degrees
this persists. Otherwise for the activated input the extremal
calculation in §§3,5 applies. In the ≥2 piece with no qualifying
index there is no nonzero component with eventually vanishing
self-maps, so it cannot lower a cutoff. This realizes g as the
symmetric cutoff.

Finally use [the triangular joins, §§3,7](../../auslander-reiten-counterexample/notes/2026-12-24-171925-prescribing-homological-failure-sets-on-both-sides-at-once.md).
First join ordinary pieces for each side, then join to the opposite
assembly for the other side, then include the symmetric contribution.
Use the old isolation sink idempotent tensored with the input
identity at the first ordinary piece. It kills the selected
complexes on restriction. For the added ordinary pieces use the
unit on the opposite side, which has empty selection there. For
the two-side join use the two isolation idempotents, and use the
unit on the symmetric piece, which has no nonzero object of zero
derived regular dual. The join decompositions there take unions
of the failures and minima of cutoffs **also at 0 and 1**, by
formula (3) there. In particular the ordinary cutoff combined with
g gives exactly c by (2). For the CM-free version omit the symmetric
piece. The indicated rows for joining are free integrally.

All the new inputs have split nilpotent arrow ideals and the
vertex lattices as generators, or the free presentations of §5.
The integral selection theorem thus applies, with all choices
read by ordinary finite programs. Section 2 of the logical argument
gives consistency of each tuple in the indicated theory, completing
the proof.

## 7. A further comparison

For a separate table one can ask for the **minimum dimension** of
a counterexample when it exists. Apply [the exact-size proof](../../representation-at-infinity/notes/2026-12-24-154357-the-smallest-counterexample-can-count-every-output-of-a-program.md)
to the ordinary stream of §3 of the logical argument, counting a
new distinct label at each print. Use the integral selection with
its size condition. For a stream of length t<∞ the smallest ARC
witness has dimension 3(t+1), as does the smallest nonzero
infinite-grade module in the ordinary output. The symmetric output
has the same minimum for nonprojectives with zero or eventually
zero self-Ext. For t=∞ all those lists are empty. With an oracle
halting event as trigger, existence of those witnesses is
independent of T⁺. In any model admitting one the least dimension
is greater than every standard integer, since each standard number
of distinct prints is verifiable. This is consistent with *every
specified standard finite module* being correctly recognized by
that model.
