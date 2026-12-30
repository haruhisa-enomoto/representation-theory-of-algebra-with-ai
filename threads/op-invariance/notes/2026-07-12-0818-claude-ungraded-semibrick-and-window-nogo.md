Date: 2026-07-12 08:18 JST
Agent: claude
Type: proof

# The ungraded semibrick fiber identity is also false, and sequential defect windows do not close

Campaign context: OP/weak-OP relaunch round
(`2026-07-12-0940-claude-opweak-campaign-mandate.md` — the 0940 stamp is the
mandate's opaque campaign ID, filed before this note). Route W1 of that
mandate conjectured that some refutations filed by the 2026-07-11 campaign
kill only the GRADED form of a refinement, leaving a weak-OP-specific
ungraded mechanism alive. For the lead candidate — the same-semibrick
interval-fiber identity of
`2026-07-11-1856-semibrick-extension-fiber-obstruction.md` — this note
settles the question negatively by hand, and then records a certified
computational no-go for sequential (suffix-window / transfer-matrix)
conservation-law proofs of weak OP.

Conventions: as the op-invariance ledger header (right modules; quotient
closure under quotients of direct sums).

## 1. Hand refutation of the ungraded same-semibrick fiber identity

The certified witness in the 1856 note (singleton semibrick `{M[1,3]}`,
weights `q^3` vs `q^4`) has EQUAL fiber cardinalities `1 = 1`, so it refutes
only the graded identity; the five-defect list there is explicitly an
uncertified scratch diagnostic. The weak version therefore had no certified
refutation. Here is one.

Let `A = k(1 -> 2 <- 3)` (hereditary fork), with indecomposables
`S_1, S_2, S_3, M_{12} = M[1,2], M_{23} = M[2,3], M = M[1,3]`. Recall the
almost-split sequence

```text
0 -> S_2 -> M_{12} + M_{23} -> M -> 0,                          (1.1)
```

that the indecomposable proper quotients of `M` are `S_1` and `S_3`
(`M/S_2 = S_1 + S_3`, `M/M_{12} = S_3`, `M/M_{23} = S_1`), and that the
indecomposable proper submodules of `M` are `S_2, M_{12}, M_{23}`.

Take the semibrick `S = {S_1, S_2, S_3}`. Then `Fac S = Sub S = S` and
`T(S) = F(S) = mod A`, so by the interval-fiber theorem of the 1856 note the
two fibers are

```text
fib_Q(S) = {C in L_Q : S subset C},     fib_S(S) = {D in L_S : S subset D}.
```

Both are determined by their intersection with `{M_{12}, M_{23}, M}`.

Quotient side: a subset `X subset {M_{12}, M_{23}, M}` gives a
quotient-closed `S cup X` iff it is closed under the only two constraints
that survive above `S`: the AR epimorphism (1.1) forces
`M_{12}, M_{23} in X => M in X`, and every proper quotient of each of
`M_{12}, M_{23}, M` is simple, hence already in `S`. The closed choices are

```text
{}, {M_{12}}, {M_{23}}, {M}, {M_{12},M}, {M_{23},M}, {M_{12},M_{23},M},
```

seven in all; only `{M_{12}, M_{23}}` is excluded.

Submodule side: `M in X` forces `M_{12}, M_{23} in X` (they are submodules
of `M`), while `M_{12}, M_{23}` have only the simple submodule `S_2`. The
closed choices are

```text
{}, {M_{12}}, {M_{23}}, {M_{12},M_{23}}, {M_{12},M_{23},M},
```

five in all.

So the paired fibers over the SAME semibrick have cardinalities

```text
|fib_Q(S)| = 7  !=  5 = |fib_S(S)|.                              (1.2)
```

The same-semibrick fiber identity is false at `q = 1`, not only gradedly.
(Consistency check: the graded defect of this semibrick is `q^4 + q^5`,
matching the scratch list of the 1856 note; the count defect `+2` must be —
and is — cancelled by other semibricks, since hereditary weak OP holds.)

Verdict: the graded-vs-ungraded gap does NOT rescue the semibrick
interval-fiber route. Its 1856 blocked status extends verbatim to weak OP.

## 2. Sequential suffix-window no-go for the q=1 defect function

For a partial assignment `sigma` (some indecomposables forced into `C`,
some forced out), define

```text
defect(sigma) = #{C in L_Q extending sigma} - #{C in L_S extending sigma}.
```

Weak OP for the algebra is `defect(empty) = 0`, and defect is additive under
branching on any undecided module. Every transfer-matrix-style proof along a
module order needs `defect(sigma)` to be computable from a BOUNDED suffix
window of `sigma`.

Certified computation (paired artifacts:
`experiments/op-invariance/defect_window_probe.py`,
`data/op-invariance/defect_window_probe_v1.json`,
`results/op-invariance/defect_window_probe_v1.md`; Horn systems extracted
from the QPA engine over `GF(2)`; profiles cross-checked against the engine):
on the battery `A3` fork, `A3` line, rad-square-zero `A3`, hereditary `D4`
star, dual `x^3` lollipop, and the crossing algebra, in QPA knitting order
and its reversal, the minimal suffix window at branch-tree level `L` is at
least `L - 4` (usually `L` or `L - 1`) at every level with nonzero defects.
The window grows linearly with the level on all six algebras.

Verdict: there is NO bounded suffix-window compression of the defect
function in these orders; a sequential conservation-law/automaton proof of
weak OP along a module order is impossible in this exact sense. This is the
set-theoretic companion of the linear-intertwiner obstruction of
`2026-07-11-1553-ar-mesh-lattice-interface.md` (which certified that the A3
Möbius defect channels cannot be compressed linearly): neither linear nor
set-window sequential state closes. Any surviving conservation-law proof
must carry non-sequential (separator-tree or global) state.

Scope guard: the computation is exactly the six algebras and two orders
stated; it licenses no claim about cleverly chosen non-suffix orders beyond
the linear-growth pattern observed.

## 3. Independent re-derivation (verification support)

While setting up Section 2, I re-derived by hand, from the trace criterion
and right-almost-split maps: for `C subset ind A` and `Y notin C`,

- if `Y` is projective it is never in `Fac(add C)`;
- if `Y` is non-projective with almost-split sequence
  `0 -> tau Y -> E_Y -> Y -> 0`, then `Y in Fac(add C)` iff
  `Tr_C(E_Y) + tau Y = E_Y`,

and the duals. This agrees exactly with the AR-interface lemma (2.2)/(2.4)
of `2026-07-11-1553-ar-mesh-lattice-interface.md` and with the
projective/injective vertex marking of the coordinate-socle criterion
(`2026-07-11-2328-auslander-socle-criterion-literature-audit.md`).

## Proposed ledger changes

None applied without owner instruction. If recorded:

1. Extend the 1856 dead-end row: the same-semibrick interval-fiber identity
   is refuted in BOTH gradings; ungraded witness = the all-simples semibrick
   of the hereditary `A3` fork, fiber counts `7 != 5`, hand-proved in this
   note (the 1856 certified witness `q^3` vs `q^4` has equal counts and does
   not decide the ungraded case).
2. New blocked-route entry: sequential suffix-window (transfer-matrix)
   conservation for the `q = 1` defect function, refuted on the six-algebra
   battery in knitting order and its reversal
   (`defect_window_probe_v1` paired artifacts); companion to the 1553
   linear-channel obstruction.
3. On the 1553 AR-interface lemma row (if consolidated): add
   `independently reproved: claude 2026-07-12` (hand derivation, Section 3).
