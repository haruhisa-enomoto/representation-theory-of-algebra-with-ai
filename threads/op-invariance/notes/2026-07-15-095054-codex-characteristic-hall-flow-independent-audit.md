Date: 2026-07-15T09:50:54+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: native-relative-op, translation-quiver-realizability

# Independent audit of the characteristic Hall and boundary-flow checkpoint

## Verdict

The finite-graph theorems and exact computational scopes in
`2026-07-15-094125-codex-cross-rank-characteristic-hall-and-flow-obstructions.md`
check out.  I independently verified the integral-flow decomposition and
Dulmage--Mendelsohn tight-set arguments, inspected the support construction,
and reran the complete `--characteristic-wave` verifier.

Characteristic Hall itself remains a conjecture.  The flow formulation is
equivalent to a perfect matching once the layered network is fixed; its value
is that it exposes internal mesh divergence and tangent leakage, not that it
weakens the remaining theorem.

## 1. Proof audit

In the layered network, each boundary source has no incoming arc and prescribed
divergence `+1`, and each boundary sink has no outgoing arc and divergence
`-1`.  A nonnegative integral flow therefore has exactly one unit leaving each
source and entering each sink.  Since the ambient presentation is acyclic, the
network has no directed cycle; the usual integral flow decomposition consists
only of unit source-to-sink paths.  Summing divergence first gives equal shore
sizes, and the paths give a bijection whose endpoint pairs are edges of the
whole-characteristic support graph.  Conversely, choosing one realizing path
for every edge of a perfect matching produces the required unit-divergence
flow.  Thus the two statements are exactly equivalent.

For a fixed perfect matching `mu:D->E`, one always has
`mu(S) subset N(S)` and `|mu(S)|=|S|`.  Hence `S` is Hall-tight precisely when
`N(S)=mu(S)`, equivalently when no support edge goes from `S` to
`mu(D-S)`.  In the directed quotient `d->d'` iff `d~mu(d')`, these are exactly
the successor-closed subsets.  The inclusion-minimal nonempty such subsets are
the sink SCCs: a sink SCC is successor-closed, while strong connectivity
prevents a nonempty proper successor-closed subset within it.  This proves the
stated conditional DM characterization without adding any categorical Hall
input.

The implementation of the support relation agrees with its definition.  It
adds the two direct-contact clauses and otherwise joins `d` to `e` exactly when
some minus singleton witness reaches some plus singleton witness in the full
ambient directed quiver.  The cross pairs enumerated are precisely those with
`B-C` contained in the plus mandatory mark and `C-B` contained in the minus
mark, i.e. the mandatory-cell intersection criterion.

## 2. Independent computation

I ran

```text
uv run python -m py_compile experiments/op-invariance/mandatory_rank_purity_tq_audit.py
uv run python experiments/op-invariance/mandatory_rank_purity_tq_audit.py --characteristic-wave
```

The run completed in `16.6` seconds with every locked check true.  It reproduced
the exhaustive exact counts `2,12,156,3942` through `n=5`, zero Hall or rank
failures there, zero failures on all nine exact controls, and zero failures on
all `120` targeted connected exact `n=7` completions.  It also reproduced the
exact route obstructions: a singular matchable support matrix, induced `2K2`
support at `n=4` and in `A4_mixed`, the singular crossing path-transfer matrix,
the noncomplete D4 tight component, and the noncomplete minimal A5 tight block.

These are presentation-counted and targeted-control statements.  They do not
assert unbounded translation-quiver Hall, positive-additive realizability of
the `n=7` completions, or a representation-theoretic flow construction.

## 3. Exact status

- `proved/agent`, independently reproved: conditional integral boundary-flow
  theorem and matching-dependent DM tight-set characterization.
- `verified-computationally`: characteristic Hall in the exact scopes stated
  above.
- `refuted` as universal shortcuts: raw support/path determinant,
  complete-component, Ferrers/chain-support, and complete-tight-block forms.
- `open`: characteristic Hall, universal cross-rank purity, and cancellation
  of hammock tangent leakage in the proposed categorical flow.

## Proposed ledger changes

- Adopt the parent note's characteristic Hall checkpoint and exact verification
  scopes, adding `independently reproved: codex 2026-07-15` only to the two
  conditional finite-graph propositions.
- Keep the categorical unit-flow construction and universal cross-rank purity
  explicitly open.
