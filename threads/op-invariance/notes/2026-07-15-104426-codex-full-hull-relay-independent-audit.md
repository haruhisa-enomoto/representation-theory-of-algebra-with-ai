Date: 2026-07-15T10:44:26+09:00
Agent: codex
Type: computation
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, rewriting-confluence

# Independent audit: full-hull quotient and representative relay

## Verdict

The full-hull quotient calculation and the lollipop representative-relay
obstruction in
`2026-07-15-103704-codex-full-hull-quotient-and-representative-relay-obstruction.md`
survive independent audit.

The quotient relation is correctly existential: a strict class edge is
retained when some representatives support a genuine strict pivot.  Boundary
rigidity makes every boundary class singleton, and strict hull growth makes
the class graph acyclic.  Forward/reverse completeness plus local
(co)confluence on boundary-relevant components therefore has the claimed
Newman-lemma consequence.

The lollipop data give two exact nontrivial fixed-rank hull classes,

```text
{49,97}, {51,99}.
```

Their strict signatures really differ by representative.  The first class is
entered only through `112->97` and exited only through `49->81`; the second is
entered through `114->99` and exited through `51->83`.  Hence no representative
of either class carries both directions.  The certified plateau arrows
`97->49` and `99->51` are the necessary relays.  This refutes descent to a
single or representative-independent strict pivot rule on hull pairs.

## Independent regeneration

I independently regenerated the underlying QPA/module certificate, then its
two derived analyzers:

```bash
uv run python experiments/op-invariance/long_approximation_pivot_audit.py
uv run python experiments/op-invariance/long_pivot_plateau_fiber_audit.py
uv run python experiments/op-invariance/long_pivot_full_hull_quotient_audit.py
```

The source run reproduced the five exact control counts, including the
lollipop's `16` hereditary states, Q/S counts `6/6`, eight strict edges, eight
strict components, and failed strict boundary pattern.  The full-hull analyzer
then reproduced `11/11`, `70/70`, and `16/14` state/class counts for Nakayama,
diamond, and lollipop; exactly two nontrivial plateau-connected lollipop
classes; relevant forward/reverse completeness; confluence/co-confluence; and
exactly two representative-dependent relay classes.  Every permanent check
returned true.

The added source fields merely retain the already-computed fixed-rank quotient
and submodule hull masks and boundary flags; they do not alter the module,
closure, heredity, approximation, or edge calculation.

## Scope

The positive quotient conditions are verified only on the three named `GF(2)`
controls.  The representative-independence refutation is exact and realizable
on the lollipop.  Universally open are plateau connectivity between entry and
exit representatives, class-level completeness, and class-level
(co)confluence.

## Proposed ledger changes

- Record strict successor/predecessor representative independence as
  `refuted` by the two lollipop relay classes.
- Record the exact three-control full-hull quotient scope at
  `verified-computationally`.
- Refocus O8 on a genuine hull-relay theorem joining entry and exit
  representatives before testing existential strict-quotient completeness and
  (co)confluence; keep fixed-`A` alignment and OP open.
