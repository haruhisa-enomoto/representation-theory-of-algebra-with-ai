# Thread: phantom-based counterexamples

Status: dormant (owner status audit 2026-12-30, legacy construction update 2026-12-31)
Active mode: none (dormant)
Last updated: 2026-12-31T19:54:59+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none
Campaign contract: [CAMPAIGN.md](CAMPAIGN.md)

## Owner direction

Find and certify a genuinely new counterexample to a sourced named
conjecture in representation theory or the homological theory of
finite-dimensional algebras. The owner authorized this full-resolution
campaign on 2026-08-04. Exact scope, evidence standard, exclusions, and
return conditions are in [CAMPAIGN.md](CAMPAIGN.md).

- Kong--Liu--Shen (KLS), arXiv:2608.00177v1, is one construction reference
  in the full toolkit, not a template (owner correction, 2026-08-05). The
  witness may use a very different algebra and need not contain a phantom.
  A failure of one KLS-derived family closes only that family.
- Ordinary Han is the input example, not a target. The tau-Han calculation
  is parked.
- An easy consequence of an already published construction is real
  progress but does not finish the campaign (2026-08-04).
- On 2026-09-25 the owner authorized revisiting phantom applications using
  Liu--Shen, arXiv:2609.27191v1, with free choice of approach, aiming to
  settle named conjectures. This allocation lives in this thread and does
  not resume older parked campaigns whose evidence is reused. Boundedness
  and Extension were the first two targets tested.
- The owner then authorized simultaneous design of the algebra and the
  target object, including grading and obstructed deformations.

## Conventions

- `P` is Krah's nonzero universal phantom in the blowup `X` of `P^2` at ten
  general points; `Gamma` is the 13-simple Krah tilting algebra;
  `U=C[t,t^{-1}]` with `|t|=1`.
- The audited KLS realization is `D_sg(A) ~=_Morita Perf(P tensor U)` for an
  ordinary finite-dimensional complex algebra `A`.
- A minimal object is a class-zero object with `RHom(X,X)=k+k[d]`, `d=+-1`
  (CLAIMS 42 and 48).
- KLS- and Krah-derived claims keep their exact local scope. They are a
  library of constructions and obstructions, not an eligibility filter and
  not a global elimination of any named conjecture.
- Exact KLS computations use the certified `GF(1009)` configuration or a
  separately verified characteristic-zero instance. The default `GF(41)`
  seed fails Krah generality and is only an engineering diagnostic.

## Current theory map

**Constructional results.** In ordinary derived categories, class-zero
minimal objects exist over every field in both degrees. The degree −1
examples have an adapted exceptional partner (Claim 58). No such
degree −1 object fits into three consecutive projective terms, even
with multiplicities. The degree +1 pattern occurs in that window at
every multiplicity m≥1 over every field. The eight-dimensional example
at m=1 refutes the inherited dichotomy (Claim 44). The constructions
make no assertion of membership in any specified phantom.

