Date: 2026-07-15T10:46:17+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Related strands: active-defect-exchange, cumulative-marked-activity, terminal-wall-charge

# Structural wave three: tool-bearing reformulations reach sharp boundaries

## Outcome

This wave implements the owner's clarification that an OP-equivalent
reformulation remains live when it exposes new context or tools.  It does not
prove graded OP or weak OP, but each of the three active reformulations now has
a substantially sharper theorem/obstruction boundary.

1. Equal-hull approximation fibers are boundary-rigid and may be contracted
   without orienting their plateau moves.  The exact lollipop proves that
   strict pivots are not representative-independent: a hull class must act as
   a relay between different entry and exit representatives.
2. Schmidmeier's full hammock defect has a canonical kernel class in module
   `K_0`.  The natural unweighted and additive-dimension lifts to ambient
   directed AR currents both fail on hereditary `A4`, while Characteristic
   Hall itself survives.
3. A source-projective toggle proves scalar reversal at `q=-1` throughout the
   finite acyclic exact nonempty-mesh tier.  In the cyclic tier even positive
   additivity and full coverage do not force same-shore cancellation; a
   self-opposite four-vertex exact presentation has wall charge `2`.  The live
   cyclic target is therefore reversal transport of a nonzero residue using
   actual-AR constraints.

These conclusions are independently audited below and are synchronized as one
coherent checkpoint.

## 1. Boundary-rigid hull contraction and the relay obstruction

At fixed coordinate rank, if `H(R)=H(R')` and `R` is a Q boundary, then

```text
I_R' subset Fac(I_R')=I_R.
```

Equal basic-summand counts force `I_R'=I_R` and hence `R'=R`.  The dual
argument with `P_R` and injectivity of `tau^-` handles an S boundary.  Thus
every fixed-rank full hull fiber meeting either boundary is singleton.

Consequently all genuine equal-hull pivots may be weakly contracted, even if
their directed graph cycles or lacks a secondary potential.  Boundary states,
sources, sinks, and componentwise multiplicities survive, while every retained
strict edge raises the hull pair and the quotient is acyclic.  The length rule
remains useful only for an actual oriented state-level rewrite.

The exact full-hull quotient calculation gives:

```text
Nakayama: 11 states / 11 classes;
diamond:  70 / 70;
lollipop: 16 / 14, with classes {49,97}, {51,99}.
```

All three quotients are boundary-aligned, forward/reverse complete on relevant
components, and locally confluent/co-confluent.  But the lollipop paths are

```text
112 -> 97 --plateau--> 49 -> 81,
114 -> 99 --plateau--> 51 -> 83.
```

No representative of either nontrivial class supplies both its strict entry
and exit.  Representative independence is therefore refuted in an exact
realizable control.  The next O8 target is a hull-relay theorem: genuine
plateau connectivity must transport entry representatives to exit
representatives before existential class-level completeness and confluence
can be used.

## 2. Kernel charge versus ambient characteristic flow

For a right-exact presentation `X -u-> Y -> Z -> 0`, Schmidmeier's formula
gives

```text
q_C=Delta_C e/d_C
   =mult_C(X)-mult_C(Y)+mult_C(Z).
```

Hence the full defect is the split Euler chain
`[X]_split-[Y]_split+[Z]_split`, and its image in ordinary module `K_0` is
`[ker u]`.  Every additive dimension function satisfies

```text
sum_C lambda(C) q_C=lambda(ker u).                         (2.1)
```

This is a genuine categorical conservation law, but it lives in the
split-to-exact Grothendieck-group complex, not automatically in the incidence
image of the ambient AR graph.

The mandatory equioriented `A3` full plus/minus defects agree.  The exact
hereditary-`A4` cross pair instead has

```text
q+-q-=e2-e3+e5-e6-e7-e8+e9,
```

with AR-basis augmentation `-1`, although both shore chains have zero module-
`K_0` class.  Thus the natural `d_C`-normalized full defect is not even a
signed ambient edge boundary.  Total-dimension weighting restores augmentation
zero, but the successor-closed cut `{4,5}` has boundary sum `+2`; no
nonnegative directed current exists.  Weighting only the old tangent leakage
still has nonzero augmentation.

Characteristic Hall and cross-rank purity remain open and pass their prior
exact scopes.  Any revised current must now supply an actual map from kernel
or higher-presentation relations to cut-compatible unit AR currents; simple
full-defect or additive-dimension lifts are closed.

