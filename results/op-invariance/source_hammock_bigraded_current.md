# Source-hammock bigraded packet current

Script: `experiments/op-invariance/source_hammock_bigraded_current.py`

Command: `uv run python experiments/op-invariance/source_hammock_bigraded_current.py`

Conventions: `x` counts selected old indecomposables and `z` counts selected indecomposables in the deleted simple-composition hammock. Closure is checked by the exact Hom--Schur criterion over the rationals.

## inward_A3_source_deletion

- old/hammock indices: `[1, 2, 4]` / `[0, 3, 5]`
- full Q/S counts: `24` / `24`; old Q/S counts: `6` / `6`
- `F_Q-F_S = -z*(x + 1)*(x - z)*(x*z + x + 1)`
- nonnegative current `C=(F_Q-F_S)/(z-x) = z*(x + 1)*(x*z + x + 1)`
- current terms/minimum coefficient: `5` / `1`
- tail-dominance range: `0..2`
- freely toggleable Q/S coordinates: `[1]` / `[0, 2]`
- diagonal OP polynomial: `(x + 1)**2*(x**2 + 1)*(x**2 + x + 1)`

The exact K-side unit-row recurrence was also telescoped in old/hammock colors:

- hammock-priority sink sequence: `[0, 2, 5, 3, 4, 1]`
- all stage diagonals equal / all local anomalies divisible by `z-x`: `True` / `True`
- steps with a signed (not nonnegative) local current: `[1]`
- characteristic-wave currents:

  - steps `[0, 2]`, vertices `[0, 2, 5]`: minimum coefficient `1`, negative terms `[]`

The same telescope was recomputed by peeling each full unit-row layer at once. This is order-free and retains the Boolean family indexed by the omitted subset of the layer:

- canonical simultaneous layers: `[[0, 2], [5], [3, 4], [1]]`
- all paired-layer anomalies divisible by `z-x`: `True`
- canonical paired-layer currents:

  - layers `[0, 1]`, vertices `[0, 2, 5]`: current `z*(x + 1)*(x*z + x + 1)`, minimum coefficient `1`, negative terms `[]`
  - layers `[2, 3]`, vertices `[3, 4, 1]`: current `0`, minimum coefficient `0`, negative terms `[]`

## inward_D4_source_deletion

- old/hammock indices: `[2, 3, 4, 6, 7, 9]` / `[0, 1, 5, 8, 10, 11]`
- full Q/S counts: `192` / `192`; old Q/S counts: `24` / `24`
- `F_Q-F_S = -z*(x + 1)*(x - z)*(x**4*z**4 + 2*x**4*z**3 + x**4*z**2 + x**4*z + x**4 + x**3*z**4 + 3*x**3*z**3 + 5*x**3*z**2 + 5*x**3*z + 2*x**3 + x**2*z**3 + 3*x**2*z**2 + 5*x**2*z + 3*x**2 + 2*x*z + 3*x + 1)`
- nonnegative current `C=(F_Q-F_S)/(z-x) = z*(x + 1)*(x**4*z**4 + 2*x**4*z**3 + x**4*z**2 + x**4*z + x**4 + x**3*z**4 + 3*x**3*z**3 + 5*x**3*z**2 + 5*x**3*z + 2*x**3 + x**2*z**3 + 3*x**2*z**2 + 5*x**2*z + 3*x**2 + 2*x*z + 3*x + 1)`
- current terms/minimum coefficient: `22` / `1`
- tail-dominance range: `0..10`
- freely toggleable Q/S coordinates: `[4]` / `[1, 2, 3]`
- diagonal OP polynomial: `(x + 1)**4*(x**2 + 1)**2*(x**2 - x + 1)*(x**2 + x + 1)`

The literal state graph joining identical states or states obtained by replacing one old coordinate by one hammock coordinate does not realize the current:

- vertices/edges: `192+192` / `193`
- isolated Q/S vertices: `98` / `110`
- maximum matching: `66` (perfect: `False`)

The exact K-side unit-row recurrence was also telescoped in old/hammock colors:

