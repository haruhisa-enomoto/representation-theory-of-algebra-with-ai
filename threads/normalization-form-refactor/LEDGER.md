# Thread: Formalization-ready normalization and form theory

Status: resolved / legacy (`proved/agent`, independently audited; superseded for publication and formalization by [`hexagon:2610.00505v1`](https://hexagonmath.org/2610.00505v1) and `PALOMAR-2026-10-23-000004`)
Active mode: none (legacy)
Last updated: 2026-12-30 (supersession sync; last research work 2026-08-26)
Claim catalog: [CLAIMS.md](CLAIMS.md)
Campaign mandate: [CAMPAIGN.md](CAMPAIGN.md)

## Owner direction

The owner created this thread as a clean reconstruction of the normalization
and form theorem.  The aim is a simpler conceptual proof suitable for later
formalization and only afterward paper writing.  Lean formalization and
manuscript drafting are outside this campaign.

The campaign ends only with a complete new proof at the scope of the mandate
and an independent audit of its whole dependency closure, or with an exact
obstruction returned under that mandate.

## Clean-evidence boundary

The completed
[`normalization-form-theory`](../normalization-form-theory/LEDGER.md) thread is
an exploratory baseline and regression oracle, not inherited mathematical
evidence.  An old result becomes load-bearing only after it is independently
reproved here or freshly audited and explicitly imported with exact
dependencies.

No conclusion of BGRS, or of a later equivalent repackaging, may supply as a
black box a load-bearing part of normalization, carrier classification,
standardness, or form theory.  Concepts and proof ideas may be used and
rebuilt.  Exact computation may replace finite case analysis only with the
human completeness bridge required by the campaign mandate.

## Primary target

For an algebraically closed field `k` and a basic connected finite-dimensional
representation-finite `k`-algebra `A`, with `P=ray(A)`, prove anew that:

1. `A` has a normed multiplicative basis compatible with every radical layer;
2. `char(k)≠2` implies `A≅kP`;
3. in characteristic two, an intrinsic finite set `R(P)` of completed
   order-two folds parametrizes all relative marked forms by its power set,
   all such forms are associative and representation-finite, and unmarked
   forms are the corresponding `Aut(P)`-orbits; and
4. the result transports explicitly to the nonbasic Morita scope.

## Established reusable packages

Claims 1--17 and 26--31 are at `proved/agent`, while failed Claims 18--25
remain open.  Claims 30--31 and the complete target closure passed the
required independent regression audit.  The established public content is:

- an abstract orthogonal radial-deformation theorem and a filtered gauge
  elimination theorem;
- zero-path detection, deep-contour scalarity, coarse endpoint forms, contour
  exactness, and the relative correction exact sequence;
- gain-graph, closed alternating-chain, separated-bimodule forest, endpoint
  transport, minimal-socle, and exact local square-fold calculations;
- an AR-mesh path-rotation calculation, the stable type-`D` necklace
  calculation, and its special `D_{3m}` projective shadow.
- the direct primitive-projective relation functional and its exact
  zero-preserving Fox correction complex.
- a freshly audited literal nondeep normalization selector: completed folds,
  directed bridge paths, and exact clean diamonds with compatible legal
  changes; and
- the normed multiplicative basis and standardness theorem for
  `char(k)≠2`.
- the characteristic-two marked-fold package: normalization of the given
  algebra, full external isolation, orthogonal Hochschild seam cocycles,
  arbitrary-subset associativity, and marked scalar exactness; and
- the characteristic-two finite-type and form classification through the
  AR-grade standard fiber, Iyama mesh realization, one orthogonal affine
  deformation family, and Gabriel openness; and
- the relative form invariant and nonbasic matrix-unit amplification.

The scope guard is essential: Claim 15 is about the AR-mesh correction
complex.  It has not been compared to the primitive-projective
zero-preserving correction complex needed for normalization.  Claim 17 is a
special selfinjective `D_{3m}` model, not a universal associativity theorem.

## Failed first assembly

The first proposed assembly, Claims 18--25, failed the required independent
audit.  Its conclusions are open.  The durable audit is
[Independent audit of the first full proof assembly](notes/2026-08-26-140613-independent-whole-proof-audit.md).

The central error was an unproved change of complexes: path rotations for AR
mesh relations were silently treated as the relative representative-
correction system on primitive projectives.  As a result, the repeated-port
carrier theorem, global fold blocks, detector independence, arbitrary-subset
associativity, and global fold-socle isolation were not proved.  The two
finite scripts remain valid only for their explicit algebras; the required
exhaustiveness bridge is still open.

## Characteristic-not-two checkpoint

The failed abstract carrier route is no longer load-bearing away from two.
Claim 27 instead reconstructs the three actual nondeep carrier packages and
selects literal legal correction arrows.  Its proof freshly audits the local
fold, bridge, and diamond arguments and their exact integral certificates;
it does not import the old integrated conclusion.  Claim 28 then uses only
this semi-normalization selector and Claim 8's coefficient-independent
contour exactness to obtain a normed basis and `A≅k ray(A)`.

The conceptual separation is now:

```text
finite-type structure
  ⇒ literal zero-preserving semi-normalization selector,

contour exactness
  ⇒ scalar rescaling to the normed ray basis.
```

Claim 26 remains the correct abstract projective complex, but its full
support-minimal classifier is no longer required for the characteristic-not-
two theorem.  It may still be useful as an audit interface in characteristic
two.

## Characteristic-two checkpoint

Claim 29 replaces the failed detector and arbitrary-associator Claims 20--22.
The fold-isolation computation is now connected to arbitrary ambient
configurations by explicit last-entrance and factor-closure proofs.  At each
critical fold the marked stem is a literal radial Hochschild `2`-cocycle;
self-nesting dies after the second loop and cross-nesting dies by isolation.
Claim 1 therefore proves associativity for every subset at once.

The submitted one-fold common-socle proof of Claim 30 failed: under its
triangular presentation, the two fold-base kernels differ by the nonzero
private socle element `r³`.  That route remains disputed and is no longer
load-bearing.

The replacement is global and asymmetric.  Give the projective corner of
`mod A` its full AR-radical filtration.  Stable-path grade additivity gives
an object-fixing isomorphism from its associated graded to `kP`.  Iyama's
radical-layer, mesh, and realization theorems then show that `kP` itself is
representation-finite.
The isolated fold cocycles form one affine family through this standard
fiber.  Gabriel openness meets every coordinate torus, proving every marked
support representation-finite at once.  This avoids both the false
presentation equality and any claim of a dimension-vector-preserving toggle.

## Current five-package interface

The final proof is exposed through:

1. ray structure: Claims 3, 4, 6, 8;
2. endpoint calculus: Claims 11--13;
3. literal nondeep selector: Claim 27;
4. marked deformation and isolation: Claims 1 and 29; and
5. AR-grade mesh realization, open deformation, and descent: Claim 30.

Claims 28 and 31 are proved corollary assemblies.  Claims 15--17 and 26 are
non-load-bearing audits/examples.  Failed Claims 18--25 remain outside the
dependency closure.

## Campaign completion

The independent regression audit passed at commit `11b896a0`; see
[Independent regression audit of the AR-grade repair](notes/2026-08-26-161147-independent-regression-audit-ar-grade-repair.md).
The full target of `CAMPAIGN.md` is therefore resolved at `proved/agent`.

Publication and Lean formalization were subsequently completed along the newer deformation route in [`multiplicative-basis-conceptual-proof`](../multiplicative-basis-conceptual-proof/LEDGER.md) (`hexagon:2610.00505v1`) and `multiplicative-basis-conceptual-formalization` (`PALOMAR-2026-10-23-000004`).
