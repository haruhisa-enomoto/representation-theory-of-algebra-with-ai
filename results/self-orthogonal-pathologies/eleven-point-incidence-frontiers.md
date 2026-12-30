# Certificates for eleven-point orders and forty intervals

Date: 2026-12-05T06:29:53+09:00
Agent: Codex
Status: verified-computationally for the orders and reductions specified here

The [eleven-point theorem](../../threads/self-orthogonal-pathologies/notes/2026-12-05-062953-twelve-points-for-infinite-incidence-families-and-41-intervals-for-oversized-ones.md) proves that an inherited corner test or an embedding into one of two bounding categories excludes an infinite self-orthogonal family. The stream used genposetg from nauty 2.9.3. It contains 46,749,427 unlabelled Hasse diagrams on eleven points. Its independent ten-point check counted 2,567,284 orders and returned just the bounded standard example. The [C++ sieve](../../experiments/self-orthogonal-pathologies/small_incidence_frontiers.cpp) takes strict transitive closure first. Counts of the successive, mutually exclusive eleven-point tests follow. A deletion test presupposes that the deleted order is a corner; the separate standard-example check supplies the other case.

| Test | Count |
|---|---:|
| bounded subspace | 762 |
| chordal intervals | 13,496,533 |
| degree | 30,500,253 |
| disconnected | 24 |
| dynkin after two layers | 3,414 |
| euclidean cycle middle | 20 |
| finite subspace after two layers | 24,366 |
| four coatoms | 2 |
| projective reinsertion | 2,247,453 |
| twins | 473,970 |
| two by three by five | 590 |
| two linear orders | 352 |
| unclassified | 1,688 |
| total | 46,749,427 |

The [certificate program](../../experiments/self-orthogonal-pathologies/incidence_grid_certificates.py) verifies every comparison and incomparability for 1,686 embeddings in the 2×2×4×4 grid. Its two further eleven-point residual orders have the displayed standard-example shape or its opposite. Separately, all 192 choices for adjoining one point to a labelled ten-point standard example are certified. Four orders at 40 intervals have separating-filter certificates. The self-contained JSON gives all the embedding coordinates and four filter sets.

For twelve and thirteen points at 40 intervals the marked-crown generator returns only connected-component, projective-reinsertion, and twin-reinsertion reductions. Numbers of marked orders tested for cycle lengths 4,6,8 are respectively **38,216,923, 3,180, 0** at twelve points and **3,602,335, 15, 0** at thirteen. Each marked order can occur more than once. See the [previous result](small-incidence-frontiers.md) for the generation rules.

From the repository root, with nauty 2.9.3's `genposetg` on the executable path, reproduce the main record with

```sh
g++ -std=c++20 -O3 experiments/self-orthogonal-pathologies/small_incidence_frontiers.cpp -o /tmp/small-incidence
genposetg 11 o q | /tmp/small-incidence --scan /tmp/eleven-residual.d6
uv run python experiments/self-orthogonal-pathologies/incidence_grid_certificates.py /tmp/eleven-residual.d6 data/self-orthogonal-pathologies/eleven-point-incidence-frontiers.json
```

For the marked counts use `/tmp/small-incidence n 40 s` for n=12,13 and s=2,3,4. SHA-256 of the eleven-point residual stream is 2858cf75d276201a368bade18a99d55d82cc8005f7489ddbbd91ff45f5008351. SHA-256 of the JSON is 8b5afe06d07520243fb21ca77d1a3a0975652afe5b6ea857b350b449e98f13ca. [Nauty and Traces distribution](https://pallini.di.uniroma1.it/) · [Brinkmann–McKay poset generator source](https://sources.debian.org/src/nauty/2.8.6%2Bds-2/genposetg.c)
