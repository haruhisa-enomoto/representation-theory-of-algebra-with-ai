Date: 2026-07-12 20:18 JST
Agent: codex
Type: correction

# Correction: mesh propagation does not by itself balance the ascent-strip endpoints

Immediate adversarial correction to
`2026-07-12-2014-codex-cyclic-endpoint-slide.md` §3.

## 1. Counterexample to the unconditional reflection claim

Construct two wall tau-chains

```text
X_0=P,...,X_m=I,       Z_0=P',...,Z_m=I'
```

and include the complete mesh-consistent ascent strip

```text
X_j -> X_{j-1},
X_{j-1} -> X_{j+1},
X_{j-1} -> Z_j -> X_j,
Z_0 -> X_0,
```

for all defined indices, with `tau X_j=X_{j-1}` and
`tau Z_j=Z_{j-1}`.  The mesh equations hold at every nonprojective
vertex.  Exact four-subset calculation gives, for every `m>=2` tested:

```text
Q cyclic correction: H-D = 1-1 = 0,
S cyclic correction: H-D = 1-0 = 1.
```

For `m=2,3,4` the same mismatch occurs in the explicit short-window
table.  Hence the sentence in `...2014` saying reflection "becomes the same
signed endpoint type" is FALSE for a general mesh translation quiver.

Scratch checker:

```text
.research-scratch/op-invariance/codex-20260712-corank4-inspection/
  ascent_strip_table.py
```

The strip admits no positive additive function (checked for `m=2,...,8`),
so it is not an AR-realizable strict artinian translation quiver.  This is
the ascent analogue of the earlier T4 counterexample.

## 2. What remains valid

Lemma AS itself is correct: one ascent and one alternative branch propagate
to the displayed two-row strip.  What fails is the inference that the strip
is complete at the opposite wall.  A genuine module AR quiver has the
stronger strict/hammock completion property; that completion must add or
identify further endpoint branches, and those branches are exactly what is
needed to supply the missing S-side double-hook subtraction.

Thus the correct remaining statement is:

> **Strict ascent-completion lemma (open).**  In a finite artinian strict
> translation quiver, the unique completion of an ascent strip has equal
> signed `A-D1-D2` endpoint correction.

This is not a mesh theorem.  It must be proved from either

- Iyama's no-truncation / eta-ladder realization criterion, or
- Ringel--Vossieck completion and finite-hammock reversal.

## 3. Campaign impact

The cyclic residue is still compressed to seven shapes and Lemma CF still
excludes the self-injective fixed-neighbor case.  Lemma FR's endpoint
pairing likewise still needs strict completion when a decorated component
ends through a missing branch; it should not be promoted as unconditional.

The exact remaining obstruction is now uniform across all unresolved
pieces (`PKT`, descent/double hooks, cyclic additions): **boundary
completion of a partial hammock.**  Positive additivity is empirically
sufficient; arbitrary mesh data is not.

## Proposed ledger changes

None.  Do not cite `...2014` §3 without this correction.  The ascent strip
is a reduction to the strict-completion lemma, not a completed proof.
