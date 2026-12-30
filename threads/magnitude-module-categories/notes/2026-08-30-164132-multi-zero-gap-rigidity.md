# Multi-zero gap rigidity in the exact tau corpus

Date: 2026-08-30T16:41:32+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note refines Claim 45's exact 748-state tau-transport diagnostic by
recording every linearly cut three-arm block with at least two zero gaps.
The result is `verified-computationally` only in the displayed scope.  It
suggests a stronger global no-hook target but proves no universal transport
inequality.

## 1. Exact profile

The scope is unchanged:

```text
terminal states                748
tau-orbits                   4,836
maximal three-arm blocks       622
```

over `GF(2)`, with QPA right modules, left-to-right path composition, and
uncapped knitting.  Exactly six linearly cut blocks have at least two zero
gaps.  Each profile occurs once:

```text
types                         gaps

(00,03,01,13)                (0,3,0)
(01,13,02,23)                (0,3,0)
(02,23,03,33)                (0,3,0)

(00,03,12,02,23)             (0,2,2,0)
(00,03,12,03,33)             (0,2,2,0)
(01,13,12,03,33)             (0,2,2,0).
```

There is no multi-zero word containing an intervening unit gap.  Thus the
finite profile satisfies the stronger statement

```text
between consecutive zero gaps, every intervening gap is at least two.      (1)
```

The radical-square-zero obstruction of Claim 49 adds another exact
`(0,3,0)` example outside the 748-state corpus and is consistent with `(1)`.

## 2. Proof target suggested by the profile

Claim 50 needs only one intervening gap at least two.  Statement `(1)` is
stronger but has a cleaner dynamic interpretation.  By Claim 48, a zero gap
is a boundary-free level at which all three arms persist with their mono/epi
orientations.  A unit gap loses exactly one net monic transport unit.  The
suggested irreversibility lemma is therefore:

```text
after a zero-persistence level, once a unit-loss level occurs,
the same three-arm block cannot return to zero transport.                  (2)
```

Unlike the refuted finite phase tables, `(2)` is explicitly global.  Its
natural data are the sectional ancestry of the surviving arms or the factor
order of their fixed kernel/cokernel strands.  Brenner's composition-length
no-hook remark could prove the required irreversibility only after those
ancestries are constructed and shown not to merge back.  The source lemma
alone does not provide that global packet graph.

## 3. Exact verification

The durable verifier now records `multi_zero_gap_profile` and retains all
previous failure checks.  Exact command:

```text
uv run python \
  experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py \
  --output data/magnitude-module-categories/tau-orbit-branch-balance.json
```

All previous failure lists remain empty.

## Canonical implications

- Add the six-block exact profile as Claim 52.
- Use unit-loss irreversibility `(2)` as the next global no-hook target.
- Do not present `(1)` or `(2)` as proved outside the finite corpus.

