# Core reduction theorem: finite model checks, core size <= 3

Per-(b-combo, q-pattern, occupancy) deletable counts agree
between each core model and its reverse; Lemma A validated on
real n=7/8 structures (model-table prediction vs ladder oracle).

- core 1 chains=[] cycles=[1]: verts 2, 1 b-combos, identity OK
- core 1 chains=[2] cycles=[]: verts 3, 1 b-combos, identity OK
- core 2 chains=[] cycles=[1, 1]: verts 5, 2 b-combos, identity OK
- core 2 chains=[] cycles=[2]: verts 5, 1 b-combos, identity OK
- core 2 chains=[2] cycles=[1]: verts 6, 2 b-combos, identity OK
- core 2 chains=[2, 2] cycles=[]: verts 7, 4 b-combos, identity OK
- core 2 chains=[3] cycles=[]: verts 6, 2 b-combos, identity OK
- core 3 chains=[] cycles=[1, 1, 1]: verts 10, 8 b-combos, identity OK, validation 0/10240 bad over 40 picks
- core 3 chains=[] cycles=[1, 2]: verts 10, 2 b-combos, identity OK, validation 0/10240 bad over 40 picks
- core 3 chains=[] cycles=[3]: verts 10, 2 b-combos, identity OK, validation 0/10240 bad over 40 picks
- core 3 chains=[2] cycles=[1, 1]: verts 11, 8 b-combos, identity OK, validation 0/10240 bad over 40 picks
- core 3 chains=[2] cycles=[2]: verts 11, 4 b-combos, identity OK, validation 0/10240 bad over 40 picks
- core 3 chains=[2, 2] cycles=[1]: verts 12, 16 b-combos, identity OK, validation 0/10240 bad over 40 picks
- core 3 chains=[3] cycles=[1]: verts 11, 4 b-combos, identity OK, validation 0/10240 bad over 40 picks
- core 3 chains=[2, 2, 2] cycles=[]: verts 13, 64 b-combos, identity OK, validation 0/23040 bad over 65 picks
- core 3 chains=[2, 3] cycles=[]: verts 12, 16 b-combos, identity OK, validation 0/10240 bad over 40 picks
- core 3 chains=[4] cycles=[]: verts 11, 4 b-combos, identity OK, validation 0/10240 bad over 40 picks

Verdict: CORE<=3 THEOREM CHECKED
