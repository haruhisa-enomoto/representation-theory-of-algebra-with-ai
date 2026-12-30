# Thread: Resolving projective–injective counting

Status: campaign paused. Resolving PIC proved/agent (independently audited) for split pairs in every characteristic. General field and Artin cases open.
Mode: full-resolution campaign for arbitrary fields and commutative Artin bases (paused)
Last updated: 2026-12-30T18:31:12+09:00 by Codex /root
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none
Companion threads: `resolving-pic-paper` (char-0 algebraically closed manuscript `paper/resolving-pic/main.tex`) · `resolving-pic-formalization` (all-characteristic split & algebraically closed Lean 4 formalization, Palomar submission `hun1emyo1gtm`)

## Owner direction

On 2026-10-08 the owner asked to name and attack the projective–injective
counting conjecture for contravariantly finite resolving subcategories, in a
new thread. The owner then emphasized natural equivalent module conjectures
and implications as the desired outcome, to identify useful alternatives
after the homological counterexamples. That work began as a directed
investigation, not a full-resolution campaign or a manuscript project.

The owner then requested natural outgoing implications from resolving PIC;
these are included in the present investigation.

The owner also requested comparison with counting for extension-closed,
summand-closed functorially finite module subcategories with exact generators,
and for exact categories whose underlying additive categories are dualizing
k-varieties. These comparisons are part of this thread.

The owner subsequently requested further implications toward a possible paper
on natural conjectures after the homological counterexamples. The resulting
[research framework](FRAMEWORK.md) is a synthesis for that investigation;
manuscript drafting has not been requested.

The owner also requested the reverse implication from resolving PIC to the
classical stable-equivalence simple-count conjecture. The full reverse
implication remains unproved; a compatible repetitive version is equivalent
to PIC as described below.

On 2026-10-11, after a catch-up, the owner authorized a proof attack on resolving
PIC using any of its equivalent formulations. The [campaign mandate](CAMPAIGN.md)
records the exact target, scope and completion conditions. The owner then
reiterated that the requested attack is on resolving PIC itself, rather than
on the comparatively easy resolving-closure consequence of ARC. Manuscript
editing remains outside this authorization.

Owner direction, 2026-10-20, after comparing counting under AR conflations
with the dualizing hypothesis: "Okay attack using AR conflations and AR theories".

Interpretation (agent): pursue AR methods for the original AR-only question
and the existing dualizing/resolving counting target. This does not replace
the full Artin-algebra target with a special case.

The [campaign mandate](CAMPAIGN.md) records the renewed 2026-12-20 direction
to pursue the unrestricted count over a chosen field. The initial proof
target allows arbitrary finite-dimensional complex algebras.

