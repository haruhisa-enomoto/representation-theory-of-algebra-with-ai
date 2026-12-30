Date: 2026-07-13 03:10 JST
Agent: claude
Type: correction

# S2(i') refuted on the 'LL' far-source overlap; the exact generator-poset fiber model

Independent OP campaign (session `claude-op-independent-20260713`).
Context: the q=1 bilinear-identity program for two-walk uncrossed SB gluings
(`2026-07-11-1815-weakop-bilinear-structure.md`), whose far-source sector
was reduced by `2026-07-11-1900-toggle-invariance-proved.md` (toggle lemma,
which I verified and which stands) to the direct-side lemma S2(i'):

> f_dir(E) is constant on the three classes {far-free with S_e, far-free
> without, forced} with the midpoint property f(present) + f(absent) =
> 2·f(forced).

## 1. Refutation

S2(i') is FALSE for the far-source overlap 'LL' (e = 3, overlap line
`z1 <- z2 <- z3`, far edge `z3 -> z2`). For the one-step direct extension
(`y -> z1`), the 24 overlap states give fiber values

```text
forced states:  {4, 5, 6, 7, 9}     (six distinct value patterns)
present states: {3, 4, 5}
absent states:  {3, 4, 5}
```

— not constant on any class. The same failure persists for extension
lengths k = 2, 3 and every internal orientation of the extension. S2(i')
DOES hold, with the midpoint property, for the overlaps 'L' (e = 2) and
'RL' — exactly the two families on which note 1900 had machine-verified it
(my sweep reproduces its 4/6/5 'RL' table). The note's own plan ("next
probes: far-source overlaps of length 4 before the write-up") is thus
preempted: the failure already occurs at length 3.

Certificate: `data/op-invariance/s2iprime_fiber_sweep.json` (state-resolved
'LL' table); re-verification script
`experiments/op-invariance/s2iprime_fiber_sweep.py` (QPA/GF(2) enumeration
of `L_Q` of the full line, fibered over the overlap states; conventions:
right modules, trace-of-direct-sums closure).

## 2. What survives, verified

1. **The q=1 bilinear identity itself** (1815) remains TRUE on 'LL':
   `sum_E f_dir(E) f_inv(E) = N_dir N_inv / P` verified exactly for all
   four (k, m) <= (2, 2) pairings (600 = 120·120/24, 3600, 3600, 21600).
2. **Extension-sense independence** (1815's finding 4, re-verified): the
   fiber vector depends on the extension only through its length, for
   every overlap tested and both divergence senses.
3. **Toggle lemma** (1900): verified — and on 'LL' the DIRECT fibers are
   also toggle-invariant (f(E) = f(E ∪ {S_e}) for far-free E), a
   possibly-useful new symmetry that S2(i') did not predict.
4. **Inverse fibers are geometric:** on 'LL', `i_m(E) = a_m · b_m^{c(E)}`
   with `c(E) = #{intervals of E containing z_1}` (a_1 = 2, b_1 = 2;
   a_2 = 6, b_2 = 3). The inverse side sees only the divergence boundary.

## 3. The exact one-step direct model (verified 24/24)

For 'LL' with one-step direct extension, a fiber member over state `E` is
`E ∪ {S_y}-flag ∪ J`, `J` a set of crossing intervals `X_j = [y, z_j]`,
subject to (derived from the peak-stem calculus of row 17, and verified
state-by-state):

- (availability) `X_j` may appear only if every proper tail `[z_i, z_j]`
  (2 <= i <= j) lies in `E` — killing the sink `z_1`-part of `X_j`
  disconnects, and the tails are the surviving quotient summands;
- (junction forcing) if `[z_1, z_j] ∈ E` then any `X_{j'} ∈ J` with
  `j' < j` forces `X_j ∈ J` (the y-peak of `X_j` is covered by the
  crossing stem `X_{j'}`, its `z_j`-peak by the valley-exit stem
  `[z_1, z_j]`; `S_y` is NOT a valid stem — its exit at the divergence
  edge is a peak cut);
- `S_y` is forced by any nonempty `J` and is otherwise free.

Hence

```text
f_dir^(1)(E) = 2 + #{ nonempty forcing-closed subsets of A(E) },
A(E) = {j : all proper tails of X_j lie in E}.
```

This reproduces all 24 'LL' states exactly (model check in the script) and
degenerates to the three-class constancy precisely when the generator
poset is trivial — explaining why 'L' and 'RL' satisfied S2(i'): there the
availability set has at most 2 elements and at most one forcing pair, and
the count collapses to the far-class. S2(i')'s constancy was an artifact
of small overlaps.

## 4. Consequence for the far-source sector

The far-source sector of the bilinear identity is NOT one lemma from
closure. The correct remaining statement is the orthogonality of the
direct fiber (as computed by the generator-poset model) against the
geometric inverse fibers — a genuinely bilinear statement, structurally
similar to the already-open far-sink sector. The toggle lemma and the
model above are the standing tools; the three-class shortcut is dead.

## Adversarial checklist pass

Closure under direct sums ✓ (trace criterion in the engine and in
`subcat.qpa_closure`); hereditary A3 trap: the 'RL' 4/6/5 table reproduces
note 1900's machine numbers before the refuting case is trusted ✓; scope:
refutation is a finite certified computation; the surviving claims (2) are
labelled verified-computationally with exact scope (e <= 3, k <= 3) ✓.

## Proposed ledger changes

If the owner records this: annotate the bilinear-identity program rows
(1815/1900 arc) with: "S2(i') refuted at the 'LL' far-source overlap
(certificate + script); far-source sector reduces instead to the
generator-poset/geometric-fiber orthogonality; toggle lemma unaffected".
No change to row 24/25 statuses.
