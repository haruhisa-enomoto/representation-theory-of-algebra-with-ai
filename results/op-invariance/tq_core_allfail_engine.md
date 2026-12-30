# All-fail engine: door collapse, core-4 identity

Engine regression vs full-model tables (core <= 3): 709484 cells, 0 bad.

Core-4 per-(Q,s) identity over all b-combos:

- chains=[] cycles=[1, 1, 1, 1]: 64 b-combos, OK
- chains=[] cycles=[1, 1, 2]: 8 b-combos, OK
- chains=[] cycles=[1, 3]: 4 b-combos, OK
- chains=[] cycles=[2, 2]: 4 b-combos, OK
- chains=[] cycles=[4]: 2 b-combos, OK
- chains=[2] cycles=[1, 1, 1]: 64 b-combos, OK
- chains=[2] cycles=[1, 2]: 16 b-combos, OK
- chains=[2] cycles=[3]: 16 b-combos, OK
- chains=[2, 2] cycles=[1, 1]: 128 b-combos, OK
- chains=[2, 2] cycles=[2]: 64 b-combos, OK
- chains=[3] cycles=[1, 1]: 16 b-combos, OK
- chains=[3] cycles=[2]: 8 b-combos, OK
- chains=[2, 2, 2] cycles=[1]: 512 b-combos, OK
- chains=[2, 3] cycles=[1]: 64 b-combos, OK
- chains=[4] cycles=[1]: 8 b-combos, OK
- chains=[2, 2, 2, 2] cycles=[]: 4096 b-combos, OK
- chains=[2, 2, 3] cycles=[]: 512 b-combos, OK
- chains=[2, 4] cycles=[]: 64 b-combos, OK
- chains=[3, 3] cycles=[]: 64 b-combos, OK
- chains=[5] cycles=[]: 8 b-combos, OK

Real-quiver validation (padded core-4): 76800 checks, 0 bad.

Profile-multiset probe (minimal W-antichain multiset per size):

- core 1 chains=[] cycles=[1]: OK
- core 1 chains=[2] cycles=[]: OK
- core 2 chains=[] cycles=[1, 1]: OK
- core 2 chains=[] cycles=[2]: OK
- core 2 chains=[2] cycles=[1]: OK
- core 2 chains=[2, 2] cycles=[]: OK
- core 2 chains=[3] cycles=[]: OK
- core 3 chains=[] cycles=[1, 1, 1]: OK
- core 3 chains=[] cycles=[1, 2]: OK
- core 3 chains=[] cycles=[3]: OK
- core 3 chains=[2] cycles=[1, 1]: OK
- core 3 chains=[2] cycles=[2]: DIFFERS at [1, 2]
- core 3 chains=[2, 2] cycles=[1]: OK
- core 3 chains=[3] cycles=[1]: OK
- core 3 chains=[2, 2, 2] cycles=[]: OK
- core 3 chains=[2, 3] cycles=[]: DIFFERS at [1, 3, 5]
- core 3 chains=[4] cycles=[]: DIFFERS at [1, 3]
- core 4 chains=[] cycles=[1, 1, 1, 1]: OK
- core 4 chains=[] cycles=[1, 1, 2]: OK
- core 4 chains=[] cycles=[1, 3]: OK
- core 4 chains=[] cycles=[2, 2]: DIFFERS at [1, 2]
- core 4 chains=[] cycles=[4]: DIFFERS at [1]
- core 4 chains=[2] cycles=[1, 1, 1]: OK
- core 4 chains=[2] cycles=[1, 2]: DIFFERS at [2, 3, 4, 5]
- core 4 chains=[2] cycles=[3]: DIFFERS at [1, 2, 3, 4]
- core 4 chains=[2, 2] cycles=[1, 1]: OK
- core 4 chains=[2, 2] cycles=[2]: DIFFERS at [2, 3, 4, 5]
- core 4 chains=[3] cycles=[1, 1]: OK
- core 4 chains=[3] cycles=[2]: DIFFERS at [2, 3, 4, 5]
- core 4 chains=[2, 2, 2] cycles=[1]: OK
- core 4 chains=[2, 3] cycles=[1]: DIFFERS at [1, 3, 5, 7]
- core 4 chains=[4] cycles=[1]: DIFFERS at [1, 3, 4, 5]
- core 4 chains=[2, 2, 2, 2] cycles=[]: OK
- core 4 chains=[2, 2, 3] cycles=[]: DIFFERS at [2, 3, 6, 7]
- core 4 chains=[2, 4] cycles=[]: DIFFERS at [1, 2, 3, 5]
- core 4 chains=[3, 3] cycles=[]: DIFFERS at [2, 3, 6, 7]
- core 4 chains=[5] cycles=[]: DIFFERS at [1, 2, 3, 5]

Profile-multiset invariant everywhere: False

Verdict: CORE-4 IDENTITY HOLDS; ENGINE EXACT
