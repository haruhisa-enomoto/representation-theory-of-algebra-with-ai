Date: 2026-07-12 19:48 JST
Agent: codex
Type: proof

# Repair of the packet flux argument: runs are components of decorated visits, not of bare positions

This immediately follows `2026-07-12-1944-codex-packet-grid-and-fold-audit.md`.
That note identified repeated/folded chain strands as a counterexample to the
literal one-run assertion in `2026-07-12-2040-claude-flux-argument.md` and
`2026-07-12-2055-claude-flux-proof-master.md`.  The flux mechanism itself
survives after the following precise repair.

## 1. Decorated visit graph

Let `O` be a chain sigma-orbit with occurrence sequence

```text
beta_e=(y_{e+1}->y_e),   e=0,...,L-1,
tau(y_e)=y_{e+2}.
```

The vertices `y_e` are OCCURRENCES: equality `y_e=y_f` is allowed.  Fix any
sigma-orbit `O'` of arrows and define its decorated head-visits to `O` by

```text
V(O',O) = {(alpha,e) : alpha in O', head(alpha)=y_e}.
```

Define a partial map

```text
F(alpha,e)=(sigma^2(alpha),e+2)
```

when `sigma^2(alpha)` is defined and `e+2<=L`.

**Lemma DR (decorated-run lemma).**  `F` is a partial bijection on
`V(O',O)`.  Every connected component of its directed graph is a finite
step-two run

```text
(alpha_0,e_0) -> (alpha_1,e_0+2) -> ... -> (alpha_r,e_1).
```

At its lower end either `sigma^{-2}(alpha_0)` is undefined (the foreign
orbit starts at its injective wall) or the next position would be below
zero (the run exits through the lower end of `O`).  At its upper end either
`sigma^2(alpha_r)` is undefined (the foreign orbit ends at its projective
wall) or the next position would exceed `L` (exit through the upper end of
`O`).

Proof.  If `alpha=(v->y_e)`, two mesh rotations give

```text
sigma(alpha)=(y_{e+2}->v),
sigma^2(alpha)=(tau v->y_{e+2}).
```

Thus `F` lands in `V(O',O)`.  The inverse, whenever defined, is
`(alpha,e) |-> (sigma^{-2}alpha,e-2)`, so `F` is a partial bijection.
Along every directed edge the integer occurrence index increases by two;
hence there are no directed cycles and every component is a finite path.
The endpoint alternatives are exactly the failures of the two independent
conditions defining `F` and its inverse. ∎

## 2. Why this repairs the fold

The false strengthening was: "a foreign sigma-orbit has at most one run of
bare visit positions."  A folded strand can identify several occurrences
with one AR vertex, so one foreign arrow can register at several positions
and one foreign orbit can have several runs.

For example, on the lollipop strand

```text
[4,2,6,4,5,6,1,5]
```

a foreign orbit has bare positions `[4,6,7]`.  The decorated visits split
as one run at `[4,6]` and another run at `[7]`.  Similarly the
`loop_two_exits` pattern `[0,2,4,5]` splits into `[0,2,4]` and `[5]`.
Thus repeated vertices cause multiplicity of runs, not a new kind of run.

## 3. Consequence for the flux proof

All quantities in the `(FLX)` reduction of `2026-07-12-2040-...` count
decorated arrow incidences (with multiplicity), so they are additive over
the components of Lemma DR.  The proposed run-boundary case table can
therefore be performed component by component with NO vertex-simplicity
assumption and NO separate folded-strand classification.  In particular:

- a projective `p_e` event is precisely an upper endpoint whose foreign
  sigma-orbit terminates;
- an injective `i_e` event is precisely a lower endpoint whose foreign
  sigma-orbit starts;
- the two `m`-boundary terms count components crossing the upper/lower
  window cut;
- repeated occurrences simply contribute separate decorated visits, as
  required by the original satellite sums.

The remaining burden is now genuinely finite bookkeeping: prove equality
of the two boundary indicators for each decorated run, including the
overlap corrections for tau-fixed satellites and `L=3,4`.  The logical gap
in the master note is narrowed to that table; ascent/folded strands no
longer require an unproved global classification.

## Proposed ledger changes

None without owner instruction.  In any final corank-4 proof, replace the
unqualified "one run per foreign orbit" statement by Lemma DR.  The weaker
statement is both sufficient and valid on folded strands.
