# The Prepend Lemma: fiber bridges at every height for squarefree towers

Date: 2026-07-28T04:30:18+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-041532-obstruction-polarity-peeling-calculus.md`,
`notes/2026-07-28-040305-star-plateau-lemma-proved.md`.
Scratch: `probe_chain_oblig.py` (646 chain instances, obligations never
fail), `verify_prepend.py` (all six census graphs, every tower up to
height 4, every preimage chain: zero failures).

## 1. The chain shape closes unconditionally

The polarity note's Section 5 left the chain shape (path `a-b-c`,
crossing letter `a`, climb `b`, climb `c`, `b`-fiber jump, descend
`c, b`) conditional on value retention.  The condition is FORCED.
The missing channel is the two-way step lemma applied to the flat
strip's own existence datum:

```text
alpha_b in X2  <=>  tau_bc in X1  <=>  alpha_c in X ,
alpha_c in X1  <=>  tau_bc in X .
```

With `alpha_c in X` the stuck obligation resolves: `a orth c` gives
`alpha_c in P0`, then `tau_bc in P1`, and the peel kills `alpha_b`
(`b`-preimage), giving `alpha_c in P1`; likewise `tau_bc in P1` gives
`alpha_b in P2` directly.  The bridge (advance `b c b`, merge at
`Y3`, strip the excursion's own `Y4, Y5, Y6`, close with `a`-trades
at both ends) then closes exactly as for the star.  Census probe:
646 instances (paw 22, C4 128, bull 496), zero obligation failures,
retention always true — as predicted.

## 2. The Prepend Lemma

**Setting.**  Crossing letter `t`; climb chain `f_1, ..., f_m` with
values `gamma_0 = alpha_t`, `gamma_j = gamma_{j-1} + alpha_{f_j}` all
small and `<f_j, gamma_{j-1}> = -1`; `T = gamma_m` SQUAREFREE (all
coefficients 1 — equivalently: the `f_j` and `t` are distinct
letters, and `supp T` is then a tree, since `|T|^2 = 2` forces
`#edges = #vertices - 1`).  Each `f_j` has exactly one tree-neighbour
among the earlier letters (`<f_j, gamma_{j-1}> = -1`).  Let `u` be a
kind-(ii) flat of `T` (`<u, T> = 0`, `u in supp T`).

**Lemma.**  Let `X` be a state with `alpha_t in X` admitting the
strip chain `(f_1, ..., f_m, u)`.  Then EVERY chain `P_0 in
preim[t][X]`, `P_j in preim[f_j][P_{j-1}]` satisfies
`alpha_{f_{j+1}} in P_j` for all `j < m`, and (for `u != t`
unconditionally, for `u = t` barring the stall of Section 4)
`alpha_u in P_m`.  In particular `P_0` admits the same strip chain:
strip chains prepend the crossing letter.

**Proof.**

*Transport conventions.*  For states `z, z.f` and a small root
`beta != alpha_f`: `beta in z.f <=> f.beta in z`.  Memberships
transport DOWN a preimage chain (shallow true `=>` deep true) with
smallness automatic (states lie in `Sigma`); transporting UP
(deep to shallow) needs the shallow root small, which B1 (`-1`
up-steps stay small) and B3 (down-steps stay small) supply when every
step pairs `>= -1`.

*Kill chain.*  `gamma_i notin P_i` for all `i`: base
`alpha_t notin P_0` (`t`-preimage); step `gamma_{i-1} in P_{i-1} <=>
f_i.gamma_{i-1} = gamma_i in P_i` (valid: `gamma_{i-1} != alpha_{f_i}`
by the `t`-coefficient, all `gamma` small).

*Climb obligations.*  Fix `j`.  The excursion datum is
`alpha_{f_j} in X_{j-1}`.  Push it down the excursion's own chain:
with `sigma^{(i)} = (f_{i+1} ... f_{j-1}).alpha_{f_j}`
(`sigma^{(j-1)} = alpha_{f_j}`),

```text
sigma^{(i-1)} in X_{i-1}  <=>  sigma^{(i)} in X_i .
```

Exceptions are impossible: `sigma^{(i-1)} = alpha_{f_i}` would force
`sigma^{(i)} = f_i.alpha_{f_i} < 0`.  Smallness at each stage: the
support `A_i` of `sigma^{(i)}` is a connected subset of the later
letters not containing `f_i`, and a tree gives `f_i` AT MOST ONE
neighbour in `A_i` (a connected set avoiding `f_i` lies in one branch
of `f_i`), so every step pairs `0` or `-1` and B1 keeps the chain
small and squarefree.  Hence `delta_j := sigma^{(0)} in X`.

Now push `delta_j` into the bridge chain: `delta_j in X = P_0 . t`
gives `t.delta_j in P_0` (`delta_j != alpha_t`: its `t`-coefficient
is 0), and each further step `beta in P_{i-1} => f_i.beta in P_i` is
downward, so smallness is free.  The stage-`i` root is

