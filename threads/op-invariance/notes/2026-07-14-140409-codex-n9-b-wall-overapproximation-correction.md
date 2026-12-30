Date: 2026-07-14T14:04:09+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: mechanism-guided realization/refutation
Related strands: factor-tau ladder death geometry

# Correction: the n=9 zero-hit run is a safe over-approximation, with an exact corrected-wall subcount

## 1. Audit verdict

The zero-hit conclusion in
`2026-07-14-135113-codex-affine-d5-n9-exact-completion-exclusion.md`
is sound.  Its description of all 70,546 structural candidates as the exact
theorem-selected stratum is too strong after the later `b`-wall addendum
`2026-07-14-134940-codex-injective-b-arm-epimorphism-addendum.md`.

That addendum proves that an outside `b`-arm carrier cannot be simultaneously
projective and injective.  The permanent run deliberately did not impose
this last status filter.  It therefore searched a **larger** class containing
the exact actual-AR stratum.  This is a safe over-approximation, not an
overrestriction: zero A--D hits in the larger class still proves zero hits in
the theorem-selected class.

The paired artifacts have now been regenerated to state this scope explicitly
and to report both count layers:

```text
experiments/op-invariance/c5_rbz_affine_d5_n9.py
data/op-invariance/c5_rbz_affine_d5_n9.json
results/op-invariance/c5_rbz_affine_d5_n9.md.
```

## 2. Reproduced larger run

The exact full run at `2026-07-14T14:03:02+09:00` gives

```text
selected partial tau maps:             55
core-inconsistent tau maps:            24
admissible tau maps:                   31
Boolean arrow-orbit assignments: 1,085,738
structural over-approximation:      70,546
disconnected:                       1,118
connected A--D tests:              69,428
fail condition A:                  69,424
fail condition B:                       4
accepted A--D completions:               0.
```

An independent audit reproduced these figures in 56.8 seconds with maximum
resident memory 42,472 KB.  It checked all partial translations, equality
orbits, required and forbidden arrows, mesh closures, Four-Term caps, and
the corrected `z`-carrier status.  It found no missing translation or arrow
assignment and no unsafe extra restriction.

## 3. Exact corrected `b`-wall sub-stratum

Among the 70,546 structural candidates, exactly 51,200 contain a forbidden
projective-injective outside `b` carrier.  Removing only those candidates
gives the exact corrected-wall layer

```text
exact structural candidates:       19,346
exact disconnected candidates:        606
exact connected A--D tests:        18,740
exact fail condition A:            18,736
exact fail condition B:                 4
exact accepted A--D completions:         0.             (3.1)
```

The main enumerator now records these subcounts during the same exhaustive
run.  Both valid `b` branches remain present:

```text
noninjective carrier: its inverse translate exists;
injective carrier: nonprojective, with the two adjacent maps proper epis.
```

The excluded status is only projective-injective.  Thus (3.1) is the exact
theorem-selected nine-vertex wall stratum, while the larger zero-hit run is a
strictly stronger computational certificate.

## 4. Corrected interpretation

The phrases “exact theorem-selected completion search” in the 13:51 note and
“exact theorem-selected n=9 completion run” in
`2026-07-14-134229-codex-rbz-affine-d5-collision-and-n9-correction.md`
must be read through this correction:

```text
the tau/orbit enumeration is exact;
the reported 69,428 A--D tests form a theorem-containing over-approximation;
the exact corrected-wall sub-stratum consists of the 18,740 tests in (3.1).
```

The durable conclusion is unchanged:

```text
no connected unvalued A--D completion of the strict R=b+z core
exists on at most nine vertices.
```

The limitations are unchanged as well: valued completions, ten or more
vertices, actual realizability in arbitrary size, and signed-current
allocation remain open.

## Proposed ledger changes

- Record bounded unvalued nonrealizability through `n=9`, with the larger
  zero-hit run explicitly labelled a safe over-approximation and the exact
  corrected-wall subcounts (3.1).
- Do not describe all 69,428 tested candidates as satisfying every later
  `b`-wall theorem.
- Keep the evidence status `verified-computationally`; no proof-status upgrade
  follows from the audit.
