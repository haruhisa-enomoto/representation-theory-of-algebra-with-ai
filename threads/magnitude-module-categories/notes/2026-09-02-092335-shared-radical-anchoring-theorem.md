# Shared radicals anchor their tops: Lemma L without (H1)

Date: 2026-09-02T09:23:35+09:00

Agent: Claude (Fable 5.1)

## Scope and status

Two cover-free theorems that remove hypothesis (H1) from Claim 105
and prove Claim 93's Lemma L outright.  Both are `proved/agent`;
their consequences are audited over 481 algebras (the 153-algebra
audit strata plus all 328 positive-definite connected seven-point
incidence algebras): `verify_one_arrow_anchoring.py`,
`verify_shared_radical_anchoring.py`.  Two further censuses locate
the exact remaining content of residue `(A)`:
`verify_unanchored_charge_occurrences.py`,
`verify_three_mesh_unanchored_columns.py`.

Setting: `A = kQ/I` a basic representation-finite bound path algebra
over an algebraically closed field, `P_x` the indecomposable
projective at vertex `x`, `S_x = top P_x`, `I_x = I(S_x)`, `nu`
the Nakayama functor (`nu P_x = I_x`).  For a nonprojective
indecomposable `M`, `alpha(M)` is the number of indecomposable
summands of the middle term of the almost split sequence ending at
`M`; `M` is *anchored* when `alpha(M) = 1`.  Nothing below uses
coverings, hammocks, or von Hoehne.

## Theorem 1 (one-arrow anchoring)

*Let `gamma = S_x` be a simple nonprojective module, `P = P_x`,
`R = rad P`, and `0 -> tau gamma -> E -> gamma -> 0` the almost
split sequence ending at `gamma`.  Then `E` embeds in
`I(top R) = nu(P(R))`.  Consequently `alpha(gamma)` is at most the
number of arrows starting at `x`, and if exactly one arrow starts
at `x` (equivalently `top R` is simple), then `alpha(gamma) = 1`.*

Proof.  Let `Q -> P -> gamma -> 0` be the minimal projective
presentation, so `Q = P(R)` is the projective cover of `R` and
`nu Q = I(top R)`.  By definition of the Auslander--Reiten
translate, `0 -> tau gamma --j--> nu Q -> nu P` is exact, with `j`
a monomorphism.  Since `tau gamma` is not injective, `j` is not a
split monomorphism, so it factors through the left almost split
map `u: tau gamma -> E`: `j = w u` for some `w: E -> nu Q`.  Put
`T = w(E)`.  Then `T` contains `j(tau gamma)`, and
`T / j(tau gamma)` is a quotient of `E / u(tau gamma) = gamma`,
hence is `0` or `gamma`.  If it were `0`, then `w` would map `E`
onto `j(tau gamma) = tau gamma` with `w u = j` an isomorphism onto
its image, so `u` would be a split monomorphism, contradicting that
almost split sequences do not split.  Hence
`length T = length(tau gamma) + 1 = length E`, and the surjection
`w: E -> T` is an isomorphism.  So `E` is isomorphic to a submodule
of `nu Q = I(top R)`.

The number of indecomposable summands of a submodule of an injective
module is at most the number of summands of the injective (each
summand of `E` has nonzero socle, and `soc E` embeds in
`soc I(top R) = top R`), so `alpha(gamma) <= length(top R)`, which
is the number of arrows starting at `x`.  If `top R` is simple,
`I(top R)` is an indecomposable injective with simple socle, every
nonzero submodule of it is indecomposable, and `alpha(gamma) = 1`.
QED

## Theorem 2 (shared-radical anchoring)

*Let `P !~ P'` be indecomposable projectives with
`rad P ~ rad P' =: R != 0`.  Then `top R` is simple (so `R` is
local, in particular indecomposable), and
`alpha(top P) = alpha(top P') = 1`.*