```text
(f_i ... f_1) . t . (f_1 ... f_{j-1}) . alpha_{f_j}
    = r_{rho_i}(sigma^{(i)}),    rho_i = (f_i ... f_1).alpha_t .
```

The transported deleted letter is the VALUE: `rho_i = gamma_i`, by
induction `f_{i+1}.gamma_i = gamma_{i+1}` (climb pairings `-1`).
Exceptions `stage-root = alpha_{f_i}` cannot occur: if
`(gamma_{i-1}, sigma^{(i-1)}) != 0` the stage root has nonzero
`t`-coefficient; if `= 0` it equals `sigma^{(i-1)}`, whose
`f_j`-coefficient is 1 with `f_i != f_j`.  At stage `j-1`:

```text
r_{gamma_{j-1}}(alpha_{f_j})
    = alpha_{f_j} + gamma_{j-1} = gamma_j  in  P_{j-1}
```

(pairing `(gamma_{j-1}, alpha_{f_j}) = -1`).  **The transported climb
datum is the next value.**  Prime split `gamma_j = alpha_{f_j} +
gamma_{j-1}` in `N(P_{j-1})` with the kill `gamma_{j-1} notin
N(P_{j-1})` gives `alpha_{f_j} in N(P_{j-1})`, simple, hence
`alpha_{f_j} in P_{j-1}`.  QED (climbs).

*Flat obligation.*  Datum `alpha_u in X_m`; the same two chains with
`sigma_u^{(i)} = (f_{i+1} ... f_m).alpha_u` give `delta_u =
sigma_u^{(0)} in X` and then stage roots `r_{gamma_i}(sigma_u^{(i)})
in P_i`, ending at

```text
r_{gamma_m}(alpha_u) = r_T(alpha_u) = alpha_u   in  P_m
```

since `<T, alpha_u> = 0` (kind-(ii)).  Down-chain exceptions are
impossible as before (negative-root argument); smallness uses B1/B3
(the `u`-chain may take `+1` steps, e.g. `b.tau_bc = alpha_c` in the
chain shape).  Up-chain exceptions `stage-root = alpha_{f_i}` are
excluded for `u != t` by the `t`-coefficient of `sigma_u` being 0.
For `u = t` the single degenerate possibility is the STALL
`sigma_u^{(i-1)} = gamma_i` (Section 4).  QED.

Worked instances: the star (`t` center, `u = t`; the formalism yields
`T3 in P_0`, `tau_tv in P_1`, `alpha_t in P_2` — the committed star
proof's exact chain) and the chain (`u = b = f_1`; yields
`alpha_c in P_0`, `tau_bc in P_1`, `alpha_b in P_2`).

## 3. Corollary: the palindromic fiber bridge at every height

For the standard-sided fiber excursion (climbs `f_1 ... f_m` with
side `x>y`, kind-(ii) fiber jump at `u`, descends `f_m ... f_1` with
side `y>x`; mirrors by symmetry; descend orders differing by
orthogonal swaps handled by slide squares), the bridge is:

```text
(X, q) -t-> (P_0, Y_0) -f_1-> ... -f_m-> (P_m, Y_m) -u-> (P_u, Y_m.u)
       -u-> (P_m, Y'') -f_m-> ... -f_1-> (P_0, Y_end) -t-> (X, q')
```

Every `y`-side requirement is the excursion's own datum or choice
(shared-coordinate principle); every `x`-side strip-existence is the
Prepend Lemma; every `x`-side advance is a pop.  Both crossings share
their `x`-coordinate (the strip/advance letters cancel), and the two
end trades are the Lemma-5 swaps.  **Hence `D(c_0) = D(c_1)` for
every fiber-collision excursion over a squarefree tower, at every
height.**  The star and chain lemmas are the `H = 3` cases.

Machine check (`verify_prepend.py`): all climb towers with `m <= 3`
on all six census graphs (paw 8, C4 16, bull 32 towers — bull
includes every height-4 interval tower), all `(X, tower)` instances,
ALL preimage chains: zero obligation failures.

## 4. Residue

1. Non-squarefree towers (some coefficient `>= 2`; first possible at
   height 4 with a degree-3 branch point, e.g. `D_4`-type
   `a+b+c+2d`).  None occur on the census.  The tree/branch argument
   needs the multiplicity bookkeeping.
2. The `u = t` stall `sigma_u^{(i-1)} = gamma_i` (vacuous at
   `H = 3` and on all census towers; if it occurs, the up-chain
   still yields `alpha_{f_i} in P_{i-1}` — the climb obligation —
   but the `u`-datum must be rerouted).
3. Mixed-side excursions (obligation types flip per Section 2 of the
   polarity note; the census `x-only`/`y-only` buckets) — the L-side
   bookkeeping, plus NEITHER resolved by persistence.
4. Height-2 base assembly and the full measure induction (next note).
