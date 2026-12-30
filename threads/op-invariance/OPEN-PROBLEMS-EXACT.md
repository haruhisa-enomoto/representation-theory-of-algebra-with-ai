# TQ-OP open problems: exact cap-free handoff

**Update, 2026-12-16.** [Universal TQ-OP and the three identities](../relative-program/notes/2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md)
are proved at `proved/agent` (relative-program:101, op-invariance:22–25).
There is a bijection at each fixed door. Auxiliary proposals for
specific expansions are separate. The definitions below still apply.
The open status, claim numbers and computational frontiers below are
historical.

Status date: 2026-07-28.  This was the standalone handoff for the
three open identities equivalent to universal TQ-OP.  It supersedes
`OPEN-PROBLEMS.md`, whose fixed-cutoff formulation and evidence labels were
audited in
`notes/2026-07-28-205028-open-problems-handoff-audit.md`.

The exact cap-free core/door reduction is proved in
`notes/2026-07-28-210107-cap-free-core-door-reduction.md`.  The formal
decoupling and reflection lemmas are proved in
`notes/2026-07-28-202409-four-lemma-route.md`.

## 0. Logical scope

The equivalence established here is

```text
universal TQ-OP
    iff
Problem A + Problem B + Problem C.
```

Universal TQ-OP implies graded OP for representation-finite algebras through
Theorem L.  The reverse implication is not claimed: TQ-OP quantifies over all
valid abstract translation quivers, not only realizable Auslander--Reiten
quivers.  Thus A+B+C are a sufficient route to OP and an exact reformulation
of the stronger universal TQ-OP conjecture.

## 1. Exact background definitions

A finite translation quiver `Gamma=(V,E,tau)` consists of a finite quiver and
an injective partial map `tau` satisfying

```text
N^-(x)=N^+(tau x)        for every x in dom(tau).
```

It is **valid** here when it has no loops and no multiple arrows.  The
projective vertices are `P=V-dom(tau)`.  The reversed translation quiver
`Gamma^rev` reverses every arrow and has translation `tau^{-1}`.

Fix `D subseteq V`.  For a nonprojective `x in D`, define vectors indexed by
`D`:

```text
V_0=e_x,

V_1(u)=sum_(u -> v, v in D) V_0(v),

V_r(u)=(
    sum_(u -> v, v in D) V_(r-1)(v)
    -
    [u=tau(w), w in D, N^-(w) cap D != empty] V_(r-2)(w)
)_+.
```

for `r>=2`.  Truncation is applied after the complete sum and subtraction.
Because `tau` is injective, the possible `w` is unique.

The source `x` is **grounded in D** when some layer `V_r` has a positive
coordinate at a projective vertex of `D`.  This is an existential definition
over all `r>=0`; there is no mathematical iteration cutoff.  A run which
continues forever without hitting a projective is ungrounded.  The set `D` is
**deletable** when every nonprojective member of `D` is grounded.

Let

```text
LP_k(Gamma)=#{deletable D subseteq V : |D|=k}.
```

This is deleted-size grading.  The kept-size polynomial used for OP is
obtained by the harmless reindexing `k -> |V|-k`.

**TQ-OP conjecture.**

```text
LP_k(Gamma)=LP_k(Gamma^rev)
```

for every valid finite translation quiver and every `k`.

Iteration caps in the reference engines are verification devices only.  The
recorded small strata showed no boundary effect at cap 600, but that cap is
not valid as a universal definition.

## 2. Exact core/door reduction

Let

```text
Z  = dom(tau),
w_i = tau(z_i),
CW = Z union tau(Z),
S_i = N^-(z_i)=N^+(w_i).
```

The restriction of `tau` decomposes `CW` into chain and cycle blocks, called
the **core shape**.  Relevant arrows inside `CW` occur in orbits of

```text
psi(u,v)=(tau(v),u)
```

where defined.  A **b-choice** selects the relevant orbits containing
core-to-core data.  Ladder-invisible CW orbits, such as
`c_(L-1) -> c_0` on a single chain, are omitted.

Every vertex outside `CW` is projective-injective.  For such a vertex `p`,
its pattern is

```text
T(p)={i : p in S_i}.
```

The model has `CW` together with one optional region vertex `r_T` for a
nonempty pattern `T`, wired by

```text
r_T -> z_i,       w_i -> r_T       for i in T.
```

Fix `D_cw subseteq CW` and a source `z in D_cw cap Z`.  Run the exact ladder
on `D_cw` using only the relevant internal arrows.  Let:

- `e_z=1` if the run reaches a projective chain foot in `D_cw`, and `0`
  otherwise, including death or genuine nontermination;
