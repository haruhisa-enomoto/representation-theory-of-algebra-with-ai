# Thread: Proj=Inj conjecture

Status: parked / legacy (universal `PIC_all` refuted over every field by `hexagon:2612.03817v1` / `PALOMAR-2026-12-24-000158`; good-Wakamatsu / resolving PIC branch owned by `resolving-pic`)
Active mode: none; superseded by all-field refutation and `resolving-pic`
Last updated: 2026-12-30 (all-field refutation & resolving-pic sync)
Claim catalog: CLAIMS.md
Question-list overview (ENO-002 and ENO-005): [Enomoto questions](../enomoto-questions/LEDGER.md)

## All-field & audited external resolutions

**Unrestricted `PIC_all` is refuted over every field** (including all finite fields): by [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) Theorem C / [`PALOMAR-2026-12-24-000158`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000158&version=1) (`auslander-reiten-counterexample:1`), over every field `k` the symmetric trivial extension `S_k` has a nonprojective 1-dimensional self-orthogonal module `M_k`, so `basic(S_k^op ⊕ M_k)` is a Wakamatsu tilting right module with `|basic(S_k^op ⊕ M_k)| > |S_k^op|` (dualizing via `proj-inj:1` gives negative defect; `(S_k^op ⊕ M_k)^⊥` refutes exact-category `PIC`; `Γ_k^op` has undersized projective-injective Wakamatsu module `W`). Earlier witness over `k = F₂(q,H₁,H₂)` in the [Oct 7 audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md).

**Positive resolution of the good-Wakamatsu / resolving branch:** Over every **algebraically closed field** and for every **split pair** in every characteristic, good Wakamatsu tilting modules (equivalently contravariantly finite resolving subcategories) satisfy `|T| = |A|` ([`resolving-pic:148, 154`](../resolving-pic/CLAIMS.md), `proved/agent`, independently audited; Lean 4 formalization submitted to Palomar as `hun1emyo1gtm` in `resolving-pic-formalization`). Only general nonsplit / Artin-algebra good-Wakamatsu PIC remains open, owned by [`resolving-pic`](../resolving-pic/LEDGER.md).

## Owner direction

Prove or disprove the Proj=Inj conjecture in a full-resolution campaign. The
owner explicitly authorized this dedicated thread.

On 2026-07-21 the owner paused the campaign because the general conjecture is
presently too hard. That historical target now has the external refutation above; the thread is parked until the
owner resumes it. See the
[`parked campaign handoff`](notes/2026-07-21-090041-parked-campaign-handoff.md).

The exact target is `PIC_all` for Artin algebras: if `A` is an Artin algebra
and `T` is a basic finitely generated right Wakamatsu tilting `A`-module, then
`|T|=|A|`, where `|M|` is the number of non-isomorphic indecomposable direct
summands and `|A|` is the number of isomorphism classes of simple right
`A`-modules. See [`CAMPAIGN.md`](CAMPAIGN.md).

## Conventions

- Modules in this thread are finitely generated right modules, matching
  Enomoto, arXiv:2301.13498v2. Left-module statements are transported through
  the opposite algebra only when stated.
- `T` is Wakamatsu tilting when it is self-orthogonal and admits an infinite
  `add(T)`-coresolution of `A` whose successive images lie in `^perp T`;
  equivalently, its Auslander--Reiten category `Y_T` contains `D(A)`.
- `|M|` is computed after replacing `M` by a basic representative.
- `PIC(A)` is the fixed-algebra assertion; `PIC_all` is its universal
  assertion over Artin algebras.

## Current theory map

