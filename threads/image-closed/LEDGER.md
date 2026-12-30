# Thread: image-closed

Status: dormant (owner status audit 2026-12-30; last work 2026-09-13)
Active mode: none (dormant)
Last updated: 2026-09-13T13:50:16+09:00 by codex
Claim catalog: CLAIMS.md
Active state: none

Question concordance: [ENO-048–049](../enomoto-questions/notes/2026-09-12-222509-sibling-remap-and-representation-finite-ar-scope.md).

## Owner direction

Develop the structural and combinatorial theory of `L_I(A)`, the lattice of
image-closed subcategories (equivalently, pretorsion middles), as an active
research program. Representation-finite combinatorics is the main interest,
while general finite-dimensional/artin-algebra theorems are welcome. The `L_Q`
distributivity theorem is a model analogue, not a mandatory route. Structural
theory stays here; systematic counting belongs to `enumeration`, pretorsion
realization to `pretorsion-partner`, OP to `op-invariance`, and `L_Q`
BH/Sperner questions to `bh-campaign`. Mandate:
`2026-07-12-1915-claude-program-mandate.md`.

2026-07-16: owner directed theory development on the interaction and
relation between the three convex geometries `L_I`, `L_Q`, `L_S`.  This
runs as the **three-geometry interaction** strand here (successor context
for the boundary-geometry material migrated from the closed
`two-geometries` thread to `pretorsion-partner`, including the former R1/R3
coordinates and open problem Q1); entry note
`2026-07-16-234420-claude-three-geometry-interaction-package.md`.

2026-07-20: campaign **ORT-I** was completed by claims 55--59.  The owner then
pivoted away from this route: **do not pursue further Coxeter realizability or
supersolvability questions unless the owner explicitly reopens them.**  The
current positive direction is the module-theoretic classification of
image-closed subcategories analogous to the normal-module classification of
quotient-closed subcategories.  Claim 60 gives the classification via
extremal modules and compatible normal--conormal pairs; claim 61 gives its
exact half-cancellation mutation calculus; claim 63 proves that compactness
always survives and identifies finite first-layer mutation candidates; claim
64 determines the exact type-A genuine-exchange maximum in every rank.
Claim 65 refines that maximum by q/s colour: it proves the exact colour
penalty and classifies every maximal colour word in rank at least seven.

On 2026-08-11 the owner created `type-a-pretorsion-combinatorics` for the
publication-oriented numerical and combinatorial theory of `L_I(kA_n)` and
type-A pretorsion theories.  General image-closure structure, extremal modules,
and mutation remain here.  Type-A rank polynomials, orientation extremality,
graded refinements, and their paper-level synthesis route to the new thread;
the structural claims used there remain primary here.

## Conventions

