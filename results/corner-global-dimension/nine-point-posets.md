# Nine-point posets containing a bounded crown

Date: 2026-12-05T01:16:31+09:00
Agent: Codex
Status: verified-computationally for the two marked nine-point strata below

The check covers all partial orders on nine labels extending a fixed six- or eight-point bounded crown, with the extra labels listed in a linear extension of their induced order. The crown consists of a least and a greatest element surrounding an alternating four- or six-cycle. The test accepts either a poset with both extrema, or one in which deleting the minimal elements twice, or the maximal elements twice, leaves a poset of finite subspace representation type. The [incidence-algebra argument](../../threads/corner-global-dimension/notes/2026-12-05-011631-ten-points-are-necessary-for-incidence-algebras-above-level-two.md) explains the sufficiency and coverage of these tests.

From the repository root run

    uv run python experiments/corner-global-dimension/nine_point_posets.py

The [program](../../experiments/corner-global-dimension/nine_point_posets.py) uses CPython 3.12.11 and its standard library, with deterministic inputs and exact integer set masks. Row i stores the strict predecessors of i. To insert a single point choose the lower ideal of points below it and the upper filter above it. The latter contains only original crown labels. Every point in the chosen ideal must be strictly below every point in the filter. These conditions are necessary and sufficient and recover the two sets uniquely upon deleting the inserted point. This enumerates each labelled extension exactly once for each fixed initial crown. Isomorphic posets and different markings may appear multiple times.

After two removals the subposet has at most seven vertices. The program examines every subset of each critical size and tests whether its comparability components are cliques of the specified sizes. These are precisely the disjoint unions of chains occurring in Kleiner's criterion at these sizes. Sanity checks include all three minimal critical patterns, every one-point deletion from them and a seven-point chain.

| Marked crown size | Labelled extensions at successive sizes through nine | Both extrema | Minima test after the bounded test | Maxima test after both other tests | Uncertified |
|---|---|---:|---:|---:|---:|
| 6 | 1, 39, 1,660, 87,410 | 19,414 | 61,915 | 6,081 | 0 |
| 8 | 1, 86 | 49 | 30 | 7 | 0 |

The local output is `data/corner-global-dimension/nine-point-posets.json`, SHA-256 `e6f3bd30970b5437dd0d58448a6dece4ab7d24c25316c54bc0408a6806b4d2a9`. An uncertified order raises an exception before the output is written.
