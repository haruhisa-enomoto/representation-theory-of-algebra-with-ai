# Linear branching-boundary Morse discriminator

Date: 2026-07-15T13:39:30+09:00

Command: `uv run python experiments/op-invariance/terminal_branching_boundary_morse.py`

Scope: fixed exact QPA-derived reversed-lollipop two-exit boundary and loop_two_exits three-exit multiplicity stress; no census or universal cyclic-reversal claim

Conventions: right modules; exact QPA-derived AR controls; terminal charge `(-1)^(|C|+s(C))`; kept/deleted conversion contributes the global factor `(-1)^n` on both shores; anchor endpoints are reserved before any complementary Morse contraction.

## Linear operator

For an original projective `P`, the reverse source wall is `nu(P)`. The actual projective boundary identity decomposes `rad P` into the sources `y->P`, with multiplicities `m(y,P)`.  On a reverse-shore packet containing `nu(P)`, the tested operator is

```text
B(C)=sum_y m(y,P)[(hat_tau^-1(C)-{P}) union {y}].
```

This is defined from the genuine Nakayama labeling and the actual AR boundary row, not from an abstract TQ anti-isomorphism.  Repeated outputs are added with multiplicity before Morse matching.

## First two-exit boundary: reversed lollipop

The original projective `P=1` has `rad P=0 ⊕ 5` in the boundary row, and `nu(P)=3`.  Applying `B` to the reserved reverse interval `123(-)->107(+)` gives the nonterminal current

```text
[120] + [121] - [124] - [125]
```

It has the unique sign-compatible matching

```text
124(-)->120(+),   125(-)->121(+),
```

both along coordinate `2`.  These four vertices are disjoint from the reserved handed target interval `123(-)->122(+)` and from the ordinary Q-complement pairs `114/115` and `119/118`.  The script constructs the degree-zero and degree-one maps and verifies `∂F_1=F_0∂` exactly.  Contracting the branch correction and ordinary complement in either order leaves the same handed interval isomorphism.  More strongly, after reserving `122/123`, the full complement sign graph has exactly two maximal matchings and both are complete; its unique residual is empty.  Before reservation there are three anchor-to-complement sign edges (`114/122`, `123/115`, and `123/121`), so the priority is substantive.  Thus anchor-priority is locally confluent on this first exact multi-exit boundary.

## Multiplicity collision stress: loop with two exits

For original `P=0`, the exact boundary row is `rad P=1 ⊕ 2 ⊕ 6` and `nu(P)=3`.  The eight reverse terminal packets generate `24` raw branch incidences.  Set union makes them collide with output multiplicities `1,1,3,3,3,3,5,5`; signed aggregation reduces them to the cube current

```text
-[1008] + [1010] + [1012] - [1014] + [2032] - [2034] - [2036] + [2038]
```

on optional coordinates `{1,2,10}`.  A single global toggle in any of those coordinates contracts the whole current, and coordinates `1,2` are genuine projective-wall toggles.  Hence the globally coherent coordinate rule has the unique empty residual.

Arbitrary greedy one-edge contraction is not confluent.  The sign graph has `9` complete maximal matchings and `8` maximal size-three matchings.  The latter leave four distinct antipodal residual pairs.  The first certified dead end leaves

```text
negative [2034], positive [1012]
```

at Hamming distance `3`.  Its residual current is nevertheless the boundary of the stored path `[2034, 1010, 1008, 1012]`, whose edge roles are unmatched/matched-reverse/unmatched.  All eight incomplete matchings have such an exact alternating certificate.  Thus the obstruction is to literal residual uniqueness under local pair deletion; retaining the gradient-path differential removes it at chain level.

## Exact conclusion

The linear multiplicity-aware boundary operator survives the first two-exit actual control and is null on the complementary Morse summand, so it does not disturb the anchor-priority handed relay. The three-exit control proves that anchor priority alone is not a confluence theorem for arbitrary local matchings.  A universal rule must choose a globally coherent coordinate matching or retain the induced gradient-path differential.  This is not a proof of cyclic terminal reversal.

## Source integrity

- `data/op-invariance/terminal_actual_boundary_residue_obstruction.json`: `ae0c9c6c0ecf9ebfccc5517933ff8003c615e02300dd7e21df35f0a4f738265b`
- `data/op-invariance/terminal_nakayama_boundary_relay.json`: `c539e705799c384ffc93435d9bae33647a090e45fba615cde08ef322dbd1f37b`