- `W_z subseteq Z` be all core vertices active at some layer.

For a door `U subseteq Z`, define

```text
N_M(U,s)
  = #{D_cw subseteq CW :
       |D_cw|=s and every z in D_cw cap Z satisfies
       e_z=1 or W_z cap U != empty}.
```

The exact all-fail theorem says that the selected external region vertices
affect deletability only through the union `U` of their patterns.  Moreover,
the reversed model has the same regions under the index-preserving
identification

```text
z_i in M  <->  w_i=tau(z_i) in M^rev.
```

Consequently, for each fixed core shape:

```text
TQ-OP holds for every quiver of that shape
    iff
N_M(U,s)=N_(M^rev)(U,s)
for every b-choice, U, and s.                              (Core)
```

A failing exact door cell gives an explicit finite counterexample: use `CW`
alone for `U=empty`, or adjoin one projective-injective vertex of pattern
`U`.

Decoupling proves (Core) for every b-choice without an inter-block orbit once
it is known on each block.  Single chains become Problem A, single cycles
become Problem B, and the remaining inter-block choices are Problem C.

## 3. Problem A: exact chain flip-invariance

### Data

Let `L>=3`, let

```text
B subseteq {1,...,L-2},
positions={0,...,L-1},
tau(p)=p-1        (p>=1).
```

Position `0` is the projective foot.  For every `d in B`, take all valid
arrows

```text
p -> p-d,         p -> p+d+1.
```

For `D subseteq {0,...,L-1}` and a source
`j in D cap {1,...,L-1}`, the exact recurrence is

```text
V_0=e_j,

V_r(p)=(
    sum_(d in B) (V_(r-1)(p-d)+V_(r-1)(p+d+1))
    -
    [p,p+1 in D and N^-(p+1) cap D != empty] V_(r-2)(p+1)
)_+,
```

with out-of-range and out-of-`D` coordinates equal to zero and no
subtraction at `r=1`.

Let `e_j(D)=1` exactly when some layer has `V_r(0)>0`, and let `W_j(D)` be
all nonprojective positions active at some layer.  There is no cutoff.  Put

```text
N_(L,B)(U,s)
  = #{D : |D|=s and every j in D cap {1,...,L-1} satisfies
       e_j(D)=1 or W_j(D) cap U != empty}.
```

### Open statement

With `rho(j)=L-j`, prove or refute

```text
N_(L,B)(U,s)=N_(L,B)(rho(U),s)
```

for every `L,B,U,s`.

This is exactly the single-chain part of (Core).  The chain of length two,
omitted by `L>=3`, has no gap orbit and is trivial.

### Established evidence and obstructions

- `proved/agent`, exact and all lengths: `B=empty` is immediate, and
  `B={1}` is proved by the run calculus and an eight-dimensional
  `Q(x)` transpose-duality certificate in
  `notes/2026-07-28-214107-problem-a-gap1-exact-transpose-duality.md`.
- `proved/agent`, exact for every single gap `B={d}` with `d>=2` and
  `L<=3d+3`: the unwrapped range `L<=3d+1` is handled by one
  11-dimensional diamond-band duality; the first wrapped boundary has a
  60-dimensional exact observable presentation; and the second wrapped
  boundary has a ten-dimensional extension to a 70-dimensional ambient
  module with 256 exact forward-span reversal certificates; see
  `notes/2026-07-28-233516-problem-a-uniform-single-gap-diamond-band-theorem.md`,
  `notes/2026-07-29-025824-problem-a-first-wrapped-single-gap-boundary-theorem.md`,
  and
  `notes/2026-07-29-060506-problem-a-second-wrapped-single-gap-boundary-theorem.md`.
- `verified-computationally` under cap 600: every `L<=10` and every one of
  the `2^(L-2)` gap sets; no cap-boundary effect was observed.
- The balance is aggregate at the recorded W-profile level.  At
  `L=4`, `B={1}`, the profile multiset is not invariant under the required
  flip, so the flip does not induce a termwise W-profile bijection.
- In that minimal cell, the two sides balance by

  ```text
  (f_A-f_B)(1-f_C)=0,       A triangle B subseteq C,
  ```

  with `A=011`, `B=110`, `C=101` and
  `f_X(U)=[X cap U != empty]`.
