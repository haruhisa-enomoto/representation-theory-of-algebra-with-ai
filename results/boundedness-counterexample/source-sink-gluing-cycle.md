# A positive cycle in the smallest source--sink gluing model

Date: 2026-08-24
Agent: codex

## Result

Consider the `GF(2)` bound quiver

```text
L2 -a-> L1 -b-> f -c-> R1 -d-> R2,       bc=0.
```

It is the smallest model of gluing a new-sink block and a new-source block at
their new vertex while killing mixed paths.  Let

```text
L_old       = (0,1,0,0,0),
L_boundary  = (0,1,1,0,0),
R_boundary  = (0,0,1,1,0),
R_old       = (0,0,0,1,0).
```

Each two-object block is presilting.  Across the gluing, however, the only
positive derived Hom in the four-object collection is

```text
Hom(L_old,R_old[2]) = GF(2),
```

and there are nonzero degree-zero maps

```text
R_old -> R_boundary -> L_boundary -> L_old.
```

For shifted objects `X_i[s_i]`, presilting requires

```text
s_j-s_i >= max{d : Hom(X_i,X_j[d]) != 0}.
```

Summing these inequalities around the displayed cycle would give `0>=2`.
Thus no uniform or individual shifts make this glued collection presilting.
This is a diagnostic for the natural Chang--Tang defect-amplifier proposal,
not a theorem excluding every possible gluing.  A successful variant must
remove the mixed-path `Ext^2` without introducing a shorter positive cycle.

## Reproduction manifest

Run from the repository root:

```text
uv run python \
  experiments/boundedness-counterexample/verify_source_sink_gluing_cycle.py \
  --output data/boundedness-counterexample/source-sink-gluing-cycle.json
```

The closed calculation uses the `qpa` Python binding version `0.1.0`,
`GF(2)`, right modules, and left-to-right path products.  All four modules
have projective dimension at most two, so degrees through two are the entire
positive range.  The local output is
`data/boundedness-counterexample/source-sink-gluing-cycle.json`.