- hammock-priority sink sequence: `[1, 2, 3, 0, 10, 11, 9, 8, 5, 6, 7, 4]`
- all stage diagonals equal / all local anomalies divisible by `z-x`: `True` / `True`
- steps with a signed (not nonnegative) local current: `[1, 2, 6]`
- characteristic-wave currents:

  - steps `[0, 3]`, vertices `[1, 2, 3, 0]`: minimum coefficient `-1`, negative terms `[{'old_degree': 5, 'hammock_degree': 5, 'coefficient': -1}, {'old_degree': 5, 'hammock_degree': 4, 'coefficient': -1}, {'old_degree': 4, 'hammock_degree': 5, 'coefficient': -1}, {'old_degree': 4, 'hammock_degree': 4, 'coefficient': -1}]`
  - steps `[4, 7]`, vertices `[10, 11, 9, 8]`: minimum coefficient `1`, negative terms `[]`
  - steps `[8, 11]`, vertices `[5, 6, 7, 4]`: minimum coefficient `0`, negative terms `[]`

The second characteristic wave absorbs the entire negative part of the first wave coefficientwise:

- first-wave debt: `x**4*z**4*(x + 1)*(z + 1)`
- second-wave positive credit: `x**3*z**3*(x + 1)*(z + 1)*(2*x*z + x + z + 2)`
- credit minus debt: `x**3*z**3*(x + 1)*(z + 1)*(x*z + x + z + 2)`

The same telescope was recomputed by peeling each full unit-row layer at once. This is order-free and retains the Boolean family indexed by the omitted subset of the layer:

- canonical simultaneous layers: `[[1, 2, 3], [0], [9, 10, 11], [8], [5, 6, 7], [4]]`
- all paired-layer anomalies divisible by `z-x`: `True`
- canonical paired-layer currents:

  - layers `[0, 1]`, vertices `[1, 2, 3, 0]`: current `-z*(x + 1)*(x**4*z**4 + x**4*z**3 - x**4*z - x**4 - 3*x**3*z**2 - 5*x**3*z - 2*x**3 - x**2*z**3 - 3*x**2*z**2 - 5*x**2*z - 3*x**2 - 2*x*z - 3*x - 1)`, minimum coefficient `-1`, negative terms `[{'old_degree': 5, 'hammock_degree': 5, 'coefficient': -1}, {'old_degree': 5, 'hammock_degree': 4, 'coefficient': -1}, {'old_degree': 4, 'hammock_degree': 5, 'coefficient': -1}, {'old_degree': 4, 'hammock_degree': 4, 'coefficient': -1}]`
  - layers `[2, 3]`, vertices `[9, 10, 11, 8]`: current `x**3*z**3*(x + 1)*(z + 1)*(2*x*z + x + z + 2)`, minimum coefficient `1`, negative terms `[]`
  - layers `[4, 5]`, vertices `[5, 6, 7, 4]`: current `0`, minimum coefficient `0`, negative terms `[]`

On D4 the canonical second wave contains two full copies of the first-wave debt:

- debt: `x**4*z**4*(x + 1)*(z + 1)`
- second-wave credit: `x**3*z**3*(x + 1)*(z + 1)*(2*x*z + x + z + 2)`
- credit minus twice the debt: `x**3*z**3*(x + 1)*(z + 1)*(x + z + 2)`
- the multiplicity two is realized below by the two tau-crossing wall channels at closure-state incidence level; a categorical functorial realization remains open.

Retaining the virtual closure-state masks resolves the first-wave debt under the swap of the two old end walls:

- the virtual family is arm-invariant: `True`
- negative tails `(bidegree: arm-fixed net / moving-orbit net -> debt action)`:

  - `[5, 5]: 1 / -2 -> sign`
  - `[5, 4]: -1 / 0 -> trivial`
  - `[4, 5]: -1 / 0 -> trivial`
  - `[4, 4]: -1 / 0 -> trivial`

The two reserved second-wave wall slots are an explicit mask-level Boolean square (both masks have virtual coefficient `+1`):

  - degree `[4, 4]`: masks `[3919, 3983]`
  - degree `[4, 5]`: masks `[3951, 4015]`
  - degree `[5, 4]`: masks `[3935, 3999]`
  - degree `[5, 5]`: masks `[3967, 4031]`

Resolving those masks through the wall layer gives the exact relative gate pattern:

