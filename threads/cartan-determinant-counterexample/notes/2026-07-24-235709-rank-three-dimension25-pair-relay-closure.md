# Rank-three dimension 25 closes after targeted profiles

Date: 2026-07-24T23:57:09+09:00
Agent: codex, with exact execution by `rank3_d25_pair_relay`
Status: proved/agent (pair and profile relay reductions);
verified-computationally (exact dimension-25 census)

## Result

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly three simple modules, `dim_k A<=25`, and `det C(A)=-1`
satisfies `gldim(A)>3`.

## Exact closure

The dimension-25 pair frontier contains 434,916 orbits representing
5,213,208 labeled loopless strongly connected pairs after the two-sided
second-syzygy and length-three-capacity screens. Claim 116's pair relay
leaves only 36 pair orbits.

Complete profile enumeration on those pairs gives 1,060 profile orbits. The
older profile screen leaves 459 on 31 pairs. The maintained all-depth relay
closes them exactly:

```text
left terminal all-depth failure             370
left zero-Q_3 relay                           83
right zero-Q_3 relay                           6
survivors                                     0.
```

The exact census, proof dependencies, command, and compact reproducible
record are in
[`rank-three-dimension25-gldim3-pair-relay.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension25-gldim3-pair-relay.md).

The exact scratch run used the maintained library and was promoted into a
tracked assertion-bearing reproducer. A prior exact dimension-24 comparison
matched every census and pair-relay count. Both dimension-25 orbit
checksums and all status partitions pass.

## Canonical implications

- Add the complete dimension-25 closure as Claim 121.
- Extend the arbitrary-field exactly-three-simple `gldim>3` boundary through
  dimension 25.
- Dimension 26 is the next rank-three `gldim<=3` numerical stratum.
