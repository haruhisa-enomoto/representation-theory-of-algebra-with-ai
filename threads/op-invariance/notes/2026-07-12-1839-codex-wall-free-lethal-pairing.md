Date: 2026-07-12 18:39 JST
Agent: codex
Type: proof

# Wall-free lethal configurations pair uniformly; corank 4 is one wall scalar

Continuation of the approved codex corank-4 campaign.  This independently
audits and then sharpens Theorem M of
`2026-07-12-1814-claude-mu-expansion-theorem.md`.  Write

```text
mu(C) = sum (-1)^|T|
```

over nonempty `T subset Dead(C)` whose ancestor cones cover `C`, and
`zone(C)=C union N^-(C)`.  Theorem M gives

```text
N_k = binom(n,k) + sum_C mu(C) binom(n-|zone(C)|, k-|C|).       (M)
```

All conventions are those of the active ledger and Theorems L/M.

## 1. Complete wall-free classification

**Theorem WF.**  Suppose `C cap P` is empty.  Then

```text
mu(C) != 0
  iff the SCC condensation of Gamma[C] has no arrows
  iff C is a disjoint union of strongly connected components with no
      arrows between distinct components.
```

In that case, if `c(C)` is the number of components,

```text
mu(C)=(-1)^c(C).
```

Proof.  With no projective in `C`, every member is dead: no ladder can meet
the empty projective wall.  For `t in C`, its cone is the set of vertices
which reach `t` in `Gamma[C]`.  Let `S_1,...,S_r` be the sink SCCs of the
condensation DAG.  A subset `T` has union of cones equal to `C` exactly when
`T cap S_i` is nonempty for every `i`: necessity holds because a sink SCC
cannot reach a different component, and sufficiency holds because every
vertex of a finite condensation DAG reaches a sink SCC.

The defining alternating sum therefore factors.  On each sink SCC,

```text
sum_{empty != U subset S_i} (-1)^|U| = -1.
```

Every vertex outside the sink SCCs is unrestricted in `T`, contributing a
factor `1-1=0`.  Thus `mu(C)` vanishes unless every SCC is a sink, which is
equivalent to having no condensation arrows.  In the remaining case the
product of the `r=c(C)` factors is `(-1)^r`. ∎

**Corollary WF-dual (termwise reversal pairing).**  Every wall-free term of
the lethal enumerator pairs term-by-term with a wall-free term on the
reversed side, in every size and hence every corank.

Proof.  The map `C -> tau C` is a digraph isomorphism from subsets of
`V minus P` to subsets of `V minus I`.  It preserves the SCC decomposition,
size, and `mu`.  For a shaped `C` as in Theorem WF, the zone lemma in
Theorem R gives

```text
|C union N^-(C)| = |tau C union N^+(tau C)|.
```

The right side is the reversed-side zone.  Thus the corresponding terms in
(M), including their full `(1+x)` factors, agree. ∎

This proves much more than the previously isolated singleton balance: all
lethal polymers away from the wall, including every interaction between
them, are already finished uniformly.

## 2. There are no wall terms of size at most two

**Lemma W2.**  If `C cap P` is nonempty and `|C| <= 2`, then `mu(C)=0`.

Proof.  A projective is never dead.  For a union of dead cones to cover a
projective `P`, some dead endpoint must have `P` as an ancestor.  At size
two the only possible nontrivial path is the arrow `P -> w`, but then the
first ladder layer of `w` already meets `P`, so `w` is covered.  With two
projectives there is no dead member at all. ∎

## 3. Complete size-three wall classification

**Lemma W3.**  A wall-containing three-set has nonzero `mu` if and only if,
after relabelling, it is the bad core

```text
C={P,y,z},  P -> y -> z,  tau z=P,
```

with the possible backarrow `z -> y`.  In every case `Dead(C)={z}`,
`cone_C(z)=C`, and `mu(C)=-1`.

Proof.  As above, a dead cone must contain `P`.  Two projectives and one
nonprojective cannot work: the last step of any path from a projective to
the nonprojective is a projective feeder, so the endpoint is covered at
ladder layer one.  With one projective and two nonprojectives, a direct
arrow from `P` to the dead endpoint also covers it.  The only remaining
ancestor shape is `P -> y -> z`, without the chord `P -> z` (also forbidden
by finite-type no-sectional-bypass).

The ladder of `z` is

```text
z, {y}, (in_C(y)-tau z)_+.
```

It dies exactly when `tau z=P`.  Without a backarrow the third vector is
zero.  With `z -> y`, Lemma D applied to the 2-cycle `y <-> z` forces
`tau y=y` (since `tau z=P`), and the next vector is again zero.  The other
members are covered, so the stated cone and `mu=-1` follow. ∎

These are precisely the corank-3 bad-chain cores; their Q/S cardinalities
are equal by the already-proved corank-3 theorem.

## 4. Exact scalar left at corank 4

Let `Core_Q` be the size-three cores of Lemma W3 and let `Wall4_Q` be the
wall-containing four-sets with nonzero `mu`.  Define

```text
Sigma_4(Gamma)
  := sum_{C in Core_Q} |zone(C)|
     + sum_{C in Wall4_Q} mu(C).                            (S4)
```

**Corollary S4.**  The corank-4 target is equivalent to the single scalar
identity

```text
Sigma_4(Gamma_A) = Sigma_4(Gamma_A^op).
```

Proof.  In the `k=4` instance of (M), Corollary WF-dual cancels every
wall-free term, and Lemma W2 removes wall sizes one and two.  A core
contributes `-(n-|zone(C)|)`, while a size-four wall configuration
contributes `mu(C)`.  The core counts themselves agree under reversal, so
the common `-n * #Core` parts cancel, leaving exactly (S4). ∎

This is a strict reduction, not a relabelling of the original target: all
wall-free ladder dynamics and all configurations of sizes at most two have
been proved to cancel, and the size-three terms are completely classified.

## 5. Next proof mechanism and audit warning

Each size-three core is the left-wall three-window of a maximal
arrow-rotation orbit.  A scratch allocation of every term in (S4) to that
arrow orbit (minimal four-cores allocated through their lethal mesh hook)
gave exact orbit-by-orbit Q/S equality on the full 16-algebra battery.
This strongly identifies the next lemma: an **arrow-orbit packet theorem**
for (S4), with the four-vertex cyclic patterns as the internal critical
events.  This diagnostic is not used as proof and is not proposed for the
ledger without a durable experiment.

The remaining mathematical gap is to prove that packet theorem.  Merely
restating (S4), or citing the battery equality, would fail the campaign's
completion criterion.

## Proposed ledger changes

None applied without owner instruction.  If later recorded as intermediate
progress: Theorem WF/WF-dual (all wall-free lethal terms paired uniformly),
Lemmas W2/W3, and the exact remaining scalar (S4), with the arrow-orbit
packet theorem explicitly open.