- The chain gap set is shifted:

  ```text
  Delta={d+1 : d in B}.
  ```

  The dimension-eight `{2}` machine now gives the exact `B={1}` theorem
  above.  The dimensions 20 and 28 for `{2,3}` and `{2,3,4}` remain
  insufficient for the corresponding chain identities.  For
  `B={1,2}`/`Delta={2,3}`, the 20-dimensional module and its Problem-A
  boundary duality have now been upgraded exactly over `Q(x)`, conditional
  on an explicit open 22-state recognition lemma (equivalently, 45
  future-profile rewrites); see
  `notes/2026-07-28-222101-problem-a-b12-recognition-boundary.md`.

### Main routes

1. **Exchange calculus.**  Derive the signed W-profile difference from
   relations `(f_A-f_B)M` in which `M` contains a factor `(1-f_C)` and
   `A triangle B subseteq C`.
2. **Uniform interval duality.**  Construct a finite presentation uniformly
   in `B` and prove its reversal self-duality.  Gappy `B` has rapidly growing
   observed Hankel rank, so the argument must be structural.

### Verification

```python
import sys
sys.path.insert(0, "experiments/op-invariance")
from tq_core_reduction_theorem import build_model
from tq_route_lemmas import door_counts, chain_arrows

m = build_model((L,), ())
c = door_counts(m, chain_arrows(m, bmask))   # c[s][U]
```

The current engine uses cap 600.  It is suitable for regression on the
recorded `L<=10` scope and for short candidate tests, but a proposed
unrestricted theorem must be proved for the exact recurrence.

The exact `B={1}` certificate is independently reproducible by:

```bash
uv run python experiments/op-invariance/tq_problem_a_gap1_exact.py
```

## 4. Problem B: exact cycle door-reflection

### Data

Let `m>=1`, let `Z=Z/m`, and put `tau(i)=i-1`.  There are no projective
vertices in `CW`.

The allowed internal b-orbits are the distinct difference classes

```text
{d,1-d} modulo m
```

which do not meet `{0,1}`; the excluded class would contain a loop or a
psi-diagonal arrow.  A b-choice selects allowed classes, and `Delta` denotes
the union of their residues.  The internal arrows are

```text
i -> i+delta        for every i in Z/m and delta in Delta.
```

For `D subseteq Z`, run the exact core ladder from every `j in D` and let
`W_j(D)` be all positions active at some layer.  Since the cycle has no
projective foot, `e_j=0`.  Define

```text
N_(m,Delta)(U,s)
  = #{D subseteq Z : |D|=s and
       W_j(D) cap U != empty for every j in D}.
```

### Open statement

Prove or refute, for every allowed `m,Delta,U,s`,

```text
N_(m,Delta)(U,s)=N_(m,Delta)(-U,s),
-U={-u modulo m : u in U}.
```

This is exactly the single-cycle part of (Core).  Only door sets not
rotation-equivalent to their reflection carry content.

### Established evidence and obstructions

- `verified-computationally` under the recorded caps: all allowed nonempty
  `Delta` and all door orbits for `m=6,...,12`, comprising 19,694
  configurations (13,218 chiral), with zero mismatches and no observed
  cap-boundary effect.  Smaller cycle cases are trivial by achirality.
- The complete family `Delta={2,m-1}` is now `proved/agent` for every
  `m,S`: the two-wall progression law, clean-feed/least-fixed-point alive
  law, wrapped full-cycle case, and exact 38-state trace formula are proved;
  every `M`, `B`, and `C` trace is reversal-invariant over `Q(x)`, with the
  large 26-state `M` component handled on its 73-dimensional trace quotient
  (`notes/2026-07-29-070511-delta2-alive-law-and-all-m-reflection-theorem.md`).
- For `Delta={2,3}` and `{2,3,4}`, the interval/main-sector machines have
  `verified-computationally` symmetric corank-one intertwiners in the stated
  finite-field specialization.  Their wrapped correction sectors are not
  structurally derived.
- Recorded no-go results: the correction is not `tr(A_w E)` over the
  20-dimensional interval machine; antipodal pair words inflate rank;
  occupancies need not be cyclic arcs; and current correction ranks cannot be
  pinned from feasible tables.
- The Tzeng forward-span pipeline certifies a **fixed** difference shape once
  exact finite presentations of its interval and correction sectors are
  supplied.  It is not by itself a uniform proof over all `Delta`.

### Main routes

1. Derive exact wrapped-sector presentations, first for `Delta={2,3}`, and
   apply the fixed-shape Tzeng certification.
2. Port the exchange calculus from Problem A.
3. Prove a parameter-uniform transpose-duality theorem which includes both
   interval and wrapped sectors.

### Verification

Use

```python
m = build_model((), (m_len,))
c = door_counts(m, chain_arrows(m, bmask))
```

with the same imports as Problem A.  Again, capped output is bounded
computational evidence, not the exact definition.