Proof.  Let `x != x'` be the vertices of `P`, `P'`.  For an
admissible quotient `kQ/I`, `rad P_x / rad^2 P_x` is the direct sum
of the simples at the targets of the arrows starting at `x`, with
multiplicity.  Since `rad P_x ~ rad P_x'`, the vertices `x` and
`x'` have the same multiset of arrow targets.  Suppose
`length(top R) >= 2`.  Either some target `c` occurs twice, giving
two parallel arrows `x -> c`, or two distinct targets `c != d`
occur, giving arrows `x -> c`, `x -> d`, `x' -> c`, `x' -> d`.
Let `Q'` be the subquiver of `Q` on these vertices with only these
arrows.  `Q'` has no path of length two, so the path algebra `kQ'`
is a quotient of `A`: killing the other idempotents and arrows maps
`kQ` onto `kQ'`, and the admissible ideal `I` (spanned by paths of
length at least two) maps to zero.  The underlying graph of `Q'` is
the Kronecker graph or a four-cycle, neither of which is Dynkin, so
`kQ'` is representation-infinite by Gabriel's theorem, and so is
`A`, since every `kQ'`-module is an `A`-module.  Contradiction.
Hence `top R` is simple, `R` is local, and Theorem 1 applied to
`gamma = top P` (nonprojective because `R != 0`) and to `top P'`
gives `alpha = 1` for both.  QED

Remark.  Theorem 2 needs neither slot-freeness nor any mesh
hypothesis.  In particular Claim 105's (H1) is unnecessary: the
conclusion `alpha(gamma) = alpha(gamma') = 1` holds for any two
radeq columns `P !~ P'` of a `(3,3)` mesh, since `rad P ~ rad P'
~ tau X`.  The canonical anchor occurrence of `gamma` is the upper
arm of the one-mesh `0 -> tau gamma -> E -> gamma -> 0`; it differs
from the radeq occurrence `R -> P` because `E ~ P` would force
`gamma ~ X`.

## Corollary (Lemma L, unconditional)

At a `(3,3)` mesh with two radical-equality columns, both radeq
tops are anchored.  Hence no radeq column of a multi-radeq `(3,3)`
mesh leaks, and dually at `(0,0)` meshes.  Residue `(A)`'s
"never-dim-1" and (H1) items are both closed.

## Audit

Strata: `--hered --inc4 --inc5 0 29 --inc6 0 102` (153 algebras)
and `--poset7 0 328`; 481 algebras in total.

```text
check                                                         153-stratum   poset7
Theorem 1: one arrow out => alpha(top) = 1                     444/444     1141/1141
Theorem 1: alpha(top) <= arrows out, all simple nonprojectives  600/600     1629/1629
Theorem 1: soc E <= top R and dim E <= dim I(top R)            600/600     1629/1629
Theorem 2: shared indecomposable radical => alpha(top) = 1     196/196      486/486
Theorem 2: shared radical => top R simple                      196/196      486/486
```

Observed but not proved: in every shared case `R` is itself
projective (682/682).  Meshes carrying a shared-radical pair have
types `(2,2,2)`, `(3,2,3)`, `(3,3,3)` only (alpha, p, q).

## What is left of residue (A)

Residue `(A)` is three same-polarity leaks at one `(3,3)` mesh.  A
leak column has an unanchored simple upper cokernel.  By the
Corollary, at most one column with projective middle can leak.  The
open content is therefore:

**Lemma Y (open).**  At a `(3,3)` mesh, an upper monic arm with
simple unanchored cokernel has projective middle (equivalently, is a
radeq column).

Census (`verify_three_mesh_unanchored_columns.py`): across both
strata there are exactly 5 unanchored simple upper cokernels at
`(3,3)` meshes, all with projective middles, while at types
`(1,2)`, `(1,3)`, `(2,3)` unanchored simple upper cokernels with
nonprojective middles (`alpha(middle) = 2`) are common (17 in the
153-stratum, 77 in poset7).  So Lemma Y is specific to the
all-monic type; any proof must use the monicity of the other upper
arms.

Supporting census (`verify_unanchored_charge_occurrences.py`): an
unanchored simple `gamma` whose projective cover has decomposable
radical occurs as the cokernel of NO irreducible monomorphism
(284/284), and one whose cover has indecomposable radical always has
the projective occurrence `rad P -> P` among its occurrences
(155/155); every singleton occurrence is that projective one
(61/61).  Theorem 1 explains half of this: an unanchored simple has
at least two arrows out of its vertex.

The terminal/ambient projectivity question of Claim 105 remains: the
theorems are module-category statements and apply verbatim in the
terminal category of Claim 30 with "projective" read there.

## Canonical implications

- Claim 105 loses hypothesis (H1); record Theorems 1--2 as Claim 106.
- Residue `(A)` = Lemma Y (+ the terminal/ambient reading).
- Theorem 1's bound `alpha(S_x) <= out-degree(x)` is a general tool
  for the `(NS)` program: `(NS)` fails only at simples with at least
  two outgoing arrows.
