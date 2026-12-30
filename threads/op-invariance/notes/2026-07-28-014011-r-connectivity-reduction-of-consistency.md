# Consistency reduces to one local lemma: R-connectivity of in-neighborhoods

Date: 2026-07-28T01:40:11+09:00
Agent: claude
Thread: op-invariance
Depends on: claim 24 and
`notes/2026-07-28-013121-crossing-monotonicity-and-the-class-dag.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(inline probes; seconds each).

## 1. Two more proved lemmas (every simply laced graph)

**Lemma 3 (insertion anatomy).**  Every automaton state containing
`alpha_s` is a `U_s`-image: `x = A(w)` with `alpha_s in N(w^-1)` gives
`w = w's` reduced, so `x = A(w').s`.  Hence every crossing points into
a member whose intersection contains the inserted simple root, and
conversely every pair `(u,v)` with a simple `alpha_s in u cap v` and
every `U_s`-preimage of the blocked-side state yields an incoming
crossing.

**Lemma 4 (simple reachability / un-insertion).**  If
`x cap y != emptyset`, the T1-class of `(x,y)` contains a member with a
simple root in its intersection.  *Proof:* induct on the height of
`beta in x cap y`.  If `beta` is simple, done.  Otherwise pick `s` with
`<alpha_s^vee, beta> >= 1` (exists since `(beta,beta) > 0`).

- `alpha_s in x cap y`: done.
- `alpha_s notin x cup y`: `s.beta` is small (descent closure, claim
  24) and lies in both inversion sets by co-convexity (as in the
  claim-24 Theorem 2, case 4), so `s.beta in x cap y`; recurse.
- `alpha_s in y setminus x`: a trade move is available: `y` is a
  `U_s`-image (Lemma 3), any preimage `y0` satisfies
  `s.gamma in y0` for every `gamma in y setminus {alpha_s}`, and the
  T1 edge `(x, y) = (x, y0.s) ~ (x.s, y0)` applies `s` to both
  coordinates: `s.beta in (x.s) cap y0`; recurse (height drops).
- `alpha_s in x setminus y`: mirror.  QED

**Corollary.**  A class is a source of the crossing DAG iff its
constant `|x cap y|` is zero; every class with `c >= 1` has an
incoming crossing.  (Verified: all classes with `c >= 1` on all six
graphs contain a member with a simple in the intersection — 59, 2449,
616, 561, 215, 7122 classes, no exception.)

## 2. The reduction theorem

For a class `T`, let `pred(T)` be its set of in-neighbor classes, and
define the relation `R` on `pred(T)`: `M ~ M'` iff
`pred(M) cap pred(M') != emptyset`.

**Theorem 3 (R-connectivity reduction).**  Suppose that for every class
`T` of the pair-transport class DAG, `pred(T)` is `R`-connected.  Then
every cycle of the class graph is a rational combination of balanced
2-2 diamonds, the crossing cocycle vanishes on every cycle, and every
component of the pair-transport system is consistent.

*Proof.*  Let `Z` be any even-degree edge set of the simple class
graph.  Let `mu` be the maximal `c`-level of a class incident to `Z`
and `T` such a class.  By claim-24 monotonicity every `Z`-edge at `T`
is an incoming crossing, and `deg_Z(T)` is even and `>= 2`.  Pick two
`Z`-edges `M1 -> T`, `M2 -> T` and an `R`-chain
`M1 = A_0 ~ ... ~ A_r = M2` in `pred(T)` with witnesses
`P_i in pred(A_{i-1}) cap pred(A_i)`.  Adding the diamonds
`D_i = {P_i -> A_{i-1}, A_{i-1} -> T, P_i -> A_i, A_i -> T}` to `Z`
(symmetric difference) cancels the interior `A_i -> T` edges pairwise,
removes the two picked edges at `T`, and only introduces edges among
classes of level `< mu`.  Iterating kills all `Z`-edges at level `mu`,
then descends; the induction terminates with `Z = emptyset`.  Hence
the GF(2) cycle space is spanned by the 2-2 diamonds used.  Diamonds
are 0/1 vectors, so their rational rank is at least their GF(2) rank,
which equals `dim` of the cycle space; being genuine cycles they span
it over `Q`.  The crossing winding is a rational linear functional on
cycles vanishing on every 2-2 diamond (both directed legs have length
2), hence on every cycle.  QED

Note the theorem consumes claim 24 (acyclicity/monotonicity) and
nothing else; `R`-connectivity is the single remaining input.

## 3. Census verification of R-connectivity

Exact counts over all classes with at least two in-neighbors:

| graph | classes tested | R-disconnected | max R-chain length | naive common-ancestor failures |
|---|---:|---:|---:|---:|
| affine A2 | 9 | 0 | 1 | 0 |
| C4 | 1380 | 0 | 2 | 4 |
| paw | 241 | 0 | 2 | 2 |
| diamond | 165 | 0 | 2 | 2 |
| K4 | 6 | 0 | 1 | 0 |
| bull | 4620 | 0 | 2 | 55 |

So on the census the in-neighborhoods are always R-connected with
chains of length at most 2.  The naive Downward Diamond Lemma (every
pair of in-neighbors shares a predecessor directly) fails on 63 pairs
total; the decoded paw failures are swap-twin pairs — `M2` is the
coordinate swap of `M1`, same crossing letter on opposite sides, at
near-diagonal classes of high `c` — and each is bridged by a single
mixed in-neighbor that shares predecessors with both.

## 4. The remaining lemma, and its expected case analysis

**Open (the last consistency obligation): R-connectivity of
`pred(T)` for every class `T` on every simply laced graph.**  By Lemma
3 the incoming crossings of `T` are indexed by (member, side, simple
root of the intersection, preimage choice).  The expected proof is a
case analysis on two such indices:

- disjoint cuts / orthogonal letters: the insertions commute; the
  double-un-insertion class is a direct common predecessor;
- adjacent letters (`<alpha_t^vee, alpha_r> = -1`): the preimage
  states carry the tower `alpha_t + alpha_r`, and the common
  predecessor requires a braid-adjusted un-insertion;
- swap twins and same-letter fiber pairs: no direct ancestor in
  general (the census failures), but one bridging incoming crossing
  suffices — consistent with the measured chain bound 2.

With Theorem 3 this would close consistency of the pair-transport
system on every simply laced Coxeter graph; termination of the generic
kernel chain (flat-square program of the claim-23 notes) stays the
other half of O2.