## 5. Problem C: exact coupled-block identities

### Data and open statement

Let the core shape contain at least two blocks, and let the b-choice contain
at least one inter-block psi-orbit.  With the exact statistics of Section 2,
prove or refute

```text
N_M(U,s)=N_(M^rev)(U,s)
```

for every such shape, b-choice, door `U`, and occupancy `s`, using the
index-preserving reverse-model identification.

### Conjectured exchange mechanism

For a fixed `D_cw`, write its door-hit function as

```text
g_D(U)=product_(non-exiting sources j) f_(W_j)(U),
f_X(U)=[X cap U != empty].
```

The conjecture is that the signed difference of the two occupancy-`s` sums
lies in the exchange ideal generated by terms

```text
(f_A-f_B) M
```

where `M` is a monomial in `f_X` and `1-f_X` containing some factor
`1-f_C` with `A triangle B subseteq C`.  Such a term is identically zero as
a function of `U`.

### Established evidence and obstruction

- `verified-computationally` under cap 600: every core shape of size at most
  four and every b-choice; the core-four stratum contains 5,722 b-choices in
  total, with no observed cap-boundary effect.
- The decoupling theorem is `proved/agent`, so only b-choices with a genuine
  inter-block orbit remain here.
- The first two aggregate-only cells are now exact and uncapped:
  on `(2,3)|()` with b-masks `3` and `5`, all trajectories terminate or
  enter an exactly detected period-two cycle, and at each exceptional
  occupancy the full signed profile difference is respectively the single
  exchange generator

  ```text
  (f_3-f_2)(1-f_5),       (f_4-f_5)(1-f_3).
  ```

  This is `verified-computationally` over all `96` `(b,s,U)` door cells in
  `notes/2026-07-29-075409-first-exact-coupled-exchange-atom.md`.
- The silent-top extension lemma upgrades these atoms to two exact
  all-length coupled families on `(2,L)|()`: `O_0 union O_1` and
  `O_0 union F` in the orbit notation of claim 28.  Once the growing chain
  top is arrow-isolated, each extension multiplies both orientation
  polynomials by `1+x*[new singleton door is open]`; five exact finite
  base cells close every `L>=3`.  This is `proved/agent` in
  `notes/2026-07-29-080233-silent-top-extension-two-coupled-families.md`.
- A genuinely moving-boundary family is also closed: on `(2,L)|()`,
  selecting all inter-block orbits and no intra-block orbit satisfies exact
  Problem C for every `L>=3`.  Its all-fail profile has a closed formula;
  the only reflected defects cancel by
  `#10-#01=u_1-u_n`.  This is `proved/agent` in
  `notes/2026-07-29-081321-all-interblock-two-chain-theorem.md`.
- Exhaustion rules out every **vertex-relabeling** mechanism in the recorded
  cells

  ```text
  (2,3)|()       b=3,5,
  (2,2)|(2,)     b=3,5,10,
  (2,3)|(1,)     b=3,7,9,13.
  ```

  This does not exclude a configuration-dependent, signed, or other
  non-geometric bijection.

Problem A is the recommended warm-up because the first aggregate exchange
already appears there without inter-block dynamics.

## 6. Computational frontier

Within the recorded bounded computations, a counterexample has not been
found.  The first strata beyond those sweeps are:

- single chains `L>=11`;
- single cycles `m>=13`;
- coupled shapes of core size at least five.

Useful next finite tests are `L=11`, `m=13`, the two-block families `(2,L)`
and `(2 | m-cycle)`, and symmetry-reduced core-five shapes.  These are
falsification and mechanism-discovery tests; no finite positive sweep proves
the unrestricted identities.

## 7. Evidence map

- Exact cap-free core/door theorem:
  `notes/2026-07-28-210107-cap-free-core-door-reduction.md`,
  `proved/agent`.
- Decoupling and chain reflection:
  `notes/2026-07-28-202409-four-lemma-route.md`,
  `proved/agent`.
- Core reduction and bounded core checks: claim 24 and
  `notes/2026-07-28-192516-core-reduction-theorem.md`.
- Exact one-class tube theorem: claim 26; broader computational certificates:
  `notes/2026-07-28-115042-tube-delta2-alive-law-transfer-theorem.md`.
- Audit of the superseded handoff:
  `notes/2026-07-28-205028-open-problems-handoff-audit.md`.
- Reference implementations:
  `experiments/op-invariance/ladder_profile_translation_quivers.py`,
  `tq_core_reduction_theorem.py`, `tq_core_allfail_engine.py`, and
  `tq_route_lemmas.py`.
