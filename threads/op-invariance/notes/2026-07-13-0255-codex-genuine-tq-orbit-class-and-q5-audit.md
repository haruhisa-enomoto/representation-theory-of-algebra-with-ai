Date: 2026-07-13 02:55 JST
Agent: codex
Type: computation

# Genuine translation-quiver orbit classes: correction audit, exhaustive acyclic evidence, and the q5 ambient boundary

## 0. Outcome

I independently audited

```text
2026-07-13-0153-codex-synthetic-translation-quiver-axiom-correction.md
```

and the correction passes: all 68 previously advertised asymmetric objects
fail the translation-incidence identity.  I then built a structurally
different generator in which that identity holds by construction, not by a
post hoc filter.  The permanent artifacts are

```text
experiments/op-invariance/genuine_tq_orbit_class_hunt.py
data/op-invariance/genuine_tq_orbit_class_hunt.json
results/op-invariance/genuine_tq_orbit_class_hunt.md.
```

Exact command:

```bash
bash tools/uv-run python \
  experiments/op-invariance/genuine_tq_orbit_class_hunt.py
```

No ladder-profile reversal asymmetry occurs in the recorded exhaustive
connected acyclic scopes: 184,610 multiplicity-free presentations through
six vertices and 199,808 incidence multiquiver presentations of multiplicity
at most two through five vertices.  There is likewise no asymmetry in the
fixed larger random scopes.  These are labeled topological presentations,
not isomorphism classes, and the result is computational evidence rather
than a theorem.

The requested diagonal q5 audit has a sharp two-level outcome.  Every long
chain orbit in the acyclic sweep and genuine AR controls has

```text
M5_Q(O,O)=M5_S(O,O).
```

However, the instrument also independently reproduces the concurrent
six-vertex cyclic translation-quiver counterexample: its rail-intrinsic
counts are `1=1`, but a foreign incoming arrow suppresses only the Q exit,
giving actual counts `0!=1`.  Thus the parity rails balance before ambient
fed-set exclusions, while the pure finite-translation-quiver equality is
refuted.  The acyclic sweep did not see this because the suppressing arrows
form an oriented triangle.

## 1. Audit of the defining axiom correction

Brenner's extracted definition is at

```text
references/derived/text/
  brenner-combinatorial-characterisation-finite-ar-quivers.txt
```

lines 164--176.  Its condition (i) is exactly

```text
mult(y->x)=mult(tau(x)->y)
```

for every nonprojective `x` and vertex `y`.  Brenner also imposes condition
(ii), nonemptiness of the predecessor mesh of every nonprojective vertex,
while explicitly remarking that (ii) is not generally part of the definition
of a translation quiver.  This is a convention nuance, not a defect in the
01:53 correction: the omitted equality alone already invalidates all old
witnesses.

I reran

```bash
bash tools/uv-run python \
  experiments/op-invariance/synthetic_translation_axiom_audit.py
```

and recovered exactly 68 asymmetric records and zero translation quivers.
For seed 101, trial 3644, the first defects are again at `x=6`,
`tau(x)=4`, with `y=7,9`.

## 2. Equality-orbit construction and completeness in acyclic scope

Fix `n` and an injective partial map `tau`.  On ordered vertex pairs impose
the equivalence relations

```text
(y,x) ~ (tau(x),y)
```

for every `x` in the domain of `tau` and every `y`.  An adjacency
multiplicity matrix satisfies the translation identity if and only if it is
constant on these equality orbits.  The generator assigns one multiplicity
to each orbit, so translation incidence and tau-injectivity hold identically.

Every finite acyclic quiver has a topological labeling `0<...<n-1`.  Under
such a labeling, an equality orbit can be nonzero precisely when every one of
its ordered pairs points forward.  Therefore enumerating every partial
injection and every assignment to the forward equality orbits covers every
acyclic translation-incidence quiver, with duplication from labels and
topological orders.  The verifier independently checks the object and its
reversal.  Loop-freeness and multiplicity-freeness are recorded as A0-type
conditions; the multiplicity-two sweep is explicitly a multiquiver extension,
not Brenner's unvalued class.

Brenner's stronger nonempty-mesh subfamily is counted separately.  This
distinction repairs the potentially misleading use of “genuine TQ” for
objects which satisfy the standard incidence definition but have an empty
nonprojective mesh.

## 3. Exact ladder-profile scopes

The exhaustive multiplicity-free counts are:

| `n` | connected incidence TQs | Brenner-nonempty | A0--A4 | A5 | H1/H2 | asymmetric |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 1 | 1 | 0 | 0 | 0 |
| 3 | 12 | 5 | 4 | 1 | 1 | 0 |
| 4 | 156 | 49 | 26 | 0 | 0 | 0 |
| 5 | 3,942 | 926 | 296 | 1 | 1 | 0 |
| 6 | 180,498 | 32,857 | 5,193 | 6 | 6 | 0 |

Thus the totals are 184,610 connected presentations, 33,838 satisfying
Brenner's nonempty-mesh convention, 5,520 passing A0--A4, and eight passing
both A5 and Brenner H1/H2.  Every forward and reverse factor ladder
terminated in this scope.

For multiplicity at most two the connected incidence-multiquiver counts are

| `n` | connected | nonempty meshes | actual multiple arrow | asymmetric |
|---:|---:|---:|---:|---:|
| 2 | 4 | 2 | 2 | 0 |
| 3 | 52 | 22 | 40 | 0 |
| 4 | 1,972 | 678 | 1,816 | 0 |
| 5 | 197,780 | 58,486 | 193,838 | 0 |

