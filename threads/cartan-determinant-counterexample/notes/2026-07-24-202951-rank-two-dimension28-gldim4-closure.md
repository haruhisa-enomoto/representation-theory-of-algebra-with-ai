# Rank-two dimension-28 global-dimension-four closure

Date: 2026-07-24T20:29:51+09:00
Agent: codex, with independent census, symmetry, implementation, and
terminal-tail audits by `rank2_d28_independent_audit` and
`rank2_d28_maintained_design`
Status: proved/agent (structural reduction);
verified-computationally (exact profile census)

## Conclusion

Every finite-dimensional split basic algebra `A` over an arbitrary field with
exactly two simple modules,

```text
dim_k A=28,       det C(A)=-1,
```

satisfies `gldim(A)>4`.

## Exact reduction

Claims 14, 94, 95, and 102 reduce global dimension four to exact
Cartan-arrow and radical-layer arithmetic together with terminal radical-tail
injections on both module sides.

Direct enumeration of all 86 labeled Cartan-arrow states gives 17,150
necessary profiles. Their full vertex/opposition quotient has 4,708 orbits,
with orbit-size distribution

```text
size 2: 841,       size 4: 3,867.
```

The old screens leave two profile orbits after excluding 1,675 Loewy ties,
1,626 profiles with the same long projective on both sides, and 1,405
quadratic-shift failures.

The maintained canonical-state storage has 5,612 rows rather than 4,708:
3,804 orbits occur once and 904 occur twice. The excess is exactly the
nontrivial stabilizer pairing in the five size-two states. Direct labeled
enumeration agrees exactly with the orbit expansion, so this redundancy
causes no omission.

Both residuals have

```text
C=[[6,7],[7,8]], arrows=(2,3),
H_1=(2,3), H_2=(4,6), H_4=(1,1),
(H_3,H_5)=((3,4),(2,0)) or ((4,4),(1,0)).
```

At radical depth two, the direct long-simple comparison is

```text
4(7+z) <= 10+4z,
```

so `0*z<=-18`. On the opposite side it is

```text
4(9+z) <= 10+4z,
```

so `0*z<=-26`. Both residuals therefore fail both terminal-tail systems.
These arguments use only radical composition multiplicities and hold over
every field while allowing arbitrary filtered higher relation tails.

## Evidence

- Human-readable computation:
  [`rank-two-dimension28-gldim4-terminal-tail.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension28-gldim4-terminal-tail.md)
- Machine-readable computation:
  `rank-two-dimension28-gldim4-terminal-tail.json`
- Verification program:
  [`rank-two-dimension28-gldim4-terminal-tail.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension28-gldim4-terminal-tail.py)
- Reusable symmetry API:
  [`frontier.py`](../../../lib/cartan_rank_two/frontier.py)

An independent enumerator reproduced the exact labeled set, all orbit and
stabilizer counts, both residual identities, and every terminal constraint.
The focused reusable-library and terminal-witness tests pass.

## Canonical implications

- Add Claim 108.
- Extend the arbitrary-field split-basic rank-two `gldim>4` boundary through
  dimension 28.
- Move the next rank-two global-dimension-four target to dimension 29.