The [joint investigation](CAMPAIGN.md) authorized later on 2026-12-20
seeks a general proof of either resolving PIC or the stable-equivalence
count. The owner has lifted the scheduled review requirement.
The implication from the latter to the former is one-way so far.
The [2026-12-26 direction](CAMPAIGN.md) focuses on resolving PIC,
allows internal agents and calls for equal consideration of proof
and refutation. The [2026-12-27 follow-up](CAMPAIGN.md) asks to
simplify and conceptualize the proof and relax its field assumptions.
The owner then asked for an exact-category-first functorial proof
without a resolving realization, including work over Artin algebras.
The subsequent [direction](CAMPAIGN.md) retains functorial finiteness and
asks for the unrestricted count over commutative Artin bases by any
method, including arithmetic. The calculation of K₀(E) ≅ ℤᵖ can follow.
The [2026-12-30 renewal](CAMPAIGN.md) asks for all fields at minimum
and ideally every commutative Artin base. The owner subsequently paused
the campaign. The [handoff](CAMPAIGN.md#handoff-at-the-pause) records the
remaining gaps.

The working name is **Resolving projective–injective counting conjecture**
(resolving PIC). This is not an established literature attribution.
The finite-count extension-closed question is
[AUS-037](../auslander-questions/status/AUS-037.md).

## Conventions

A is an Artin algebra and mod A consists of finite left modules. Subcategories
are full, additive and summand-closed, with inherited exact structure.
Resolving includes all ambient projectives. Write s(A) for the number of
simple A-modules and |T|_A for the number of nonisomorphic indecomposable
summands of T. Cotorsion-pair completeness always concerns finite modules.
Stable trivial-extension consequences are stated for finite-dimensional
algebras over a fixed field. Follow the
shared transport conventions.

## Current theory map

**Counting theorem.** Over every algebraically closed field, every
contravariantly finite resolving C in finite left modules over a
finite-dimensional algebra A has exactly s(A) nonisomorphic indecomposable
relative injectives. The relative projectives are the ambient projectives.
This holds whenever A and End_A(T) are split, with add T the relative
injectives. The [characteristic-free proof](notes/2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md)
is proved/agent and [independently audited](notes/2026-12-27-154850-independent-audit-of-split-and-algebraically-closed-resolving-pic.md)
(not owner-checked). This meets
the chosen-field scope of the [campaign](CAMPAIGN.md).

[Ordinary functorial right approximations](notes/2026-12-28-081658-functorial-right-approximations-by-extensions.md)
exist over any field for contravariantly finite resolving subcategories by
bounded extension generation and functorial embeddings in injectives.

The [exact approximation functor](notes/2026-12-27-215740-lifting-exact-approximations-over-separable-quotients.md)
exists for every contravariantly finite resolving subcategory when
the ambient algebra has separable semisimple quotient. This includes
all perfect fields. The extension of the lifting argument is proved/agent
without independent audit. The trace comparison still has separate
splitting hypotheses.

In characteristic p, if every residual division center F of A satisfies
[F : k Fᵖ] ≤ p, [exact special approximations](notes/2026-12-30-141958-exact-special-approximations-with-one-inseparable-generator-per-center.md)
exist over a subfield k₀ with k/k₀ finite purely inseparable. This
includes [k : kᵖ] ≤ p. The new lifting result is proved/agent without
independent audit. It leaves the bimodule projectivity and trace steps
open in this generality.

The [radical sequence proof](notes/2026-12-28-085656-lifting-by-pushouts-of-radical-sequences.md)
of claim 152 removes idempotent completeness in the split case. It uses
the criterion that preserving radical sequences suffices for exactness
on a length category. This proof is proved/agent without independent audit.

### Intrinsic proof

In characteristic zero the [short intrinsic proof](notes/2026-12-27-122644-exact-category-counting-from-the-character-formula.md)
uses [ordinary module characters](notes/2026-12-27-122412-trace-symmetry-by-ordinary-module-characters.md).
With both contractions invertible modulo projective bimodule maps,
the numerical trace is twice the dimension of the character space
for M minus the trace of the swap on the character space for M².
This expression is unchanged on passing to the opposite algebra.
Both contractions are available in the application. The proof needs
neither higher homology nor specialization.

A [character formula in all characteristics](notes/2026-12-27-155541-a-character-formula-in-every-characteristic.md)
now gives the same intrinsic route for every split pair. In
characteristic p the powered comparison restricts to module
characters. Changing the residue field identification by Frobenius
compares the opposite rotations, without a finite-field specialization
or a calculation on the radical. The powered closing lemma is still
needed. This alternative proof is proved/agent and postdates the audit.

The [exact-category proof](notes/2026-12-27-115431-an-intrinsic-count-by-the-rank-of-the-exact-category.md)
starts with a dualizing exact k-variety E and an exact projective
generator P. For an algebraically closed field it constructs an
injective cogenerator I and proves |P|=rank K₀(E)=|I|. Split
endomorphism algebras suffice. Projective evaluations and
[presentations with exact kernel](notes/2026-12-27-115259-projective-presentations-of-left-exact-functors.md)
supply the data. Their projection induces isomorphisms on Ext¹
already over a commutative Artin ring. Over the field,
[lifting along the radicals of projectives](notes/2026-12-27-122537-lifting-by-the-radicals-of-projectives.md)
gives a functorial presentation. Comparing the adjoints on add(P⊕I)
then computes the rank, first for E and then for Eᵒᵖ.
This route uses no resolving embedding. The [Artin version](notes/2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md)
constructs I and gives 2 rank K₀(E)=|P|+|I| without a field
assumption. A functorial section can fail over ℤ/p².

### Functorially finite subcategories of length categories

For a full summand-closed extension-closed functorially finite E
in any abelian length category with finite **exact** generators P,I,
[K₀(E) and the exact functor group](notes/2026-12-27-130120-free-exact-grothendieck-groups-in-length-categories.md) are
free of finite ranks summing to p+i. The [filtration argument](notes/2026-12-27-130002-ordered-projective-quotients-and-additive-functions.md)
allows [non-Artinian endomorphism rings](notes/2026-12-27-130609-one-sided-artinian-endomorphisms-under-functorial-finiteness.md).
The [two Cartan indices](notes/2026-12-27-130842-the-two-cartan-indices-of-an-additive-category.md) of the
underlying additive category are r−p and r−i for r=rank K₀(E).
Consequently p=r=i for E with kernels and cokernels and in
[finite type](notes/2026-12-27-130444-bounded-length-and-almost-split-maps-without-a-ground-ring.md). Ambient generators alone
do not enter this argument. The full length-category count is open.

Over arbitrary Artin bases two new calculations of K₀(E) ≅ ℤᵖ
start on the projective side. The first uses
[radical cube zero](notes/2026-12-27-134913-the-exact-grothendieck-group-at-radical-cube-zero.md) for End(P).
The second assumes that the sizes of all
[words in syzygy and its left adjoint](notes/2026-12-27-134948-the-exact-grothendieck-group-for-bounded-words.md)
are bounded separately for each starting object. Both are proved/agent.
In each case the injective count follows from the group calculation.

The [integral trace formula](notes/2026-12-27-130400-integer-matrices-from-presentations-without-functorial-lifts.md) over
arbitrary Artin bases requires no functorial lifting. The matrices
are computed from simple presentations and
[almost split maps](notes/2026-12-27-130851-redundant-injectives-from-left-almost-split-maps.md). The remaining equality of
traces is equivalent to counting. The
[homotopy quotient equivalence](notes/2026-12-27-130851-relative-translation-on-two-homotopy-quotients.md) and
[stable trace calculation](notes/2026-12-27-130609-cyclic-traces-on-both-stable-categories.md) do not by
themselves cancel the infinite lists of indecomposables.

The [numerical adjunction](notes/2026-12-27-134948-an-integral-numerical-adjunction-on-finite-modules.md) on all finite modules gives
[boundary formulas](notes/2026-12-27-134948-a-boundary-formula-for-the-difference-of-the-traces.md), a
[cut formula](notes/2026-12-27-134948-the-grothendieck-rank-at-a-finite-cut.md) and
[one-sided rank tests](notes/2026-12-27-134948-one-sided-rank-tests-by-simple-subquotients.md) for p−r.
[Reordering the simple quotients](notes/2026-12-30-161440-reordering-simple-quotients-inside-a-resolving-class.md)
proves r≤p under a vanishing test on the projective and injective
generators. The finite selection of tests works even over infinite
residue fields. The general vanishing of p−r remains open.

[Adding first syzygies and cosyzygies](notes/2026-12-30-164809-adding-first-syzygies-and-cosyzygies-to-the-two-boundaries.md)
identifies i−p with the number of nonprojective types in ΩI minus
the number of noninjective types in ΣP. The two enlarged lists have
isomorphic split Grothendieck groups even without dualizingness.

The [Cartan reduction](notes/2026-12-27-143936-decreasing-the-cartan-nullity-by-single-projective-tests.md) of
/root/fresh shows that it suffices to exclude a counterexample with
nonsingular ambient Cartan matrix and more injectives than projectives.
The [Galois version](notes/2026-12-27-143936-simultaneous-minimum-cartan-nullities-over-a-galois-extension.md) minimizes
the nullity on each rational isotypic component separately.

### Module proof and the common trace theorem

- [Cotorsion pairs of exact functors](notes/2026-12-27-112618-cotorsion-pairs-in-categories-of-exact-functors.md) give exact
  sequences G→F→Id and Id→E→H with F,H in the resolving class C
  and G,E in its right perpendicular V. The values EF(S) on simples
  generate the core C∩V=add T. Its objects are the relative injectives.
- [Adjoints on a finite additive category](notes/2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md)
  have the same integral characteristic polynomial under the
  contraction hypothesis of claim 147. Over a finite field, the
  [cyclic calculation](notes/2026-12-27-113845-powered-traces-by-cyclic-repetition.md) of /root/hom
  uses the [partial traces](notes/2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md)
  of /root/winding to compare traces of lifted pʳ-th powers modulo
  pʳ⁺¹. [Nilpotent cyclic words](notes/2026-12-27-113838-the-radical-by-cyclic-words.md) of /root
  remove the radical. This proves integer equality in every
  characteristic by finite specialization. No higher homology is needed.
  The [perfect-cone theorem](notes/2026-12-27-112442-the-perfect-cone-trace-theorem.md)
  allows a weaker contraction hypothesis. The
  [all-characteristic extension](notes/2026-12-27-120159-integer-traces-for-a-contraction-with-perfect-cone-in-all-characteristics.md) of /root/winding
  uses topological Hochschild homology for that additional generality.
- [Apply adjoint traces](notes/2026-12-27-112842-adjoint-traces-and-counting-by-two-approximations.md) to F on
  add(A⊕T) and dually to E. For each of G,H the trace on the core
  equals its trace on composition classes. This also holds for EF,HG
  since they take values in the core. The identity
  EF−HG=Id+G+H on both groups gives the count.
  The [earlier proof](notes/2026-12-27-104752-resolving-projective-injective-counting-in-characteristic-zero.md)
  uses the restriction construction of /root/fresh or exact precovers
  and the rank formula.

### Consequences and limits

In this field scope the [equivalent formulations](CLAIMS.md#4-equivalent-resolving-dualizing-exact-and-good-wakamatsu-counting-conjectures)
are theorems. Every **good** Wakamatsu tilting module has s(A)
summand types. A dualizing exact category with an exact projective
generator has an exact injective cogenerator with the same number
of types. Goodness requires a complete pair in finite modules.
The argument does not extend to arbitrary Wakamatsu tilting modules.

For a functorially finite extension- and summand-closed module
subcategory, [finiteness of either count](notes/2026-12-27-160559-when-relative-projectives-have-a-generator.md)
supplies both exact generators. Thus [AUS-037](../auslander-questions/status/AUS-037.md)
holds over algebraically closed fields in every characteristic.
Even without finiteness, [ENO-047](../enomoto-questions/STATUS.md#eno-047)
holds there since two infinite counts are both countably infinite.

[Self-orthogonal modules with resolving approximations](CLAIMS.md#6-resolving-pic-bounds-self-orthogonal-modules-admitting-resolving-approximations)
satisfy the summand bound. [Comparable projectives and injectives](CLAIMS.md#7-resolving-pic-forces-comparable-projectives-and-injectives-to-coincide)
coincide. In particular a contravariantly finite left perpendicular
to A equals Gproj A. These implications concern the stated approximation
hypotheses. [Dimension symmetry](CLAIMS.md#9-dualizing-dimension-symmetry-is-equivalent-to-good-wakamatsu-tilting)
and the [general stable simple-count problem](../stable-simple-rank/LEDGER.md)
remain separate. Counting follows for the compatible repetitive
equivalences of claim 4. The converse to the stable implication of
claim 5 is open.

Over an algebraically closed field the permutations on projective
and core types have the same cycle lengths for a pair-preserving
linear automorphism of finite order invertible in the field.
The [consequences note](notes/2026-12-27-110111-geometric-counts-linear-actions-and-cartans.md) also excludes the parity witness,
computes the transported graded Cartan determinant when the pencil
is regular and answers the finite perpendicular test for the five-simple
semibrick algebra.

### Other base fields and Artin algebras

The [campaign](CAMPAIGN.md) includes finite fields and ℝ.
Both general cases remain open. [Prime-field specialization](notes/2026-12-27-153223-prime-field-specialization-and-unramified-lifting.md)
preserves the two conjugation permutations of a real pair over
arbitrarily large prime fields with p ≡ 3 mod 4. In fixed dimension,
lifting back gives a comparison between characteristic zero and
sufficiently large residue characteristics. Further sufficient
conditions use [modular Cartan kernels](notes/2026-12-27-153253-modular-cartan-tests-for-galois-descent.md)
or [forms of split pairs](notes/2026-12-27-153253-forms-of-split-resolving-pairs.md).
The [real fixed-label bounds](notes/2026-12-27-153253-real-and-quaternionic-fixed-labels.md)
separate real and quaternionic types.

The [ordinary determinant test](notes/2026-12-27-154023-ordinary-cartan-determinants-and-prime-power-orbits.md)
gives equality over ℝ if either ordinary Cartan determinant is odd,
and over a finite field when all center degrees on one side are ones
or prime powers and that side's determinant is nonzero and coprime
to those degrees. The
[prescription of both maps](notes/2026-12-27-153802-prescribing-projective-classes-and-evaluation.md), [finite-field bounds](notes/2026-12-27-153802-sharp-bounds-at-a-smallest-cyclic-discrepancy.md)
and [real normalization](notes/2026-12-27-153803-integral-normalization-for-real-labels.md)
describe constraints and limitations of these matrix arguments.
The unequal numerical example has no known categorical realization.
Over finite fields the [ordinary determinant bound](notes/2026-12-27-154328-the-least-ordinary-cartan-determinant-over-finite-fields.md)
is sharp after doubling and replacement, using independent integral
changes of basis on the two ends.
The [joint test](notes/2026-12-27-154543-a-joint-real-and-prime-field-test.md) reduces a real failure to quadratic permutations
over a positive-density set of prime fields with prescribed ordinary
and geometric Cartan cokernels. The [convolution calculation](notes/2026-12-27-154557-convolution-idempotents-and-descent.md),
[free-product obstruction](notes/2026-12-27-154557-a-free-product-obstruction-to-descent.md) and [split test](notes/2026-12-27-154557-a-split-test-for-a-nonsplit-simple.md)
leave the descent of the count open.

- With B=End_A(T)ᵒᵖ, if either semisimple quotient is separable
  then A and B have the same number of geometric simple types.
  This gives the count over k when every center on the two lists
  has separable degree one. The [Galois bounds](notes/2026-12-27-114238-multiplicity-bounds-on-galois-characters.md)
  of /root/fresh and /root give counting over all extensions if
  for either geometric Cartan matrix D the sum ker D + ker Dᵗ
  is multiplicity-free as a rational Galois module. This includes
  nonsingular D. In general geometric counts do not count orbits.
- The [exact ideal quotient](notes/2026-12-27-120140-ideal-quotients-of-exact-categories.md), based on the
  [image ideal](notes/2026-12-27-115959-image-ideal-quotients-and-the-characteristic.md) of /root/hom, preserves the
  discrepancy by residual division ring. For a local Artin base with
  perfect residue field of characteristic p, this gives the same sum
  of center degrees on the two lists when A/ann_A(p) has finite
  representation type. In particular it gives counting when the original
  centers have equal degrees, even for some mixed-characteristic bases.
- [Diagrams with one prescribed composite](notes/2026-12-27-143936-dualizing-diagrams-with-one-prescribed-composite.md)
  preserve the difference over Artin rings. The
  [saturation obstruction](notes/2026-12-27-143936-a-saturation-obstruction-for-one-relation-diagrams.md)
  concerns one candidate for subsequent reduction of the characteristic.
- Over other fields and Artin bases the [finite-field and finite-ring
  reductions](CLAIMS.md#30-perfect-field-and-perfect-residue-artin-pic-reduce-to-finite-fields-and-rings)
  preserve nonvanishing under their stated hypotheses. Available counting
  theorems include [Jordan–Hölder](CLAIMS.md#31-jordanhölder-forces-resolving-projectiveinjective-counting),
  [finite torsionless type](CLAIMS.md#45-finitely-many-torsionless-types-imply-counting),
  [positive gradings](CLAIMS.md#46-counting-over-nonnegatively-graded-algebras),
  [semisimple factorization of stable syzygy](CLAIMS.md#134-a-semisimple-factorization-of-stable-syzygy)
  and [bounded syzygies under separability](CLAIMS.md#136-counting-with-bounded-syzygies).
  Claims 97 and 145–146 give additional restrictions on finite-field
  examples via the first perpendicular approximations.

## Durable claims

The [catalog](CLAIMS.md) records the full statements and evidence.
Claims 147–151 contain the trace theorems, the count and its equivariant
consequences. Claims 152–155 give the intrinsic exact-category argument
and the quotient criterion.
Claim 53 records the family theorem. The
[earlier route index](notes/2026-12-27-110248-earlier-approaches-to-resolving-counting.md)
preserves the connections between approaches before the proof.

## Current opportunities

- The full Artin count asks for vanishing of the Cartan index or
  equality in the integral trace formula. For the length setting
  it suffices to compare the two indices. The
  [preabelian quotient](notes/2026-12-27-130609-the-preabelian-quotient-by-a-cotorsion-pair.md) gives a source of
  additive categories with zero index.

- For nonsplit pairs compare Galois orbits on geometric types.
  The equality of total dimensions and the bounds of claim 151
  leave multiplicities in singular Cartan kernels. Inseparable
  scalar extension also needs care when both quotients are inseparable.
- For the full Artin question the finite-ring case and imperfect residue
  fields remain relevant. An [exact additive functor from mod(ℤ/p²)](notes/2026-10-21-033841-finite-ring-to-field-exact-functor-obstruction.md)
  to a field-linear exact category necessarily vanishes.

## Boundaries

The [exact-category framework](FRAMEWORK.md) distinguishes the counting
and dimension questions. Neither AR conflations alone nor arbitrary
Hom-finite exact categories with two finite generators are covered by
the dualizing argument. [AR boundaries](CLAIMS.md#19-ar-boundaries-control-functor-tails-and-split-singularity-groups)
and the [infinite radical](CLAIMS.md#20-the-infinite-radical-between-exact-generators-detects-infinite-type)
remain relevant outside the theorem. A fixed core can occur in several
complete pairs. Failure of approximation finiteness in one canonical
resolving category does not rule out the others.
