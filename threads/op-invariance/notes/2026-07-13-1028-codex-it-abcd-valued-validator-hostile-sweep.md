Date: 2026-07-13
Agent: codex
Type: correction

# Exact valued-TQ audit of the Igusa--Todorov battery and hostile sweep

## Purpose

Independently audit `experiments/op-invariance/it_abcd_battery.py` against the
Igusa--Todorov A--D statement and remove the unspoken assumption that every
input is already a valued translation quiver.  Then run a fixed-seed abstract
quiver sweep outside the bound-quiver presentation census.

The checked OCR is
`references/derived/hammock-axioms/text/igusa-todorov-numerical-characterization.txt`:

- Euler initialization and recurrence: lines 90--104;
- valued translation-quiver axioms: Definition 1.7, lines 120--128;
- condition D: lines 169--172;
- weak condition C and A--D theorem: Main Theorem 2.1, lines 218--233.

## Battery corrections

The earlier battery was sound only after assuming an unvalued translation
quiver and did not check that assumption.  The repaired battery now:

1. supports vertex weights and arrow data `(source,target,d,dprime)`;
2. initializes `chi_0(x,y)=n_x delta_xy`, rather than the unit matrix in the
   genuinely valued case;
3. tests A with the first zero pair beginning by `m=4n-1` exactly;
4. checks positivity/integrality of weights and valuations, the symmetrizer
   equation `n_x d'_(x,y)=d_(x,y)n_y`, tau injectivity, tau preservation of
   vertex weights, and the full zero-extended valued mesh equation
   `d'_(y,x)=d_(tau(x),y)` for every nonprojective `x` and every vertex `y`;
5. checks D as `(1,d)` or `(d,1)`, `d in {1,2,3}`;
6. allows loops (the definition does not exclude them, and the real lollipop
   control has one) while rejecting repeated ordered arrows, since
   multiplicity belongs in the valuation.

Nine positive/adversarial regressions exercise a mirrored non-unit valuation,
a valid loop, a missing forced mesh arrow, a bad symmetrizer, noninjective tau,
a tau-weight mismatch, a duplicate arrow, a nonintegral endpoint, and a
structurally valid but D-invalid `(2,2)` arrow.  All pass.

The only interpretive convention retained from the previous checker is weak C
at depth zero for a simple injective.  The OCR says the socle depth `j` is
positive, but `chi_0(q,q)=n_q` and the proof's socle-inclusion construction put
a simple injective at depth zero; all five real controls require that reading.
The code and result now state this caveat explicitly.

## Regression outcome

The five real AR controls are still accepted:

- `A3_fork`, `D4_star`, `comm_square`, `A3_rad2`, `lollipop`.

All 90 previously committed asymmetric specimens are rejected.  More
importantly, the two untracked size-10 candidates in
`data/op-invariance/counterexample_tq_size10_20260713.json` are not translation
quivers:

- candidate 1 has `tau(4)=2` and `2->6` but omits the forced `6->4`;
- candidate 2 has `tau(5)=3` and `3->6` but omits the forced `6->5`.

Thus neither is an A--D-valid counterexample.

## Independent safe knitter

The new durable experiment is
`experiments/op-invariance/it_abcd_valued_hostile_sweep.py`.  It works directly
in the abstract valued translation-quiver category.  A vertex remains open
only while its successor set may grow.  When `z=tau^{-1}(x)` is created, every
arrow `x->y` with valuation `(d,d')` forces `y->z` with valuation `(d',d)`, and
`x` is then closed.  The move is allowed only when every such `y` is still
open, so none of those added arrows can change an already completed mesh.
Every completed candidate is nevertheless passed through the independent
validator before A--D.

For ladder profiles, the original arrow is expanded `d'` times.  Formal
reversal reverses the arrow, swaps the valuation, and inverts tau, so the
reversed arrow is expanded `d` times.

Official command:

```text
bash tools/uv-run python experiments/op-invariance/it_abcd_valued_hostile_sweep.py --write
```

Fixed seed `20260713`, 100,000 trials, random caps 6--11:

- 100,000 / 100,000 generated candidates passed the valued-TQ validator;
- A--D accepted 5,776 raw candidates;
- after exact labeled deduplication (arrow order ignored) and `n>=4`, 2,189
  candidates received exhaustive forward/reverse ladder profiles;
- 1,854 had arrows and nonempty tau, 880 had a genuinely non-unit valuation,
  19 were connected, and 10 were both connected and non-unit-valued;
- 2,189 profiles were symmetric, 0 asymmetric, and 0 nonterminating.

Artifacts:

- `data/op-invariance/it_abcd_valued_hostile_sweep.json`;
- `results/op-invariance/it_abcd_valued_hostile_sweep.md`.

This is a materially stronger falsification sample than the 602-case run, and
it is structurally valid by construction and independent validation.  It is
not a proof: exact labeled candidates are not claimed pairwise nonisomorphic,
and only 19 accepted deduplicated candidates are connected.

## Proposed ledger changes

None in this task; the campaign coordinator should decide whether to replace
the earlier 602-case computational evidence with this corrected valued-TQ
artifact.
