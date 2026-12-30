Date: 2026-07-17T17:08:53+09:00
Agent: codex
Type: correction
Campaign: representation-directed-zero-flux
Strand: intrinsic translation-quiver structure
Related strands: Coxeter/mesh injectivity, killed-green-duality

# Correction: exclude oppositely oriented ladders as well as parallel ladders

The local-ladder proof in
`2026-07-17-165322-local-two-orbit-ladders-remove-global-si.md` explicitly
excludes loops and two ladder orbits having the same orientation between two
fixed `tau`-orbits.  Its conclusion that there is only one ladder for an
unordered adjacent pair also uses the following immediate acyclicity
argument, which should be stated.

Suppose there were oppositely oriented terminal representatives

```text
x -> p_Y,        y -> p_X,
```

where `p_X,p_Y` are the projective ends of the two `tau`-orbits,
`x` lies in the `X`-orbit, and `y` lies in the `Y`-orbit.  Nonzero middles
give directed paths along each orbit from its projective end to every later
member.  Consequently

```text
p_X -> ... -> x -> p_Y -> ... -> y -> p_X
```

is an oriented cycle, contradicting representation-directedness.  Hence two
fixed orbit vertices support neither parallel nor antiparallel arrow
ladders.  Together with the earlier argument, there is exactly one maximal
alternating ladder for every edge of the simple orbit graph.

This is also the direct proof of the acyclicity assertion implicit in ASS
IX.4.6 for the two-vertex case.  It completes the uniqueness sentence used
in section 1 of
`2026-07-17-170538-representation-directed-graded-op-proof-synthesis.md`;
the remaining proof chain is unchanged.

## Proposed ledger changes

- Cite this correction with the intrinsic two-orbit ladder theorem and the
  graded-OP proof synthesis.
