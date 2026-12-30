Date: 2026-07-15T09:58:18+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, rewriting-confluence

# Independent audit of length-controlled hull-plateau termination

## Verdict

The termination, boundary-extremum, and conditional contraction statements in
`2026-07-15-095306-codex-length-controlled-hull-plateau-termination-and-three-control-repair.md`
are correct.  I independently checked the proofs and reran the permanent
three-control verifier.  The intrinsic length rule repairs the exact lollipop
without changing Nakayama or diamond, but universal completeness, confluence,
and source uniqueness remain open.

## Proof audit

Order the hull pairs by growth of `Fac(I_R)` and reverse growth of `Sub(P_R)`.
Every strict pivot strictly raises this finite poset value.  A selected plateau
pivot fixes it and strictly lowers

```text
lambda(R)=sum_(Z in R) length_A(Z).
```

After choosing any order-preserving rank of the finite hull-pair poset, the
lexicographic potential `(hull rank,-lambda)` strictly increases on every
edge.  This proves acyclicity and termination without assuming that all
genuine plateau moves lower length.

The earlier Q-source and S-sink arguments use genuine hull-admissibility, not
strict reducedness.  A Q boundary cannot receive such a pivot because the
removed noninjective coordinate would have to lie in its closed injective
hull; an S boundary cannot emit one because the new kernel summand would have
to lie outside its already closed projective submodule hull.  Hence adding
the selected plateau moves preserves both one-way boundary implications.

Weakly contracting all genuine plateau edges also gives an acyclic quotient:
each plateau component has one fixed hull pair and every remaining strict edge
raises it.  The stated singleton-boundary-fiber hypothesis is a valid
sufficient condition for preserving boundary multiplicity/extrema under this
more aggressive contraction; it is not asserted to be necessary.

## Independent computation

I ran

```text
uv run python -m py_compile experiments/op-invariance/long_pivot_plateau_fiber_audit.py
uv run python experiments/op-invariance/long_pivot_plateau_fiber_audit.py
```

All seven summary checks returned true.  The source hash matched the freshly
regenerated long-approximation certificate.  Nakayama and diamond again have
no plateau edge.  The lollipop has precisely `97->49` and `99->51`; the stored
composition lengths fall by two on both, so both are selected.  The repaired
one-object graph has ten edges and six boundary-aligned literal-USO components.
Adding the already audited reduced block edges gives twelve edges and two
joinable critical pairs without changing the six components.

## Exact status

- `proved/agent`, independently reproved: lexicographic plateau termination,
  preservation of Q-source/S-sink implications, and conditional acyclic
  plateau contraction.
- `verified-computationally`: the length rule and safe contraction condition
  on Nakayama, diamond, and lollipop.
- `open`: universal boundary completeness/local confluence, fixed-`A` source
  uniqueness, and whether every required plateau move can be chosen with a
  monotone secondary potential.

## Proposed ledger changes

- Extend row 32/O8 with the proved length-controlled plateau mechanism and its
  exact three-control status, while retaining the refutation of the reduced
  one-object and reduced balanced-block theorems.