- every target mask is Q-only, while its base after deleting wall layer `[9,10,11]` is both Q- and S-admissible;
- selecting arm `6` forces the opposite-wall `C1` failure at `11`, while selecting arm `7` forces the failure at `10`;
- omitting anchor `5` adds the common failure at `9`, and toggling `4` changes no `C1` gate;
- the two channel squares have `8` literal inclusion edges under toggles `4,5`.

## equioriented_A4_source_deletion

- old/hammock indices: `[4, 5, 6, 7, 8, 9]` / `[0, 1, 2, 3]`
- full Q/S counts: `120` / `120`; old Q/S counts: `24` / `24`
- `F_Q-F_S = -z*(x - z)*(3*x**5*z**2 + 5*x**5*z + 3*x**5 + 5*x**4*z**2 + 9*x**4*z + 6*x**4 + 6*x**3*z**2 + 10*x**3*z + 7*x**3 + 5*x**2*z**2 + 8*x**2*z + 6*x**2 + 3*x*z**2 + 4*x*z + 3*x + z**2 + z + 1)`
- nonnegative current `C=(F_Q-F_S)/(z-x) = z*(3*x**5*z**2 + 5*x**5*z + 3*x**5 + 5*x**4*z**2 + 9*x**4*z + 6*x**4 + 6*x**3*z**2 + 10*x**3*z + 7*x**3 + 5*x**2*z**2 + 8*x**2*z + 6*x**2 + 3*x*z**2 + 4*x*z + 3*x + z**2 + z + 1)`
- current terms/minimum coefficient: `18` / `1`
- tail-dominance range: `0..10`
- freely toggleable Q/S coordinates: `[9]` / `[0]`
- diagonal OP polynomial: `(x + 1)**2*(x**2 + 1)*(x**2 + x + 1)*(x**4 + x**3 + x**2 + x + 1)`

The exact K-side unit-row recurrence was also telescoped in old/hammock colors:

- hammock-priority sink sequence: `[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`
- all stage diagonals equal / all local anomalies divisible by `z-x`: `True` / `True`
- steps with a signed (not nonnegative) local current: `[]`
- characteristic-wave currents:

  - steps `[0, 3]`, vertices `[0, 1, 2, 3]`: minimum coefficient `1`, negative terms `[]`

The same telescope was recomputed by peeling each full unit-row layer at once. This is order-free and retains the Boolean family indexed by the omitted subset of the layer:

- canonical simultaneous layers: `[[0], [1], [2, 4], [3, 5], [6, 7], [8], [9]]`
- all paired-layer anomalies divisible by `z-x`: `True`
- canonical paired-layer currents:

  - layers `[0, 1]`, vertices `[0, 1]`: current `z*(z + 1)*(2*x**5*z + 3*x**5 + 3*x**4*z + 6*x**4 + 3*x**3*z + 7*x**3 + 2*x**2*z + 6*x**2 + x*z + 3*x + 1)`, minimum coefficient `1`, negative terms `[]`
  - layers `[2, 3]`, vertices `[2, 4, 3, 5]`: current `z**3*(x + 1)*(x**2 + 1)*(x**2 + x + 1)`, minimum coefficient `1`, negative terms `[]`
  - layers `[4, 5]`, vertices `[6, 7, 8]`: current `0`, minimum coefficient `0`, negative terms `[]`
  - layers `[6, 6]`, vertices `[9]`: current `0`, minimum coefficient `0`, negative terms `[]`

## Scope

This verifies a packet-current mechanism on two mandatory source-deletion controls and one equioriented A4 regression control. It is not a census and does not prove the universal current, stochastic dominance, or OP. The D4 matching failure rules out interpreting the positive quotient as a literal one-coordinate exchange of closure states. The colored peeling telescope further shows that its first endpoint wave is signed and becomes nonnegative only after the next characteristic wave, so even the first length-two row cannot be isolated from the complete packet totalization. The simultaneous-layer calculation removes the arbitrary internal sink order and exposes an order-free Boolean layer package. On D4 its reserved target channels now have an exact mask-incidence and C1-gate description; realizing the comparison functorially on arbitrary complete tau ladders remains open.
