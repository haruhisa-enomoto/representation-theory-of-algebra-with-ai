# Thread: grothendieck-monoid-cancellation

Status: resolved (campaign target proved/agent, audited 2026-11-21; field monoid equivalences published in [`hexagon:2611.01059v1`](https://hexagonmath.org/2611.01059v1) & Lean-verified as `PALOMAR-2026-11-26-000013`; dormant, finite-type normality proved/agent 2026-12-31)
Active mode: none (dormant)
Last updated: 2026-12-31T20:58:10+09:00 by Codex
Claim catalog: CLAIMS.md
Active state: none (campaign resolved; historical handoff in [`ACTIVE.md`](ACTIVE.md))

Question concordance: [ENO-052–054](../enomoto-questions/notes/2026-09-12-222509-sibling-remap-and-representation-finite-ar-scope.md).

## Owner direction

Owner-authorized campaign (2026-08-11): decide whether the Grothendieck monoid
of every torsion class or torsion-free class over a representation-finite
algebra is cancellative, or give a certified counterexample. The field may be
chosen conveniently, including algebraically closed or `F_2`. Preserve useful
partial theorems such as a Dynkin type-`A` result even if the universal target
remains open. The exact mandate is in [`CAMPAIGN.md`](CAMPAIGN.md).

## Conventions

`A` is a representation-finite finite-dimensional algebra and `E` is a torsion
class or torsion-free class in `mod A`, with the exact structure induced from
`mod A`. Write `M(E)` for its commutative Grothendieck monoid and `M(E)_can` for
its largest cancellative quotient. A monoid is reduced when zero is its only
invertible element; it is cancellative when `a+x=a+y` implies `x=y`.

Computations record the field and module-side conventions. A counterexample
over any owner-authorized field resolves the universal assertion negatively.

## Adjacent dimension-realization boundary

The authorized 2026-10-02 question-discovery trial supplies a separate
representation-infinite construction: over any field the three-arrow Kronecker
algebra admits a torsion-free class whose dimension vectors on the diagonal
realize any prescribed finitely generated additive submonoid of the
nonnegative integers (claim 14, proved/agent). These classes are **not**
functorially finite, so they do not refute Enomoto's functorially finite
normality question and do not settle the finite-type cancellation target.
The [initial question dossier](notes/2026-10-02-174714-dimension-monoid-holes-and-tame-boundary.md)
proposed the tame saturation question. The authorized follow-up answers it by a
standard consequence (claim 15, proved/agent): over an algebraically closed
field, every representation of a Dynkin or extended Dynkin quiver with dimension
m*d has a subrepresentation of dimension d. Thus submodule closure alone gives
saturation. Canonical-decomposition scaling and properness prove this uniformly,
including exceptional tubes; no affine-D4 case search is needed.
The [follow-up dossier](notes/2026-10-02-180125-tame-saturation-is-a-standard-corollary.md) recommends shelving this lead as a new
research question, while retaining its explanation and the wild boundary.
This does not park the cancellation thread or resolve the general
functorially finite normality problem. The two-arrow GF(2) example still shows
why algebraic closedness matters.

## Current theory map

**Campaign target resolved positively at status `proved/agent` (2026-11-21,
independently audited by Codex, owner review pending):** for every Artin algebra `A` in
which every torsion class in `mod A` is functorially finite—including every
representation-finite Artin algebra and every finite-dimensional tau-tilting
finite `k`-algebra over any field `k` (Demonet--Iyama--Jasso,
arXiv:1503.00285v6, Theorem 3.8)—and every torsion class or torsion-free class
`E` in `mod A`, the composition-multiplicity map induces a monoid isomorphism
`M(E) -> { dim X : X in E } <= N^n`, so `M(E)` is cancellative (claim 16,
[`notes/2026-11-21-095443-tau-tilting-finite-cancellation-theorem.md`](notes/2026-11-21-095443-tau-tilting-finite-cancellation-theorem.md)).

The [audited proof](notes/2026-11-21-124406-cancellation-theorem-audit.md)
established this via three steps (`Theorem 1` universal Hom-nonvanishing,
`TDH`, and torsion-split pullback induction). Subsequent independent parallel
runs (Codex, Antigravity Neon `44058776`, and Claude Fable `4627ff96`) found
dramatically shorter **`TDH`-free direct pullback proofs** recorded in
[`notes/2026-11-21-175148-direct-pullback-ascent-and-quotient-exchange-proofs.md`](notes/2026-11-21-175148-direct-pullback-ascent-and-quotient-exchange-proofs.md):
1. **Direct Pullback Ascent (Codex; Neon `44058776`):** apply universal
   Hom-nonvanishing directly to `L <= X` and the *ambient* quotient `Y / R`
   (without requiring `Y / R in F`), maintaining `dim L = dim(Y / R)` and
   `[L] + [R] = [X]` via the pullback `P = {(l, y) in L (+) Y : f(l) = q(y)}`
   in `F` (`0 -> R -> P -> L -> 0` and `0 -> L' -> P -> R' -> 0`). This reaches
   `[X] = [Y]` in at most `length(X)` pullbacks (`<= 2(length(X) - 1)`
   conflations) with no `TDH` or torsion-pair splitting; one-line duality
   (`Hom_{A^op}(U, V) ~= Hom_A(DV, DU)`) transfers the argument to torsion
   classes, and only `A / ann_A(E)` needs Property (H).
2. **Symmetric Quotient Exchange (Claude Fable `4627ff96`):** the same pullback
   proves `[X_1] + [U_2] = [X_2] + [U_1]` in `M(F)` whenever `U_i <= X_i in F`
   have `dim(X_1 / U_1) = dim(X_2 / U_2)` (specializing to `[X_1] = [X_2]` at
   `U_1 = U_2 = 0`).
3. **Original `TDH` + pullback induction (audited by Codex):** proves `TDH`
   (claim 16(1)) as an additional standalone torsion-pair theorem and deduces
   cancellation by minimizing `length(t(coker f))`.
4. **Hasse-cover consequence:** cancellativity also implies the local
   Hasse-cover surjection/`Ext^1` property (`WCEP`) isolated by the parallel
   cover-induction runs (`9bb14992`, `claude-eeb0ceb1`, Carbon `85251862`).

Three further structural consequences are recorded in
[`notes/2026-11-21-185430-ice-closed-a1-connectedness-and-property-h.md`](notes/2026-11-21-185430-ice-closed-a1-connectedness-and-property-h.md)
(claims 17--18, `proved/agent`, not yet audited):
- **`ICE`/`IKE`-closed cancellativity (claim 17(1)):** combining Enomoto--Sakai
  (`ICE`/`IKE` = torsion(-free) class in a wide subcategory `W <= mod A`) with
  Direct Pullback Ascent inside `W` yields `M(C) ~= { dim_A X : X in C }` for
  every `ICE`-closed and `IKE`-closed subcategory `C` over any Artin algebra
  satisfying Property (H) (in particular all `tau`-tilting finite algebras).
- **`A^1`-chain-connectedness (claim 17(2)):** over algebraically closed `k`,
  for every basic `A` satisfying Property (H) (not only representation-directed
  algebras) and every torsion, torsion-free, `ICE`-closed, or `IKE`-closed
  subcategory `E`, every nonempty locus `E(d) <= Rep_A(d)` is connected (any
  two orbits joined by `<= 2(|d| - 1)` affine lines `A^1` inside `E(d)`).
- **Sharp characterization of Property (H), arbitrary-rank `DimMon` collapse, and arbitrary-field rank-2 resolution (claims 18--21):**
  over any field `K`, Property (H) is equivalent to Asai's numerical
  disjointness for all `T in tors A` (`arXiv:2604.04505v2`), implies Asai's
  Bicompact Conjecture, weak semistability `T_theta <= T <= Tbar_theta` for all
  `T`, and uniqueness of `{S_1, ..., S_n}` as the sole semibrick of size `n`.
  Combining Claims 16, 17, 19 with audited
  [brick-semibrick-bicompact:9, 11, 1](../brick-semibrick-bicompact/CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction)
  (Claim 21): (a) in **all ranks `n >= 1`** over **every field `K`**,
  `E`-finiteness, Property `(H)`, and `DimMon` (`M(E) ~= {[X] : X in E} <= K_0^+(mod A)`
  for all torsion, torsion-free, `ICE`-closed, and `IKE`-closed subcategories
  `E`, already on `Fbar_theta` or `Tbar_theta` for integral `theta`) are
  **pairwise equivalent**, AND equivalent to abstract cancellativity `(Can)`
  (`M(E) -> K_0(E)` injective) for all torsion, torsion-free, `ICE`-closed, and
  `IKE`-closed subcategories (already on `Fbar_theta`/`Tbar_theta`), because
  `K_0(T) -> Oplus_{j in I_T} Z[S_j]` is universally an isomorphism for every
  algebra and every torsion(-free) class (Claim 22, closing the open question in
  Claim 21. An IE-closed intersection in representation-finite Π(A₃) fails ambient K₀-injectivity, and one in an eight-dimensional radical-square-zero gentle algebra fails cancellation); and
  (b) in **rank `n <= 2`** over **every field `K`** (without algebraic
  closedness or splitting), all of these are equivalent to `tau`-tilting
  finiteness (brick-finiteness), resolving Conjecture (H), Demonet's
  conjecture, Enomoto's conjecture, and `DimMon => tau-tilting finite`
  unconditionally for all rank-two algebras. Earlier rank-2 partial results and
  the `n = 2` quadrant decoupling remain recorded in Claims 19--20 (`notes/2026-11-21-192053-conjecture-h-rank-two-collapse-and-e-finite-reduction.md`, `notes/2026-11-21-194237-rank-two-quadrant-decoupling-and-conjecture-h-resolutions.md`).
- **Rank-2 quadrant decoupling and unconditional resolutions (claim 20):** in
  [`notes/2026-11-21-194237-rank-two-quadrant-decoupling-and-conjecture-h-resolutions.md`](notes/2026-11-21-194237-rank-two-quadrant-decoupling-and-conjecture-h-resolutions.md),
  every 2-point algebra's `g`-fan decouples exactly into two triangular
  2-point algebras `Lambda_IV, Lambda_II`, reducing rank-2 Conjecture (H) /
  Demonet's Conjecture to triangular 2-point algebras. Over any field `K`,
  complete `tau`-tilting-finite classifications and unconditional Demonet
  (and over `kbar`, Conjecture (H) / 2nd bBT / Enomoto ISC) resolutions are
  proved for: (i) all split 2-point algebras with `J_i^2 M_{ij} = M_{ij} J_j^2
  = 0` (covering **all** non-monomial `(rad A)^3 = 0` algebras with `# 2-silt
  <= 10` and all `J_1^2 = J_2^2 = 0` algebras with `# 2-silt <= 14`, tested by
  just 6 vectors); (ii) all split triangular `[[K, M], [0, E_2]]` with
  commutative local `E_2` (`M` uniserial of length `<= 3`, `# 2-silt <= 8`);
  and (iii) arbitrary non-commutative `E_2` with `M J_2^3 = 0` (`# 2-silt <= 8`),
  contrasted with the unbounded-length `tau`-tilting finite non-commutative
  family `[[K, K^d], [0, T_d^{eq}(K)]]` (`# 2-silt = d + 4`).

The earlier partial results remain valuable independent theorems with distinct
scope beyond claim 16:
- Claim 1--3 record the general exact-category background (`M(E)` reduced;
  `M(E)_can ~= K_0^+(E)`; perpendicular dimension-vector identification).
- Claim 4 covers **all summand-closed extension-closed subcategories** (not
  only torsion(-free) classes) of representation-finite hereditary algebras
  over all fields.
- Claim 5 establishes **JHP and freeness** (stronger than cancellativity) for
  Nakayama algebras.
- Claims 6--10 provide the finite Markov-basis decision criterion, two durable
  `GF(2)` certificates (36 named algebras + 241 classified Brauer/rad^2=0
  sides), and the representation-directed geometric characterization via
  connectedness of open Hom-orthogonal loci `{M : Hom(T_0, M) = 0}`.
- Claims 11--12 give explicit dimension-preserving Grothendieck-monoid
  surjections for one-sided arrow/node elimination and symmetric socle
  reduction `A -> A / soc(A)` over **arbitrary** (not necessarily tau-tilting
  finite) finite-dimensional algebras, plus direct closures for
  node-hereditary/Nakayama algebras and all-length Brauer lines.
- Claim 13 additionally establishes relative-simple bricks, poset structure,
  and extreme-ray separation (closing `O1`).

`TDH` can fail even for a 3-indecomposable torsion-free class `F` inside a
`tau`-tilting infinite algebra (`k(1 => 2 -> 3) / (cb)`).

**Finite type alone does not give cancellation (claim 23, `proved/agent`,
2026-11-25).** Over every field, the 10-dimensional gentle algebra
`k(t => s, s -> u, s -> v)/(bc, ad)` has a torsion-free class `F` with eight
indecomposables, containing the regular module, with
`M(F) = N^6 / (two relations)` not cancellative
([note](notes/2026-11-25-103046-finite-type-torsion-free-class-with-noncancellative-monoid.md)).
This answers the existence question in Enomoto's Problem 2
(arXiv:1908.05446v3) affirmatively, with a cotilting module of injective
dimension one.

**Representation-finite algebras do not give cancellation beyond injective
dimension one (claim 24, `proved/agent`, 2026-11-25).** For the Auslander
algebra of `k[x]/(x^3)`, the category `{}^perp S_2 = {}^perp U` with
`inj.dim U = 2` has two nonisomorphic simple objects `P_1`, `I_1` of the same
dimension vector, and `[P_1] + [N] = [I_1] + [N]` for `N = P_3/P_1`
([note](notes/2026-11-25-105102-cotilting-perpendicular-category-over-a-representation-finite-algebra-with-noncancellative-monoid.md)).
So claim 16 is sharp both in the hypothesis on `A / ann_A(E)` and in the
injective dimension of the cotilting module.

**Normality of `dim F` (claims 25–27, 2026-11-25).** Enomoto's question
whether `dim F` is normal for a functorially finite torsion-free class has a
negative answer: over the gentle algebra `kQ/(ac, y^2, z^2)` with loops at two
vertices, `Fac(P_1)` and dually `Sub(I_1)` contain an object of dimension
vector `(2,2,2)` and none of dimension vector `(1,1,1)` (claim 25,
`proved/agent`). Normality holds, with an explicit description by linear
inequalities, along any chain of covers from `mod A` whose brick labels are
rigid of projective dimension at most one; this covers every torsion-free
class of a representation-finite hereditary algebra (claim 26,
`proved/agent`). All 8,587 nonzero classes of the stored finite-type `GF(2)`
census are normal (claim 27).
([note](notes/2026-11-25-132752-normality-of-dimension-monoids-counterexample-and-positive-cases.md))

**Finite-type normality resolved (Claims 28–29, proved/agent).** In the
representation-finite Artin and arbitrary-field τ-tilting finite cases,
every lattice point of every submodule polytope is realized and mixed
integer decomposition holds. Integer midpoints follow by shrinking a
subquotient with a square-zero map. The simple factors on a maximizing
face span its full direction lattice, which removes odd denominators.
The argument works inside wide subcategories, giving normality for
torsion, torsion-free, ICE and IKE classes.
[Proof](notes/2026-12-31-205810-saturation-of-submodule-dimensions-by-integer-midpoints.md)

## Durable claims

Exact statements, statuses, and evidence are in [`CLAIMS.md`](CLAIMS.md).

## Current opportunities

| ID | Direction | Present leverage | Next discriminator |
|---|---|---|---|
| O1 | Campaign target: rep-finite / tau-tilting finite cancellation | Resolved positively at status `proved/agent` (claim 16) over all fields and all Artin algebras with all torsion classes functorially finite. | Owner review of `notes/2026-11-21-095443-tau-tilting-finite-cancellation-theorem.md` (and optional Lean formalization). |
| O2 | Finite-type `F` over tau-tilting infinite `A` (adjacent, outside `CAMPAIGN.md`) | Claim 23 gives an eight-indecomposable noncancellative `F` over a 10-dimensional gentle algebra, over every field. | Resolved negatively (`proved/agent`). Follow-up: characterize the finite-type `F` with cancellative `M(F)`; the witness has two simple objects whose quotients by simple subobjects are Hom-orthogonal modules of equal dimension vector. |
| O3 | Higher cotilting `{}^perp U` (`inj.dim U >= 2`, adjacent, outside `CAMPAIGN.md`) | Claim 24: over the representation-finite Auslander algebra of `k[x]/(x^3)`, `{}^perp S_2 = {}^perp U` with `inj.dim U = 2` is noncancellative. A scratch `GF(2)` census over the 23-algebra shared library found no other failure; 11 other algebras there have categories with `inj.dim U >= 2` (exploratory, one side of each algebra). | Resolved negatively (`proved/agent`). Follow-up: find which algebras or cotilting modules give cancellative `M({}^perp U)`; equal-dimension simple objects are the obstruction seen so far. |
| O4 | Geometric connectedness of `E(d)` | Proved in full `tau`-tilting finite generality (`proved/agent`, claim 17(2)): every nonempty `E(d) <= Rep_A(d)` (for torsion, torsion-free, `ICE`, or `IKE` classes) is `A^1`-chain-connected over algebraically closed `k`. | Preserve as a geometric corollary. |
| O5 | Does Property (H) imply brick-finiteness? | Over every field, Claims 21–22 identify (H), E-finiteness, DimMon and abstract cancellation for all torsion classes. The equivalences have passed independent audit. [Independent audit of the monoid equivalences](../brick-semibrick-bicompact/notes/2026-11-22-135751-audit-of-e-finiteness-characterizations.md). | The implication to brick-finiteness remains open in rank at least three. |
| O6 | Exact monoids of intersections of torsion and torsion-free classes | Claim 22 gives an eight-dimensional representation-finite radical-square-zero example with noncancellative monoid. | Resolved negatively. |
| O7 | Normality of `dim F` in finite type | Claims 28–29 give saturation in the entire ambient lattice for all representation-finite Artin and all τ-tilting finite field algebras. Claim 26 retains explicit inequalities in its scope. | Resolved positively (`proved/agent`). Claim 25 rules out arbitrary functorially finite classes. |

## Corrections and durable obstructions

1. Do not replace `cancellative` by `reduced`: the latter holds for every exact
   category.
2. `M(E)_can` being a dimension-vector monoid does not imply that `M(E)` itself
   is one; the missing statement is injectivity/cancellativity.
3. A finite noncancellative extension-closed category is not enough: the
   category itself must be a torsion class or torsion-free class in a
   representation-finite module category.
