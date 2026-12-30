Date: 2026-07-15T10:44:48+09:00
Agent: codex
Type: counterexample
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: signed-morse-matching, translation-quiver-realizability

# Independent audit: cyclic source-SCC wall contact and charge obstruction

## Verdict

Both the source-SCC wall-contact theorem and the fixed cyclic obstruction in
`2026-07-15-103555-codex-cyclic-source-scc-positive-additive-terminal-obstruction.md`
pass independent audit.

For the theorem, if a source SCC `S` avoided the projective wall, nonempty
meshes and exact incidence force `tau(S) subset S`.  Finite injectivity makes
`tau|S` a permutation.  Writing every `z in S` as `tau(x)`, exact incidence
turns an arrow `z->w` into `w->x`; the source property then forces `w in S`.
Thus no arrow enters or leaves `S`, contradicting weak connectedness and a
nonempty wall outside `S`.  Forward full coverage or a positive additive
function supplies the required nonempty meshes exactly as stated.

For the four-vertex witness, direct row checks give exact incidence for

```text
tau(0)=3, tau(1)=1, tau(3)=2, P={2},
```

and the positive vector `(1,2,1,2)` satisfies all three mesh equations.  The
full ladders from `0,1` hit `2` immediately; the ladder from `3` hits it at the
next positive-part step.  The two displayed packets have full zones, one
induced sink SCC, dead set `{3}`, `mu=-1`, and odd size, hence charge `+1`
each.  They are the only wall terms, lie in distinct singleton wall fibers,
and differ in two coordinates; the full legal terminal-toggle graph is empty.
So the same-shore wall charge is genuinely `2`.

The permutation swapping `0` and `2` identifies the presentation with its
reversal.  The reverse charge is also `2` and both kept profiles are
`[1,1,2,1,1]`.  Hence this is a cyclic same-shore-cancellation obstruction,
not a reversal or OP counterexample.  Its transitive triangles and forbidden
two-cycle correctly keep it outside the current A0--A4 realizability screen;
no AR realization follows.

## Independent regeneration

I reran

```bash
uv run python experiments/op-invariance/terminal_cyclic_source_scc_obstruction.py
```

and independently checked the incidence rows, additive equations, terminal
packet ladders, charge signs, and reversal isomorphism.  The paired JSON/result
reproduces Q masks `13,14`, reverse masks `11,13`, charges `2/2`, empty legal
toggle sets, full coverage on both shores, and the equal profile.

## Proposed ledger changes

- Admit source-SCC wall contact at `proved/agent`, independently reproved by
  codex on 2026-07-15.
- Mark cyclic source-SCC/coverage/positive-additivity same-shore `kappa`
  vanishing and perfect characteristic matching as `refuted` at abstract exact
  translation-quiver scope.
- Keep actual-AR cyclic reversal transport open and use the transitive-triangle
  and permitted-two-cycle constraints as the first missing inputs.