The constrained random valuation-one run made 200,000 trials on `7<=n<=11`
and retained 1,967 connected presentations, with zero asymmetries.  The
multiplicity-two run made 150,000 trials on `6<=n<=10` and retained 3,162,
again with zero asymmetries.  All eight committed real-AR controls satisfy
TQ, reversed TQ, A5, H1, H2, and profile symmetry.

The A5 positive cases have exact rationalized witnesses.  A negative A5
verdict is HiGHS infeasibility and is not accompanied by a symbolic Farkas
certificate; no theorem should be inferred from those negative labels.

## 4. Independent audit of the complementary forward-knitting generator

I also audited

```text
experiments/op-invariance/brenner_hammock_realizability_probe.py.
```

Its repaired invariant is correct.  When a vertex becomes an image of
`tau`, it is removed from the active set.  A later nonprojective mesh may add
new successors only to vertices outside the frozen `tau`-image, so no
completed mesh can be changed retrospectively.  Projective knitting also
uses only active vertices.  Consequently tau remains injective, every
created nonprojective mesh is nonempty, and translation incidence holds.
All arrows go from old to new vertices, so acyclicity is automatic.

The generator does not filter connectedness and is deterministic random,
not exhaustive.  Its stronger nonempty test matches Brenner's condition
(ii).  Reversal validity follows formally from the incidence equality,
although the script does not state a separate reverse assertion.

The fixed rerun produced 5,691 distinct labeled generated quivers with
`n>=4`; all 1,774 with `n<=8` and all 233 H1/H2 cases through `n=10` were
profiled.  No reversal asymmetry occurred.  This complementary result is
consistent with the equality-orbit sweep and has a genuinely different
generation mechanism.

## 5. Diagonal q5 self exits: rail data versus ambient exclusions

For every valuation-one chain sigma-orbit of arrow length `L>=5`, the
instrument computes the full `op_packet` fed-set values

```text
M5_Q(O,O), M5_S(O,O)
```

and a `rail_intrinsic` value.  The latter applies wall, fold, projective,
same-orbit incoming, endpoint, and unique-edge exclusions, but deliberately
ignores incoming blocker arrows belonging to foreign sigma-orbits.  Thus the
difference between the two counts is exactly ambient foreign-orbit
suppression.

| scope | structures | long chain orbits | Q/S actual total | Q/S rail total | Q/S ambient suppressed | mismatches |
|---|---:|---:|---:|---:|---:|---:|
| exhaustive acyclic incidence TQ, `n<=6` | 184,610 | 2 | 2/2 | 2/2 | 0/0 | 0 |
| Brenner-nonempty subfamily | 33,838 | 1 | 1/1 | 1/1 | 0/0 | 0 |
| random acyclic valuation-one | 1,967 | 8 | 8/8 | 8/8 | 0/0 | 0 |
| fixed 16-algebra AR corpus | 16 | 23 | 23/23 | 23/23 | 0/0 | 0 |
| certified `general_m4_00018` | 1 | 2 | 3/3 | 3/3 | 0/0 | 0 |
| certified `general_m4_00197` | 1 | 2 | 2/2 | 2/2 | 0/0 | 0 |
| certified cyclic finite-TQ counterexample | 1 | 1 | 0/1 | 1/1 | 1/0 | 1 |

Every defined full count was cross-checked against
`lib/python/subcat/op_packet.py`; there were no undefined diagonal terms.
The fixed 16-algebra corpus has 48 raw candidate groups on each side.  On
each side 23 are accepted and 25 are rejected rail-intrinsically; the
rejection reasons include endpoint, projective-wall, and same-orbit incoming
blocks.  There is no foreign ambient suppression in those controls.

For the smallest stored failure, take vertices `0,...,5`,

```text
tau(0)=2, tau(1)=3, tau(2)=4, tau(3)=5,
```

chain arrows

```text
1->0, 2->1, 3->2, 4->3, 5->4,
```

and foreign arrows

```text
1->3, 5->1, 3->5.
```

The long word is `[0,1,2,3,4,5]`.  Both rails supply one intrinsic exit.
On Q, the foreign arrow `1->3` places the natural satellite `1` in the
incoming set of the wall middle and suppresses it.  S has no corresponding
blocker.  Hence the rail values are `1=1` but the actual values are `0!=1`.
The quiver satisfies the full translation identity and Brenner nonemptiness,
but contains an oriented triangle and is outside the exhaustive acyclic
scope.  The independent certificate also gives a mesh-row combination
forcing length at vertex 3 to be zero, so it is not an AR counterexample.

The concurrent note

```text
2026-07-13-0245-codex-ar-q5-self-exit-balance.md
```

claims an AR-scope repair using active cross-isolation.  I did not
independently audit that new proof in this task.  The computations here
support its conclusion on the stated controls but do not prove it.

## 6. Status

1. The 01:53 correction is independently confirmed.
2. No profile asymmetry exists in the exact connected acyclic exhaustive and
   random scopes above.
3. No first failed realizability tier is isolated, because no acyclic
   asymmetric profile was found.
4. The pure finite-TQ q5 equality is refuted; the failure is an ambient
   foreign-orbit fed-set exclusion invisible to parity rails.
5. No general translation-quiver OP theorem, Brenner-H1/H2 OP theorem, or AR
   q5 theorem is inferred from this computation.

## Proposed ledger changes

None without owner instruction.  If recorded, enter only the exact
exhaustive/random profile scopes, the independent confirmation of the 68/0
correction, and the q5 cyclic counterexample/ambient-suppression diagnosis.
Do not record a general acyclic-TQ theorem or infer AR q5 balance from the
finite controls.