For every `n>=2` an explicit
three-simple algebra `A_n` of dimension `2n+7` and global dimension two
contains a class-zero brick `X_n` with self-Homs `(1,1,1,1)` in degrees
`0,...,3` and deformation dg model `k<<t,u,v>>`, `du=t^n`, `dv=0`
(Claim 57). Unrestricted Extension is refuted by [extension-conjecture-proof:100](../extension-conjecture-proof/CLAIMS.md#100-a-loop-with-last-self-extension-in-degree-eight). The separate realization question asks for an ordinary simple with this particular
dg model. Its degree-zero hull alone restores an infinite self-Ext tail.
Any realization has exponentially growing bridge Tor and excludes
central lifts of nonzero radical powers, even with an endomorphism
twist fixing the complementary idempotent (Claim 59).
For Boundedness, internal regrading must start from negative odd
weight-zero self-Hom (Claim 56). In the 25-dimensional Liu--Shen model, the
thin module `H` gives an explicit nonzero projected brick, but its hull
surjects onto `k[[s,t,u,v]]`; single cones of projected projectives and
regradings of the displayed objects stay non-presilting (Claims 53--55).
Mixed shifts and iterated cones remain open in that model.

**Historical method.** The KLS compiler pattern is

```text
nonzero categorical component P with E(P)=0
        + periodization/folding
        + realization D_sg(A) ~= Perf(P tensor U)
        + a comparison from E(D_sg(A)) to an ordinary invariant T(A)
        => T(A) has the conjecturally impossible vanishing pattern while
           gldim(A)=infinity.
```

The comparison step is invariant-specific. Hochschild cohomology,
tau-Hochschild invariants, Ext patterns, and module-theoretic dimensions do
not follow from additive invisibility.

**The exact KLS algebra.** Its singularity category is invisible to every
additive Morita invariant (Claims 1--3). It satisfies FDC, GSC, Nakayama,
ARC, GPC, TC1, injective generation, big finitistic dimension, lFAC, rFAC,
and DDLC (Claims 4--6); Keller's singular-Hochschild conjecture holds at the
graded-algebra level by Claim 7 and was subsequently settled in the
split basic case, as recorded below. Its
one-periodic category is not a selfinjective stable category (Claim 8).
These positive results do not transfer automatically to a marked
enlargement (Claim 9).

**Extension Conjecture.** Folding a projected exceptional line bundle gives
an exact ordinary compiler (Claim 11), but one-periodic and even-period
folds force infinite tails (Claims 12--13). The unperiodized route must pass
the Golod--Shafarevich relation-density gate `dim E^2>(dim E^1)^2/4`
(Claim 15). Every object in Mattoo's explicit list, every `(-1)`-curve
projection, every smooth rational curve with `C^2>=-1`, and the extension
cones on the genus-ten curve fail it or keep a Picard family
(Claims 16--19). Outside KLS, the uncoupled funnel, Pagoda central slices,
marked-theta closures, and the drift-corner architecture all return
(Claims 20--25).

**GARC, Auslander's Condition, periodicity, Yamagata.** The anti-canonical
Happel compiler over `T(Gamma)` gives infinite self-Ext tails for every
nonzero phantom object (Claims 27--28). Ample twists and standard repetitive
lifts cannot repair this (Claim 29). The one working GARC compiler
decorates a known Double Nakayama example (Claim 30). Standard KLS
periodicity compilers fail (Claim 26). Yamagata returns are bounded for all
nonzero-rank complexes, the exceptional block, reflected rank-zero
mutations, and cyclic-cover descents (Claims 31--35).

**Boundedness and presilting.** One earlier sufficient target was a
nonzero presilting object in the total orthogonal of a full-rank presilting
exceptional collection; the
[oversized-presilting transfer](../boundedness-counterexample/notes/2026-08-24-124452-oversized-presilting-transfer.md)
then gives an ordinary finite-pd self-orthogonal module with excess
summands. Krah's own object does not work through orbit twists, width
bounds, or large completions (Claims 36--38). Module-side drift letters,
radical-square-zero cliques, and v2 near misses meet one-dimensional
walls (Claims 39--41). A minimal phantom object with an adapted partner is
a narrower sufficient mechanism (Claim 42). Minimal objects are class-zero
spherelike objects (Claim 48); none exist as two-term complexes, over
hereditary, gentle, or bipartite radical-square-zero algebras, or in the
closed skew-gentle cover families (Claims 43--52). Phantoms admit no
silting object (Claim 47).

**Closed or ineligible targets.** Tang's marked simple refutes
[numerical GARC](../extension-conjecture-mechanism/notes/2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md)
and [Auslander's Condition](../extension-conjecture-mechanism/notes/2026-11-30-225618-moving-the-last-extension.md)
already with a fixed simple source. Xi--Zhang, arXiv:2608.29044v1, refute
the Singular Presilting Conjecture
([`homological-implications:68`](../homological-implications/CLAIMS.md#68-the-singular-presilting-conjecture-is-false-in-positive-characteristic)),
so SPC is not a target; Claim 36 remains a valid constructional
obstruction. Klász--Kleinau--Marczinzik--Marquardt, arXiv:2608.03856v1,
prove the right AR-map characterization of Auslander--Gorenstein algebras,
closing that route. The Krah--Kalck object already answers Liu--Zhou's
Rank Question (Claim 10). Furthermore, **Boundedness** (unrestricted over every field via `hexagon:2612.03817v1` / `PALOMAR-2026-12-24-000158`, and finite-pd over every field via `boundedness-counterexample:84`), **Extension** (char 0 `extension-conjecture-proof:100` and `𝔽₂` `fd-atlas-problem-resolution:86`), **Yamagata** (all fields via `PALOMAR-2026-12-24-000158` and finite-domdim `homological-implications:94`), **Periodicity** (`arXiv:2609.09732v1`), **GSC/FDC/ARC/TC1/TC2/WTC/PIC/SτC**, and **split-basic Keller singular-Hochschild** (`keller-singular-hochschild-proof:6`, Xi–Zhang `arXiv:2609.35363v1`) are all resolved in their owning threads.

The input Han counterexample is owned by
[`han-counterexample-paper-review`](../han-counterexample-paper-review/LEDGER.md).
Hu--Shende--Wang's proper non-cogenerating dg algebra concerns a different
Keller question and gives no ordinary realization here
([attribution](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#dg-boundary)).

## Durable claims

See [CLAIMS.md](CLAIMS.md). Notes before 2026-10-07 cite the former inline
identifiers `P1`--`P63`; the
[crosswalk](notes/2026-10-07-075547-claim-catalog-creation.md) maps them
to current entries.

## Current opportunities

Only the isolated constructional questions below remain in view. The campaign stays dormant.

- Specific dg realization: realize Claim 57's dg model `du=t^n`, `dv=0` at an ordinary
  simple of a finite-dimensional algebra, keeping the negative cells. This
  differs from the Pagoda model's `dv=[t,u]`. The necessary conditions of
  Claim 59 apply.
- Liu--Shen model: seek a nonzero presilting object through mixed shifts or
  iterated cones of the projected simples (Claim 53).
- Minimal objects exist in ordinary derived categories (Claim 58).
  The ordinary three-term question is settled in both signs (Claim 44).
  The specified phantom and remaining skew-gentle cases are separate
  (Claims 51–52).
- Marked KLS enlargement: reopen only for a different perpendicular object
  or a proof that the localized relative dualizing module fails to generate
  (Claim 9).

## Corrections and durable obstructions

- The Euler bound for total self-Hom dimension two gives an odd second
  degree. Neither shifting the object nor passing to the triangulated
  opposite changes that degree. Claims 42, 45 and 58 supersede the
  earlier sign shortcuts.
- At multiplicity one the relative loop endomorphisms need not extend
  to the full three-term complex. Claim 44 corrects the old dichotomy
  without changing the recorded finite computations.
- `K_0(D_sg(A))=0` makes the KLS Cartan matrix unimodular at infinite global
  dimension. This refutes an unnamed converse, not the Cartan determinant
  conjecture.
- Full `K_n`-regularity refutes the direct noncommutative dimension-zero
  analogue of Vorst's implication, not Vorst's commutative conjecture.
- Claim 10 uses the published Krah--Kalck object. Do not call it a new
  counterexample or use it to close this campaign. Claim 30 likewise
  decorates a known example and is not a completion.
- The periodized phantom is invisible to Hochschild homology, not to
  Hochschild cohomology (Claim 7).
- The categorical Extension pattern of `F_i` is not an ordinary-simple
  realization; ambient smoothness does not decide finite formal hull
  (Claims 14--15).
- For the marked enlargement, `i^!DA=DQ` controls the local dg category but
  not perpendicularity to `DA`; the formula
  `DA tensor_A^L W ~= D RHom_A(W,A)` is invalid for the bi-infinite module
  `W` (Claim 9).
- The former claim that a circle around two punctures has class zero
  identically was wrong; it has nonzero class (Claim 50).
- Every KLS- or Krah-derived closure has only its stated scope. Unrelated
  Frobenius, exact-category, module-heart, local, and bound-quiver
  constructions remain eligible.

History, superseded wording, and the former inline claim table are in the
[ledger history note](notes/2026-10-07-075518-ledger-history-before-compaction.md).
