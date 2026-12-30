# E-orthogonality battery on serial (Nakayama) algebras

- Script: `experiments/op-invariance/eorth_serial_battery.py`
- Commands:
  - `uv run python experiments/op-invariance/eorth_serial_battery.py`
    (standard zoo; data `data/op-invariance/eorth_serial_battery.json`)
  - `uv run python experiments/op-invariance/eorth_serial_battery.py --big
    --only 'SI(4,4)' --out data/op-invariance/eorth_serial_battery_si44.json`
- Date: 2026-07-16
- Conventions: right modules; quotient side; `H[X][Y] = dim Hom(X,Y)`;
  gates per claim 92: G0 `|det H_EE| = 1`, G1 `u(W) = H_EE^{-1} h_{E,W} >= 0`,
  G2 Schur `H_FF - H_FE H_EE^{-1} H_EF >= 0`.  Quotient-closure ground truth:
  no `W` outside `E` with `t_E(W) = W` (sums-inclusive trace criterion).
  Exact arithmetic: integer Bareiss / `Fraction`; Hom spaces over `GF(32003)`
  (0/1 structure matrices; scope is this prime — conjecture scope is an
  algebraically closed field).
- Scope: 29 connected Nakayama algebras — self-injective `SI(l,n)` for
  `(l,n)` in {(2,2),(2,3),(3,2),(2,4),(3,3),(4,2),(2,5),(5,2),(2,6),(3,4),
  (4,3),(6,2)}; non-self-injective cyclic Kupisch series (2,3),(3,4),(4,5),
  (2,2,3),(2,3,3),(3,3,4),(3,4,4),(2,2,2,3),(2,2,3,3),(2,3,2,3),(2,3,3,3),
  (3,3,3,4); linear (3,2,1),(4,3,2,1),(2,2,1),(3,2,2,1),(2,3,2,1); plus
  `SI(4,4)` (N=16, 65,535 subsets) in the separate `--big --only` run.
  All subsets `E` fully enumerated in every case.

## Results

1. **Criterion exactness (claim 93 converse test).**  On every algebra and
   every nonempty proper subset: full gates (G0+G1+G2) hold **iff** `E` is
   quotient-closed.  Zero mismatches in either direction (the closed count
   exceeds the gate count by exactly one per algebra: the full set, which
   has no outside part to gate).  This extends the claim-93 exactness
   evidence to 30 algebras not previously tested, including all
   non-self-injective cyclic Nakayama shapes above.

2. **E-orthogonality (kernels invisible to E).**  Over the entire G0+G1
   population — 33,691 pairs `(E, W)` in the standard zoo plus 13,688 in
   `SI(4,4)` — the kernel of the minimal right `add E`-approximation of
   every outside `W` satisfies `Hom(add E, K_W) = 0`, with **zero
   exceptions**, including the 16,000+ instances where the Schur gate G2
   fails.  Engine self-checks (cover exactness `[X',K] = [X',T_0] - [X',W]`
   on `E`, functor-level dimension consistency, trace identification on
   closed sets) all passed.

3. **Kernel structure at minimal missing quotients.**  In all 2,566
   standard-zoo instances (G0+G1-passing non-closed `E`, `Q` a
   minimal-dimension missing quotient, `K = ker(T_0 -> Q)`): `K` is
   **indecomposable**, a **brick** (`[K,K] = 1`), and **rigid**
   (`Ext^1(K,K) = 0`, computed honestly via an explicit projective
   presentation, not AR duality).  Hence `[K,K] - Ext^1(K,K) = 1` exactly.
   The `SI(4,4)` run adds 852 instances with the same `KK - Ext1` value 1.
   (Indecomposability is serial-specific; see the QPA kernel battery for
   the general semibrick pattern.)
