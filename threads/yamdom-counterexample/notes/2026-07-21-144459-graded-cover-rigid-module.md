Date: 2026-07-21T14:44:59+09:00
Agent: claude
Type: computation (certified example) + construction principle

# A rigid module with a depth-two window over a two-simple self-injective algebra

## The example

Let `K` be `Q`, `GF(13)`, or `GF(101)` and `q` a nonzero scalar (verified
for `q = 1, 2, 3, 5` over `Q` and `q = 2` over the prime fields).  Let `B`
be the quiver algebra with two vertices `1, 2`, arrows

```text
a : 1 -> 2,   b : 2 -> 1,   c : loop at 1,   d : loop at 2,
```

and relations (words compose left to right)

```text
aba,  bab,  c^2,  d^2,  ca - q*ad,  db - q*bc.
```

This is the `Z_2`-Galois cover of the quantum complete intersection
`K<x,y>/(x^3, y^2, yx - q*xy)` for the grading `deg x = 1`, `deg y = 0`
(`a, b` cover `x`; `c, d` cover `y`; for `q = 1` the base is the
commutative complete intersection `K[x,y]/(x^3, y^2)`).  Computed facts
(all through the Rust QPA port):

```text
dim B = 12,  B connected (arrow a joins the vertices), self-injective.
M = aB (the lift of the cyclic module xB):  dim 4, indecomposable,
Ext^1_B(M,M) = 0,  Ext^2_B(M,M) = 0,  dim Ext^3_B(M,M) = 2,
profile [0, 0, 2, 2] repeating to depth 8;  dim Omega^i M = 4,2,4,2,...
C = End_B(B + M):  dim 22, 3 simple modules, not self-injective,
domdim C = 4  (certified directly on C by minimal injective resolutions,
bound 14; agrees with Mueller: phi_M + 1 = 4),
gldim C = infinite  (bound 14).
```

## Why this matters for the campaign

- **A window of depth two starting at degree one, over a wild base.**
  Correction (2026-07-21, novelty sweep): depth-two windows at two-simple
  self-injective algebras were already known in the representation-finite
  world — Hu--Yin (arXiv:2208.03464, JPAA 2024) compute rigidity degrees
  of all indecomposables over representation-finite self-injective
  algebras, with maximum `rd = 2v - 2` at `v` simples, attained for
  Nakayama type `(A_{m-1}, 1/k, 1)`; at `v = 2` this gives
  `Ext^1 = Ext^2 = 0` examples.  What is new here is the **wild,
  non-Nakayama base** (their bound proof assumes a representation-finite
  base) realized by a cover mechanism.  Marczinzik--Owens Question 2.5
  (local case) remains open and is not answered by either.
- **Not higher-Auslander.**  Since `gldim C = infinity`, `M` is not an
  `n`-cluster-tilting module and `C` is not a higher Auslander algebra:
  the example does not come from the known Iyama/Darpö--Iyama
  `n`-representation-finite mechanism (their endomorphism algebras have
  `gldim <= n+1`).  Literature novelty is still being checked.
- **`domdim 4` at `n = 3` equals the monomial optimum `2n-2`** through a
  completely non-monomial mechanism.  Not yet a record value.
- **No quantum parameter needed**: the profile is identical for
  `q = 1, 2, 3, 5` — the mechanism is the grading combinatorics of the
  cover, not `q`-deformation.

## The construction principle and its cap

For a `Z_r`-graded self-injective `B_0` and its cover `B`, the self-Ext of
a graded lift keeps exactly the degree-`0 (mod r)` part of the graded
`Ext` of the base module.  Choosing the grading moves the internal degrees
of the Ext-classes, so a base module all of whose `Ext^{1..d}`-classes
have degree `!= 0 (mod r)` lifts to a module with window `[1, d]` over an
algebra with `r` (or `r * s`) simples.  Verified instances: the
`(1,0)`-grading above gives `[0,0,2,2,...]` (`phi = 3`); the `(1,1)`-
grading gives `[1,1,1,0,0,1,1,0]`; the `Z_3`-cover gives `[0,2,0,2,...]`
(`phi = 2`).

Cap: the selected degrees recur with period dividing `r` in `i`, so the
zero-runs of the lifted profile have length `< 2r`; hence
`phi < 2r <= 2n` for any cover with `n` vertices.  The graded-cover
mechanism therefore reproduces but cannot beat the `2n-2`-shaped
frontier: **beating `2n-2` requires leaving the graded world** (non-graded
deformations).  First deformation sweeps of the example (adding
lower-order terms to each relation, 21 candidates preserving
`dim 12` + self-injectivity) leave the profile exactly invariant.

## Scope and reproduction

Exact scope: the displayed presentations and fields, Ext depth 8,
certification bound 14.  From
`experiments/yamdom-counterexample/dual-regular-window-rust-qpa/`:

```bash
cargo run --release -- rigid 'char=0; depth=8; certify=14; \
vertices=2; arrows=1-2,2-1,1-1,2-2; rel=1*aba; rel=1*bab; rel=1*cc; \
rel=1*dd; rel=1*ca + -2*ad; rel=1*db + -2*bc; u=1*a'
```

Machine-readable certificate:
`data/yamdom-counterexample/cover-rigid-depth2-window.json`.

## Canonical implications

- The thread record inventory gains the first depth-two window; the
  campaign's next record targets are `phi >= 4` at `n <= 3` bases (beats
  `2n-2` at `n=3`) or windows growing faster than simple count.
- The cover-cap heuristic redirects the refutation hunt to non-graded
  deformations and non-cover mechanisms.
- The construction principle (grade-selection of Ext-classes) is reusable
  for any graded self-injective base whose graded Ext-profile is
  computable.