The exact primary formulation is Enomoto, arXiv:2301.13498v2, TeX lines
993--1032. The established implications and equivalent-strength formulation
are owned by
[`homological-implications:19`](../homological-implications/CLAIMS.md#19-boundedness-projinj-and-maximal-self-orthogonal-branch):

```text
BC_all -> PIC_all -> GNC_all
                `-> ARC_all

PIC_all <=> every extension- and summand-closed exact subcategory of mod A
            with an Ext-progenerator P and Ext-injective cogenerator I
            satisfies |P|=|I|.
```

The reverse half of the exact-category reformulation may replace `A` by an
endomorphism algebra, so it is equivalent only at universal level. Enomoto's
counting proof establishes PIC when the relevant category has finitely many
indecomposables; in particular PIC holds for representation-finite Artin
algebras. These are starting facts, not new results of this campaign.

For a Wakamatsu tilting module define its rank defect by
`d_A(T)=|T|-|A|`. Wakamatsu duality changes the algebra to
`End_A(T)^op` and negates the defect. Consequently `PIC_all` is equivalent
to the one-sided assertion `d_A(T)>=0` for every Wakamatsu tilting module;
every counterexample can be oriented as a negative-defect one. Compatible
triangular `p`-gluing has additive defect, so it cannot produce a first
counterexample from defect-zero components.

The exact-category formulation is forced whenever the category has any
finite higher-kernel structure containing its projectives: Enomoto's
classification then identifies it with a cotilting perpendicular category,
where the ranks agree. A counterexample must therefore have genuinely
infinite resolution behavior; every generator inside its associated
Wakamatsu category has an endomorphism algebra of infinite global dimension.

For a self-injective Artin algebra `A`, fixed `PIC(A)` is equivalent to the
second Tachikawa conjecture `TC2(A)`: every self-orthogonal `A`-module is
projective. Thus the self-injective restriction already contains a major open
problem; it is not an easier residual class.

There is also a finite homological filter: if the Wakamatsu bimodule is
tau-rigid on both sides, equivalently has projective dimension at most one on
both sides, the two standard tau-rigid summand bounds force rank equality. A
nonzero defect forces non-tau-rigidity on its positive-defect side. Wakamatsu
duality does not itself supply tau-rigidity on the opposite side.

For a good Wakamatsu module, the degree-shift action on the stable
Grothendieck group of the repetitive algebra gives a Cartan-polynomial
invariant. Its determinant breadth proves the one-sided lower bound whenever
the base Cartan matrix is nonsingular. Nonsingularity for both the base and
endomorphism algebras forces equality. Thus a negative-defect good witness
must be based on a Cartan-singular algebra.
When the repetitive Cartan determinant polynomial is nonzero, reciprocity
forces the defect of a good Wakamatsu module to be even. This does not extend
the rank bound through every singular case: there are algebras with
arbitrarily many simples whose entire shift-equivariant stable repetitive
Grothendieck module vanishes.
The full stable-category version has a precise external hardness boundary:
the stable-equivalence Auslander--Reiten conjecture would force equality of
the simple counts of the two trivial extensions and hence prove PIC for every
good Wakamatsu module. The Wakamatsu equivalence has extra degree-shift
compatibility, but no checked theorem here turns that extra structure into
unconditional simple-count invariance.

There is a further unconditional local class: if `A` is local with
`rad(A)^2=0`, every self-orthogonal module is projective or injective. Hence
the boundedness conjecture and PIC hold for `A`. A local side of a witness
must therefore have Loewy length at least three.

Over a split field this local exclusion reaches all composition lengths at
most four. For radical layers `(1,2,1)`, the multiplication pairing has rank
two, giving Hoshino's local self-injective radical-cube-zero class, or one of
two rank-one normal forms. Direct syzygy and commutator-cokernel arguments
exclude both rank-one forms. Thus the split local side of a witness has
composition length at least five.

For the self-injective route, Hoshino's 1989 theorem gives a larger positive
class: over an algebraically closed field, every self-orthogonal module over
a basic connected self-injective radical-cube-zero algebra is projective.
Thus both boundedness and PIC hold throughout that class.

## Durable claims

Exact statements and evidence are in [`CLAIMS.md`](CLAIMS.md):

- [`proj-inj:1`](CLAIMS.md#1-wakamatsu-defect-reversal-and-the-one-sided-form-of-pic):
  Wakamatsu duality negates rank defect, and universal PIC is equivalent to
  either universal one-sided defect bound (`proved/agent`).
- [`proj-inj:2`](CLAIMS.md#2-defect-additivity-for-triangular-wakamatsu-gluing):
  compatible triangular `p`-gluing adds the component defects
  (`proved/agent`).
- [`proj-inj:3`](CLAIMS.md#3-higher-kernels-force-projinj-rank-equality):
  finite higher-kernel structure forces cotilting and rank equality; every
  generator associated to a witness has infinite-global-dimension
  endomorphism algebra (`proved/agent`).
- [`proj-inj:4`](CLAIMS.md#4-self-injective-projinj-is-the-second-tachikawa-conjecture):
  for self-injective `A`, fixed `PIC(A)` is equivalent to `TC2(A)`
  (`proved/agent`).
- [`proj-inj:5`](CLAIMS.md#5-two-sided-tau-rigidity-forces-projinj-rank-equality):
  two-sided tau-rigidity forces rank equality, and positive defect forces
  projective dimension greater than one on that side (`proved/agent`).
- [`proj-inj:6`](CLAIMS.md#6-cartan-nonsingularity-gives-the-one-sided-rank-bound-for-good-wakamatsu-modules):
  a Cartan-nonsingular base gives the lower rank bound for good Wakamatsu
  modules; nonsingularity on both sides gives equality (`proved/agent`).
- [`proj-inj:7`](CLAIMS.md#7-regular-cartan-pencils-force-even-defect-but-repetitive-k0-does-not-determine-rank):
  a regular repetitive Cartan pencil forces even defect, while stable
  repetitive `K_0` alone cannot recover the number of simples in the singular
  case (`proved/agent`).
- [`proj-inj:8`](CLAIMS.md#8-stable-equivalence-ar-implies-pic-for-good-wakamatsu-modules):
  the stable-equivalence Auslander--Reiten conjecture implies PIC for all good
  Wakamatsu modules (`proved/agent`, conditional reduction).
- [`proj-inj:9`](CLAIMS.md#9-local-radical-square-zero-algebras-satisfy-pic):
  every self-orthogonal module over a local radical-square-zero algebra is
  projective or injective, so boundedness and PIC hold (`proved/agent`).
- [`proj-inj:10`](CLAIMS.md#10-split-local-algebras-of-length-at-most-four-satisfy-pic):
  every self-orthogonal module over a split local algebra of composition
  length at most four is projective or injective, so boundedness and PIC hold
  (`proved/agent`).
- [`proj-inj:11`](CLAIMS.md#11-self-injective-radical-cube-zero-algebras-satisfy-pic):
  over an algebraically closed field, every self-orthogonal module over a
  basic connected self-injective radical-cube-zero algebra is projective, so
  boundedness and PIC hold (`proved/literature`).

## Parked handoff (historical 2026-07-21 snapshot — superseded)

*(Historical note: prior to the Oct–Dec 2026 resolutions above, no universal proof or counterexample was established. `PIC_all` and self-injective `TC2` are now refuted over every field, while the good-Wakamatsu / resolving branch is proved for split pairs and over every algebraically closed field in [`resolving-pic`](../resolving-pic/LEDGER.md). The durable candidate filter below applies only to the remaining nonsplit/Artin good-Wakamatsu problem.)*

The durable candidate filter at parking is:

```text
negative-defect good witness
  => Cartan-singular base
  => even nonzero defect when its Cartan pencil is regular
  => non-tau-rigid positive-defect dual side;

split local dual side => composition length at least five.
```

Detailed restart guidance and provenance are in the parked campaign handoff.

## Restart opportunities

- Replace finite counting of indecomposables in the exact-category
  reformulation by an invariant that still equates the ranks of projectives
  and injectives without finite type or higher kernels. Equivalently, control
  the finite boundary index of relative Auslander--Reiten translation.
- Prove the one-sided lower bound `|T|>=|A|` for Wakamatsu tilting modules;
  by `proj-inj:1` this is exactly equivalent to `PIC_all`.
- Search for a negative-defect semidualizing bimodule among
  representation-infinite algebras, certifying faithful balance and
  self-orthogonality on both sides. Compatible triangular `p`-gluing need not
  be searched for a primitive witness by `proj-inj:2`.
- On self-injective algebras, attack or exploit the equivalent Tachikawa
  problem: a nonprojective self-orthogonal `M` gives `A direct-sum M` as a
  PIC witness, while proving none exist proves fixed PIC for that class.
  Hoshino closes the radical-cube-zero subclass by `proj-inj:11`.
- Audit later literature for an unnoticed proof, counterexample, or stronger
  finite/approximation theorem that changes the boundary.
- Test whether tau-rigidity or projective dimension at most one can be
  transported across special classes of Wakamatsu bimodules; one-sided
  tau-rigidity alone gives only one rank inequality.
- Seek a full repetitive-category invariant retaining the absolute number of
  degree-shift orbits of simples. Higher Fitting ideals of stable repetitive
  `K_0` are ruled out as a universal solution by `proj-inj:7`.
- Test whether the grading-compatible Wakamatsu equivalence preserves the
  cardinality of equivariant simple-minded systems; without using the grading,
  this is the open stable-equivalence AR simple-count problem by `proj-inj:8`.
- Determine whether the good-Wakamatsu cotorsion-pair hypothesis can be
  removed or weakened while retaining the shift-compatible repetitive
  equivalence.
- Analyze split local algebras of composition length at least five as the
  first remaining local side of an oriented negative-defect witness.

## Corrections and durable obstructions

- The name Proj=Inj does not assert that the projective and injective objects
  of an exact category coincide. It asserts equality of the numbers of
  indecomposable summands of an Ext-progenerator and an Ext-injective
  cogenerator.
- `BC_all => PIC_all` and the exact-category converse are algebra-changing.
  They do not give the corresponding fixed-algebra arrows.
- A finite-type proof, bounded computational search, or equivalent-strength
  reformulation is progress but not resolution of this campaign.
- Faithful balance plus self-orthogonality on only one side does not certify a
  Wakamatsu tilting bimodule; the Ma--Sauter four-versus-three-summand example
  is a near miss of exactly this kind.
- A finite-global-dimension generator enlargement in the associated exact
  category forces cotilting. Any witness must evade all such finite
  higher-kernel/resolution arguments.
- Restricting to self-injective algebras does not bypass the main difficulty:
  there PIC is exactly the open second Tachikawa conjecture.
- Repetitive equivalence alone does not currently recover the number of
  simples when the Cartan determinant is zero; the determinant polynomial may
  lose breadth or vanish.
- The stable repetitive Grothendieck module can vanish for algebras with
  arbitrarily many simples, so no argument may treat that module as a complete
  rank invariant in the singular-Cartan case.
- Stable equivalence of the trivial extensions is not itself a PIC proof. The
  required simple-count invariance is an open Auslander--Reiten conjecture in
  general.
- A local counterexample side cannot have radical square zero by
  `proj-inj:9`; it must have Loewy length at least three.
- A split local counterexample side cannot have composition length at most
  four by `proj-inj:10`; it must have length at least five.
- A self-injective radical-cube-zero algebra over an algebraically closed
  field cannot be a counterexample by `proj-inj:11`.
