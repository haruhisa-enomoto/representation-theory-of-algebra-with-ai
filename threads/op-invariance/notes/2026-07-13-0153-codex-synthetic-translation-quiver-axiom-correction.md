Date: 2026-07-13 01:53 JST
Agent: codex
Type: correction

# Correction: the 68 asymmetric synthetic witnesses are not translation quivers

## Outcome

This corrects the synthetic-witness claims in

```text
2026-07-13-0520-claude-op-realizability-boundary.md
2026-07-13-0555-claude-boundary-determines-bulk.md
2026-07-13-0615-claude-bdb-correction-connected.md.
```

The real-algebra controls and their agreement with the ladder engine are not
affected.  However, none of the 68 asymmetric random witnesses in the four
seed certificates is a translation quiver: every one fails the defining
translation-incidence axiom.  Therefore those witnesses do **not** show that
ladder-profile OP fails for translation quivers satisfying A0--A7, and they do
not identify simple/hammock realizability as the first missing axiom.

The certified conclusion is currently narrower: OP can fail for the script's
formally marked, partially knitted quivers.  Whether it can fail after imposing
the actual translation axiom remains open.

## 1. The omitted defining axiom

For an unvalued translation quiver, if `tau(x)` is defined, then for every
vertex `y` one must have, with arrow multiplicities,

```text
mult(y -> x) = mult(tau(x) -> y).                         (TQ)
```

Equivalently, the predecessor multiset of `x` is the successor multiset of
`tau(x)`.  This is part of the definition, before any of A0--A7.  A checkable
local source is Sheila Brenner, *A combinatorial characterisation of finite
Auslander--Reiten quivers*, LNM 1177 (1986), 13--49, extracted as

```text
references/derived/text/brenner-combinatorial-characterisation-finite-ar-quivers.txt
```

at lines 164--176.  The valued form replaces equality by the usual paired
valuations; the recorded synthetic data are explicitly unvalued.

The function `axiom_check` in
`experiments/op-invariance/ladder_profile_translation_quivers.py`, lines
247--292, checks A0--A4 but never checks `(TQ)`.  The random generator creates
`z=tau^(-1)(x)` using the **current** successors of `x` (lines 194--200).
Afterward `x` can acquire a new successor by occurring as a middle vertex in a
later mesh, but the generator does not add the corresponding new predecessor
of `z`.  Thus a valid mesh can become invalid retrospectively.

The positive additive-function proxy A5 does not repair this.  It imposes the
mesh equation only at the declared nonprojective targets plus inequalities at
the two walls.  Without `(TQ)`, the dual source-mesh equations do not follow.

## 2. The advertised 10-vertex witness fails immediately

The A0--A7 witness singled out in the 0520 note is seed 101, trial 3644:

```text
arrows:
0->4, 3->4, 4->5, 5->6, 4->7, 4->9;

tau(6)=4, tau(7)=3, tau(9)=0.
```

At `x=6`, the predecessor multiset is only `{5}`, while the successor multiset
of `tau(6)=4` is `{5,7,9}`.  Concretely,

```text
mult(7 -> 6)=0 != 1=mult(4 -> 7),
mult(9 -> 6)=0 != 1=mult(4 -> 9).                       (2.1)
```

Hence this object is not a translation quiver, regardless of its additive
vector or the remaining A0--A7 proxies.

## 3. Full audit of the recorded asymmetric seeds

The permanent re-verification script

```text
experiments/op-invariance/synthetic_translation_axiom_audit.py
```

checks `(TQ)` on every mismatch in

```text
data/op-invariance/ladder_profile_translation_quivers_ax_seed101.json
data/op-invariance/ladder_profile_translation_quivers_ax_seed202.json
data/op-invariance/ladder_profile_translation_quivers_ax_seed303.json
data/op-invariance/ladder_profile_translation_quivers_ax_seed404.json.
```

Exact command:

```bash
bash tools/uv-run python \
  experiments/op-invariance/synthetic_translation_axiom_audit.py
```

The result is

```text
seed 101: 12 asymmetric, 0 valid translation quivers;
seed 202: 12 asymmetric, 0 valid translation quivers;
seed 303: 21 asymmetric, 0 valid translation quivers;
seed 404: 23 asymmetric, 0 valid translation quivers;
total:    68 asymmetric, 0 valid translation quivers.             (3.1)
```

The paired certificate and summary are

```text
data/op-invariance/synthetic_translation_axiom_audit.json
results/op-invariance/synthetic_translation_axiom_audit.md.
```

## 4. Consequences for the campaign

The following claims from the three corrected notes are unsupported by the
recorded data:

1. ladder-profile OP fails under all translation-quiver axioms A0--A7;
2. no mesh-level proof can establish OP or weak OP;
3. the first missing realizability input has been isolated as the
   simple/hammock layer;
4. the connected or disconnected BDB experiments concern translation
   quivers.

The polynomial convolution correction in the 0615 note is valid arithmetic
for the formal marked objects, but it does not change their scope.

The correct next experiment must generate or filter **genuine** translation
quivers by imposing `(TQ)` throughout knitting, then add the Brenner/Igusa--
Todorov hammock condition as a strictly later realizability tier.  Until that
rerun, the pure translation-quiver version of OP remains viable; hammock data
may still be essential, but the present witnesses do not prove that they are.

This correction does not assert OP for all translation quivers.  It removes an
invalid counterexample family and restores the question to open status.

## Proposed ledger changes

None without owner instruction.  If the synthetic realizability work is later
recorded, do not record the A0--A7 insufficiency or BDB claims at
translation-quiver scope from the current four seed files.  Record (3.1) as a
correction and require `(TQ)` in every regenerated witness.