## 3. Acyclic scalar minus-one theorem and the cyclic obstruction

In a finite acyclic exact translation quiver with nonempty incoming middle at
every tau-defined vertex, choose a graph source `p`.  It is projective, and
exact incidence forces every arrow from `p` to land at a projective.  Toggling
`p` preserves every terminal packet's full zone, wall contact, induced sinks,
and dead set, while reversing its sign.  The canonical death-set proof
projects the positive-part ladder away from the `p` coordinate; this repairs
an insufficient incoming-summand sentence in the first proof note.

Every wall-fiber polynomial therefore has a factor `1+z`, every `kappa`
coefficient vanishes, and projective-stage matching is perfect in every
projective order.  Exact incidence transports nonempty meshes to the reversed
quiver.  Combining the two zero wall charges with the established wall-free
termwise reversal and common kept/deleted factor `(-1)^n` proves

```text
LP_Gamma(-1)=LP_(Gamma^op)(-1)                             (3.1)
```

for every finite acyclic exact nonempty-mesh translation quiver.  Forward full
coverage or a strictly positive additive function separately implies the
hypothesis.  This is scalar OP at `q=-1` for the whole acyclic tier, not weak
or graded OP.

Cycles have an exact different boundary.  A source SCC always meets the
projective wall under nonempty meshes: otherwise exact incidence makes `tau`
a permutation of it and then forbids both incoming and outgoing arrows,
contradicting connectedness and the nonempty wall.  But wall contact supplies
no free coordinate.  The four-vertex presentation

```text
0<->1, 0<->2, 1<->2, 1<->3, 0->3->2,
tau(0)=3, tau(1)=1, tau(3)=2, P={2}
```

has positive additive vector `(1,2,1,2)`, forward and reverse full coverage,
terminating factor ladders, and exactly two displayed wall packets, masks
`13,14`, each of charge `+1`.  Its wall charge is `2`, both `kappa` fibers are
nonzero, and the legal characteristic toggle graph is empty.  The presentation
is self-opposite and the reverse charge is also `2`, with common profile
`[1,1,2,1,1]`; it is not an OP counterexample.  It fails the current
transitive-triangle and permitted-two-cycle realizability filters, so no AR
realization is claimed.

This refutes source-SCC/coverage/positive-additivity same-shore vanishing at
abstract cyclic exact-TQ scope.  O10 must compare a possibly nonzero cyclic
residue under reversal or use the extra actual-AR constraints excluded by the
witness.

## Independent verification

The coordinator checked all formal proofs above and independently ran

```bash
uv run python experiments/op-invariance/long_approximation_pivot_audit.py
uv run python experiments/op-invariance/long_pivot_plateau_fiber_audit.py
uv run python experiments/op-invariance/long_pivot_full_hull_quotient_audit.py
uv run python experiments/op-invariance/characteristic_tangent_null_homology_probe.py
uv run python experiments/op-invariance/characteristic_full_defect_correction_probe.py
uv run python experiments/op-invariance/terminal_source_projective_toggle.py
uv run python experiments/op-invariance/terminal_cyclic_source_scc_obstruction.py
```

All permanent assertions reproduced.  The source-projective verifier gave
`33838` nonempty-mesh presentations, `183` with wall terms, and zero failures
through the stated `n<=6` regression sector.  Those counts are evidence only;
the acyclic theorem is structural.  Independent audits are recorded in

```text
2026-07-15-101900-codex-characteristic-tangent-null-homology-independent-audit.md
2026-07-15-101955-codex-boundary-rigid-hull-contraction-independent-audit.md
2026-07-15-104426-codex-full-hull-relay-independent-audit.md
2026-07-15-104448-codex-cyclic-source-scc-obstruction-independent-audit.md
2026-07-15-104512-codex-kernel-charge-and-weighted-flow-independent-audit.md.
```

## Proposed ledger changes

- Synchronize row 32/O8 with boundary-rigid contraction, the exact lollipop
  relay obstruction, and the hull-relay target.
- Synchronize row 69/O9 with the exact graph-current criteria, hereditary-`A4`
  null-homology refutation, kernel-charge theorem, and natural weighted-current
  no-go; preserve Characteristic Hall.
- Synchronize row 70/O10 with the source-projective theorem, scalar acyclic
  `q=-1` reversal theorem, source-SCC wall contact, and cyclic positive-additive
  same-shore obstruction.
- Keep graded OP, weak OP, Characteristic Hall, universal hull relay, and
  actual-AR cyclic residue reversal open.