`A` is a finite-dimensional algebra over a field (arguments use only
Krull–Schmidt, local End with nilpotent radical, projective covers,
injective envelopes; artin algebras work verbatim). Subcategories are full,
additive, summand-closed; for rep-finite A identified with subsets of
ind A. Gen C / Cogen C = quotients / submodules of finite sums from C.
icl(C) = Gen C ∩ Cogen C; image-closed ⟺ C = icl(C) ⟺ C is a pretorsion
middle T ∩ F (pretorsion-partner claim 11). L_I(A) = Fix(icl), a complete
lattice; meets are intersections. Rep-finite: q, s, h = ind-set closure
operators of Gen, Cogen, icl; L_Q, L_S the quotient/submodule-closed
convex geometries (`qh-bridge:1`); h is a convex geometry
(pretorsion-partner claim 12). sp(C)/si(C) = split projectives/injectives of
C (every epi onto / mono from ... splits). npi = neither projective nor
injective. R_I(A;q) = Σ_{Z∈L_I} q^{#ind Z}. Scripts print conventions with
every table.

## Current theory map

`L_I(A)` is a self-dual complete lattice and, in finite type, the convex
geometry of the image closure `icl = Gen ∩ Cogen`. Its extreme points are the
split projectives and split injectives; this controls deletability, canonical
joins, free-module representatives, and the closure cube relating `L_I` to
`L_Q`, `L_S`, torsion, torsion-free, IE-closed, ideal, and Serre classes.

The module classification is now exact at its natural scope (60).  For any
finite-dimensional `A`, compact image-closed subcategories correspond either
to extremal basic modules `W`, where each summand is indispensable for `Gen`
or for `Cogen`, or to compatible pairs `(P,I)` with `P` normal, `I` conormal,
`I in Fac P`, and `P in Sub I`.  The inverse is
`Z=Fac P intersect Sub I`, and inclusion is componentwise one-sided
generation.  Every finite-type element is compact.  In infinite type this is
sharp: a homogeneous Kronecker tube is image-closed but has no split
projectives or split injectives, so arbitrary noncompact classes need not
have an extremal-module basis.

The single-cover mutation calculus is now exact (61).  Iyama's “half
cancellation” preserves image closure; radical trace and its dual radical
kernel identify every newly exposed normal/conormal summand, while inactive
coordinates remain literally fixed.  Recruits are relative AR neighbours,
but neighbour status alone is not sufficient: the exact test is whether maps
from/to the deleted object fill/separate the recruit's private quotient or
submodule.  This is not one-for-one mutation.  Zigzag A4 already has a
one-to-two conormal replacement, and hereditary r-arm stars give compact
lower covers with exact one-to-r replacement, so there is no global exchange
bound.

Type A has a sharp structural refinement but no constant exchange bound
(62,64,65).
Irreducibles inside any image-closed subcategory are monic or epic, so every
coloured interval recruit is nested with the deleted interval.  Nevertheless,
the `A_(2m+1)` word `LRRLLRRL...` has a compact half cancellation with exactly
`m` genuinely new uncoloured extremes, alternating between the normal and
conormal sides.  The apparent bound two is therefore refuted already at `A7`
and genuine type-A exchange is unbounded.  The exact rank maximum is now
proved:

```text
max |G_X(Z)|=floor((n-1)/2),                    n>=5.
```

For q-only or s-only deletion every genuine recruit shares one endpoint with
`X`, at most one per endpoint.  For doubly extreme deletion the ordered
two-coloured supports give `n>=2|G_X(Z)|`, with equality only in the
equioriented `A4` anomaly.  The earlier exact computation through `A9` is an
independent check.  More precisely, if `m=|G_X(Z)|` and `E` counts adjacent
equal q/s colours, then

```text
n>=2m+E+1,                                      n>=6.
```

Consequently every odd-rank maximum from `A7` onward alternates.  Every
even-rank maximum from `A8` onward has exactly one of six possible colour
words: the two alternating words, or one of four words with its unique
repetition at the first or last transition.  A defect-coordinate identity
classifies the span slack, an internal repeat is excluded by a four-window
cut contradiction, and a shifted dense family realizes all terminal words.

Compactness under half cancellation is now completely resolved (63).  An
image-closed category is compact exactly when it is functorially finite.
For compact `Z`, the Auslander--Smal\o relative preprojective/preinjective
partitions give finite layers `P_i(Z),I_i(Z)`: every finite deletion has a
finite cover and finite cocover, and is therefore compact whenever it remains
image-closed.  Iyama's half cancellation supplies image closure, so **every
compact half cancellation has a compact lower endpoint**, including q-only
and s-only deletion, and compactness persists through finite legal sequences.
For one deletion the finite candidates are `(P_0-X) union P_1` and
`(I_0-X) union I_1` on active sides; normal/conormal minimalization gives the
new canonical pair, so all recruits already lie in these finite first layers.
Doubly extreme deletion has the sharper replacements `X/r_D(X)` and
`t_D(X)`.  The algebraically closed Kronecker strips give an exact boundary-
shift profile, not the limit of the theorem's scope.  Abstract convex geometry
still has compact point closures with noncompact lower covers, so the positive
result genuinely uses module approximation theory.

Distributivity now has three equivalent local forms: nested cones plus
gen/cogen primeness (F1), closed non-dominating loci (F1-U), and unique
copoints (LOC). The full split basic class is now classified over every
field (30, `proved/agent`): its connected members are `k[t]/(t^r)`, `kA_2`,
the two source/sink `kA_3` algebras, and the two-vertex arrow with a
square-zero loop whose composition with the arrow is zero, or its opposite.
The last lattice has 20 elements; the other factors are chains or Boolean.
The proof uses quotient descent to the radical-square-zero classification,
then the two explicit obstructions with loop/arrow nilpotency parameters
`(3,1)` and `(2,2)`. Nonsplit artin-algebra classification remains open.
Distributivity also forces finite representation
type for every artin algebra (23, `proved/agent`), resolving RF. More
generally, a compact image-closed C with distributive `[0,C]` has finitely
many indecomposables. A radical-endomorphism reduction computes the lower
closure of one indecomposable using a strictly shorter quotient and
submodule; distributivity turns this into a finite recursive construction.
Its point closures have at most `2^(length M)-1` indecomposables, and strict
dominance implies strict growth of module length. The rank boundary consists of unimodality
(22/22 census cases), Sperner (18/18 exact-width cases), dominance-poset
realizability, palindromy, and the refuted universal bottom-heavy law.

The three-geometry interaction layer (2026-07-16) is now structural
theory: `Δ` identifies `L_I` with the extreme-point-tight pairs
`{(Q,S) : sp(Q) ⊆ S, si(S) ⊆ Q}`; `q`-fibers are the intervals
`[icl(sp Q), Q]`, so `L_I` fibers over `L_Q` (and `L_S`) with `q`, `s`
left adjoint to the inclusions; copoints and rooted circuits transfer by
the sandwich `Cop_q ∩ Cop_s ⊆ Cop_h ⊆ Cop_q ∪ Cop_s` and the
minimal-union circuit calculus, giving subadditivity of μ, copoint-poset
width (cdim), and Carathéodory. Extreme points transfer exactly:
`ex_h(X)=sp(qX)∪si(sX)`, so `α(L_I)` is the maximum of
`|sp(Q)∪si(S)|` over tight pairs; the former literal-additivity reading
is false already at `A₂`.

On the negative side, supersolvability collapsed: SS-I, SS-I′, and LM-R
are all refuted at `Λ₄`, and supersolvability transfers in neither
direction between `{L_Q,L_S}` and `L_I`. The side-essential union test
now gives exact circuit survival, but edge labels can be re-sourced across
the two geometries. Orthogonal q/s splices now explain the actual hereditary
`D₄` cycle and, through exact non-simple circuit transport, classify the
split basic representation-finite radical-square-zero locus:
`Γ_h` is acyclic exactly when every separated component is `A_m`, `m≤4`.
For the full loop-trap family, all `h`-circuits are classified and
`Γ_h(Λ_r)` is acyclic exactly for `r≤3`.  The unresolved Loewy-length-at-least-
three boundary is retained as established context, not as a live route under
the owner's supersolvability pivot.

The shuffle obstruction is stem-transversal leakage. SH descends to quotient
algebras, and the connected Dynkin locus over `GF(2)` is now complete:
`A₁,A₂`, all `A₃`, alternating `A₄`, and source/sink `D₄`, with no positive
rank-at-least-five cases. This is a transfer theorem plus a boundary
certificate, not a continuing Dynkin census. For every orientation of type A,
q/s/h now have an exact source/sink cover model. Tight-pair alpha is also exact
for homogeneous linear and cyclic Nakayama algebras, with defect
`ceil(n/r)`, so the compatibility defect is unbounded.

For the equioriented path, the interval model now has an exact Coxeter-lattice
form: `L_I(kA_n)^op` is the Armstrong sorting order for the reversed
staircase word `Q_n=(s_1)(s_3s_2)...(s_(2n-1)...s_n)` in the auxiliary
group `S_(2n)`. The underlying Yoshi permutations form a principal strong-
Bruhat ideal, but Bruhat itself is not the lattice order. This proves
supersolvability for all equioriented `A_n`.  The private-requirement formula
now computes `Gamma_h` directly from oriented source/sink covers and gives the
sharp arbitrary-orientation boundary: every orientation through `A_4` is
supersolvable, while for `n>=5` only the two equioriented `A_n` orientations
are.  The five minimal bad `A_5` words modulo symmetry are
`LLLR, LLRL, LLRR, LRLR, LRRL`; each has an explicit two-cycle which persists
through consecutive-path quotients.  Together with the persistent oriented-
`D_4` cycles in every D/E orientation, this completely classifies the
connected ordinary-Dynkin supersolvability locus (57).

Campaign ORT-I resolves the general Coxeter route.  Abstractly, the feasible
antimatroid of a pointwise meet of two convex geometries is the antimatroid
join of the two side feasible families.  Every feasible union has unique
tight coordinates, characterized by mutual frontier avoidance; their order,
normalized joins, componentwise side-lattice meets, and covers are explicit
(55).  Applying ORT/Armstrong gives
`F_I(R)=F_L(R) join F_R(R)` for every ordinary Dynkin orientation and type,
with the single-set test `A=lambda_R(A) union rho_R(A)`.  The frontiers have
an exact two-sided Coxeter bridge/reducedness test, and commuting changes of
the AR linear extension preserve the module-labeled model.  The same theorem
extends through `op-invariance:14` to every basic representation-directed
algebra over an algebraically closed field (56).  In equioriented A, union of
the tight pair followed by staircase reversal recovers the auxiliary
`S_(2n)` single-sorting model; in general the two-sorting join, not a single
sorting order, is the canonical answer.

The activation digraph now gives every minimum-augmentation order of a
tight-pair join directly from normalized side frontiers, hence an exact
Coxeter-only supersolvability filter for ORT-I (58).  The stronger
single-sorting question is also complete for connected ordinary Dynkin
quivers (59).  Besides equioriented A, the arbitrary-Coxeter positive cases
are the Boolean zigzag A3 and alternating A4.  Alternating A4 uses an
auxiliary infinite right-angled system and has no finite-Coxeter model; the
supersolvable one-turn A4 lattice is not a sorting order for any Coxeter
system.  Thus supersolvability is strictly weaker than single-sorting
realizability even inside hereditary type A.

## Durable claims

Exact statements, statuses, and evidence for 65 stable claim IDs are in
[`CLAIMS.md`](CLAIMS.md). Historical references to a ledger row mean the
claim with that ID in the catalog.

## Current opportunities

| ID | Question | Current leverage | Exact obstruction | Best next discriminator |
|---|---|---|---|---|
| O10 (EXT-MUT) | Classify the finer half-cancellation mutation profiles; compactness, the type-A rank maximum, and all maximal q/s words are solved. | Claims 61--65 give the exact radical update, compact=`functorially finite`, finite-layer candidates, `max |G|=floor((n-1)/2)`, the colour penalty `n>=2|G|+E+1`, and the exact six-word even-rank/two-word odd-rank maximum language. | Even at the maximum, support lengths and orientations are highly nonunique; the full attainable length/overlap vectors and near-maximum words remain unclassified.  In arbitrary type, first layers bound candidates but their normal/conormal minimalization is not structural. | Use claim 65's finite defect budget to classify maximum support-shape vectors, then the first near-maximum layer; alternatively determine first-layer survival without enumerating the layer. |
| O8 (SH-1) | Characterize the algebras whose `L_I` word language is the shuffle product of the `L_Q` and `L_S` languages (Q1 refuted, row 45). | Lemma STL (48) isolates leakage; SH descends to quotients (50); the connected Dynkin locus over GF(2) is completely classified. | Field-independence of the negative D/E certificates is not proved, and quotient descent gives obstructions but no converse or non-hereditary positive criterion. | Identify quotient-minimal bad algebras and a structural sufficient condition for SH; do not extend the Dynkin rank census. |
| O9 (TP-EX) | Exploit tight pairs and fiber intervals for compatibility defects, fiber statistics, and the `R_I`↔`L_Q` rank bridge. | Claim 46 gives the exact tight-pair law; claim 52 gives `δ=ceil(n/r)` for every homogeneous linear/cyclic Nakayama algebra; fibers are `[icl(sp Q),Q]`. | Arbitrary type-A orientations have larger defects not controlled solely by rank, while the minimal fiber section is non-monotone. | Derive the arbitrary-orientation path statistic from the source/sink cover model; keep systematic fiber generating functions in `enumeration`. |
| O2 | Classify nonsplit artin algebras with distributive `L_I`. | Claim 30 settles all split basic algebras over every field; claim 23 proves finite representation type for all artin algebras, and F1/F1-U/LOC (12, 21, 32) remain available. | Division rings and valued species are not covered by the ordinary separated-quiver argument. | Determine which valued rank-two species satisfy the image-closure criterion before extending the looped-arrow classification. |
| O3 | What rank properties follow for distributive image-closed lattices, and which dominance posets occur in nonsplit scope? | Claim 30 identifies every split basic lattice as a product of chains, Boolean lattices, and the 20-element looped-arrow lattice; claim 23 gives finite principal dominance ideals and strict module-length growth in general. | The arbitrary nonsplit dominance-poset classification is open; the old general ideal-lattice realizability obstruction no longer applies to the classified split locus. | Derive the rank consequences of the explicit split product factors and compare them with the first valued-species cases. |
| O4 | Find a module-theoretic formula for `μ_I(x) ≥ 2` and decide exact μ-value transport. | LOC and F1-U identify `μ_I(x)` with maximal image-closed subclasses of `U_x`; rows 28–29 transport cones and `μ=1`, with matching B₂/D₄ values in the test case. | The separated-quiver map preserves Gen/Cogen cones but not the whole ambient image-closed lattice, so multiplicities above one are not yet controlled. | Express maximal avoiders by minimal independent F1-violation directions, or produce a transported pair with unequal μ. |
| O6 | Characterize palindromy, hereditary bottom-heaviness, and possible strong-Sperner behavior. | Self-duality makes opposite-invariance automatic (6); BH-I is refuted (24), while all hereditary/Nakayama census cases are bottom-heavy and exact Sperner evidence is positive. | The failed universal BH law removes the main coefficient inequality, and exact widths are unavailable for the largest census lattices. | Search for a structural palindromy criterion first; treat hereditary BH-I′ and strong Sperner as separate conjectures, not repairs of BH-I. |
| O7 | Identify exact literature precedents for Lemma SP, the copoint-count lemma, and the Boolean class. | CFY and Enomoto–Sakai statements already checked in 13 and 35; Edelman–Jamison/Saks pointers are recorded. | No exact source has yet been matched to these three statements with the ledger's conventions. | Check theorem-level statements and hypotheses before changing any status to `proved/literature`. |

## Corrections and durable obstructions

- **Half cancellation is not one-for-one module mutation.**  Claim 61 gives
  exact replacement sets and a compact hereditary one-to-r family.  Relative
  AR adjacency is only a candidate filter, not the final criterion.  Do not
  infer one-for-one exchange from compactness.  Claim 63 proves that every
  compact half cancellation is compact, in arbitrary type, and places all
  active recruits in finite first preprojective/preinjective layers.  This is
  a module-theoretic theorem: abstract anti-exchange, algebraicity,
  distributivity, and co-algebraicity do not force preservation, and finite
  recruits alone would not certify it abstractly.  Claim 62 further refutes every
  constant bound inside type A: recruits are nested with the deleted interval,
  but the dense path family has `(n-1)/2` genuinely new summands.  Claim 64
  proves this is the exact rank maximum for `n>=5`; do not confuse the rank
  bound with a constant exchange bound.
- **Connected Dynkin single-sorting is completely classified.**  Claim 59
  shows that equioriented A always works, the Boolean zigzag A3 works, and
  alternating A4 works only in an infinite Coxeter system.  The one-turn A4
  lattice is supersolvable but is not a sorting order for any Coxeter system;
  claim 57 and the D/E cycles exclude every remaining case.  Do not identify
  supersolvability with Coxeter sorting realizability.
- **Two-sorting is complete; single-sorting is exceptional.**
  Claim 56 gives the general Dynkin and representation-directed model as the
  antimatroid join `F_L(R) join F_R(R)`.  Do not infer that this join is itself
  one Armstrong sorting antimatroid; claim 54 rules that out uniformly.
  In tight coordinates, meets are componentwise side-lattice meets, whereas
  joins must be normalized by the two largest-side-feasible kernels (55).
- **18 → 31:** the representation-finite hereditary classification is
  superseded in scope by the arbitrary-representation-type theorem; retain 18
  only as the original proof and certificate package.
- **28 → 29 + O4:** cone and primeness transport is proved in 29. Exact
  copoint multiplicities above one remain open and must not be cited as
  transported.
- **36 → 39 → 44:** SS-I, SS-I′, and LM-R are all refuted at `Λ₄`
  (2026-07-16); the 14-case and 16-case positive probes remain valid as
  boundary data. Do not cite supersolvability of `L_I` beyond the
  certified positive scope.  Further `Γ_h`-acyclicity work is parked by the
  owner's 2026-07-20 pivot.
- **Supersolvability does not transfer** between `{L_Q, L_S}` and `L_I`
  in either direction (row 44: hereditary `D₄` up-failure, `Λ₃`
  down-failure); only joint `Γ_q ∪ Γ_s` acyclicity implies all three SS
  (row 43).
- **Claim 43's α equality wording was false.** K8 tested only
  `α_I≤α_Q+α_S`; all 17 stored cases are strict. Claim 46 is the exact
  tight-pair replacement (defect 1 in 15 cases and 2 in two cases).
- **Claim 45's displayed A₄ prefix was not shortest.** The shortest
  equioriented prefix has four letters (remove `M[4,4]`); claim 48 also
  resolves the formerly capped alternating-A₄ and D₄ searches.
- **Conjecture C2 is refuted (16).** Distributive `L_I` need be neither Boolean
  nor local uniserial; the loop-trap `Λ₂` is the certified witness.
- **Universal BH-I is refuted (24).** The hereditary question BH-I′ is a
  separate open problem, not a weakening already supported by proof.
- **"Bi-closed implies left-modular" is refuted (38).** Do not generalize from
  `Z_k = mod(A/rad^k)` to arbitrary `mod(A/I)`; the `Λ₃` pentagon is the
  certified obstruction.
- In row 35, `IE-closed = torsion hearts` was an imprecise intermediate phrase:
  Enomoto–Sakai give the independent-pair description, while the interval
  torsion-heart relation is narrower.
- Computational checks of Theorem D or Lemma SP must compute split
  projectivity through the radical-trace criterion.  Testing
  `x notin q(C minus {x})` is tautological at the mask level.
- Keep scopes separate: finitary anti-exchange, deletion, and split-extreme
  formulas hold in arbitrary representation type; finite grading and ordinary
  cover-lattice statements use representation-finiteness; canonical finite
  extremal-module bases require compactness (claim 60).  Endpoint arguments
  for interval modules are orientation-specific and must be recomputed after
  an orientation change.
