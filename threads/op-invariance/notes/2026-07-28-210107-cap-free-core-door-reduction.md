Date: 2026-07-28T21:01:07+09:00
Agent: Codex
Type: proof
Thread: op-invariance

# Exact cap-free core/door reduction for TQ-OP

## Scope

This note removes the cutoff caveat from claims 36--38.  It proves the core
and all-fail/door reductions for the exact ladder recurrence, including
genuinely nonterminating trajectories, and then records the precise relation
between the three open-problem families and OP.

The finite computations in claims 33--37 are not rerun or enlarged.  Their
recorded cutoffs remain part of their verification scopes, not part of the
mathematical definitions.

## 1. Exact ladder semantics

Let `Gamma=(V,E,tau)` be a finite loop-free multiplicity-free translation
quiver, let `D subseteq V`, and let `x in D`.  On integer vectors indexed by
`D`, put

```text
theta_D(e_v) = sum_(u in D, u -> v) e_u,
tauhat_D(e_v) =
    e_(tau v),  if v in dom(tau), tau(v) in D,
                   and N^-(v) cap D is nonempty,
    0,          otherwise.
```

Define, without a cutoff,

```text
V_0=e_x,       V_1=theta_D(V_0),
V_r=(theta_D(V_(r-1))-tauhat_D(V_(r-2)))_+       (r>=2).
```

The source `x` is grounded when some `V_r` has a positive coordinate at a
projective vertex of `D`.  A genuinely infinite run which never does so is
ungrounded.  The set `D` is deletable when every nonprojective member of `D`
is grounded.

This is the mathematical semantics used below.  An iteration cap is only a
finite computation device.

## 2. Core data

Let

```text
Z  = dom(tau),                    the nonprojective vertices,
w_i = tau(z_i),
CW = Z union tau(Z),
S_i = N^-(z_i)=N^+(w_i).
```

The vertices in `tau(Z)-Z` are the projective feet of the noncyclic
`tau`-chains.  Every vertex outside `CW` is both projective and injective.
For `p outside CW`, define its pattern

```text
T(p)={i : p in S_i}.
```

Vertices with empty pattern are free for the ladder calculation.  For a
deleted set `D`, set

```text
D_cw = D cap CW,
U(D) = union_(p in D-CW) T(p) subseteq Z
```

where a subset of `Z` is identified with its index mask.

The arrows which can affect an ungrounded trajectory are:

- the relevant psi-orbits inside `CW`, equivalently the internal rows seen
  from core vertices; and
- for each external projective `p` of pattern `T`, the paired arrows
  `p -> z_i` and `w_i -> p`, `i in T`.

Arrows among external projectives and a CW orbit which can only be read after
the trajectory has already reached a projective are invisible to
deletability.

## 3. Exact all-fail lemma

Fix the core shape, the relevant internal b-choice, `D_cw subseteq CW`, and a
source `z in D_cw cap Z`.  Run the exact ladder using only `D_cw` and the
internal arrows.  Define:

- `e_z=1` if this core-only run reaches a projective foot in `D_cw`, and
  `e_z=0` otherwise, including death and genuine nontermination;
- `W_z subseteq Z` to be the set of all core vertices carrying positive mass
  at some layer before grounding.  Since `Z` is finite, this union is
  well-defined even for a nonterminating run.

Then the full run on `D` satisfies

```text
z is grounded in D
    iff
e_z=1 or W_z cap U(D) is nonempty.                         (AF)
```

### Proof

Until grounding occurs, every positive coordinate lies in `Z`: a positive
coordinate outside `Z` is projective and is already a grounding event.

An external vertex `p outside CW` cannot receive a tau-subtraction, because
it is outside `tau(Z)`.  If a core vertex `z_i` is active, the next theta
layer has a positive `p`-coordinate exactly when `p in D` and `i in T(p)`.
Thus the first active core vertex whose index lies in `U(D)` grounds the
trajectory one layer later.

It remains to compare the guards.  An external deleted vertex can enlarge
the guard at a core vertex `v` only when it lies in `N^-(v)`.  If the old
vector has positive mass at this `v`, the preceding theta step already
placed uncancellable positive mass at that external projective.  Hence the
run would already have grounded before the enlarged guard could affect a
later subtraction.  Along every ungrounded prefix, the full and core-only
guards therefore agree wherever the subtracted vector is nonzero.

Induction on the layer now gives equality of the full and core-only vectors
on `CW` until the first external hit or core-foot hit.  A first external hit
is exactly `W_z cap U(D) != empty`; a core-foot hit is exactly `e_z=1`.  If
neither occurs, the two runs agree forever on their active core support and
the full run is ungrounded, whether it dies or continues indefinitely.
This proves (AF).

## 4. Door collapse

For an exact core model `M`, define

```text
N_M(U,s)
  = #{D_cw subseteq CW :
        |D_cw|=s and
        every z in D_cw cap Z satisfies
        e_z=1 or W_z cap U != empty}.
```

By (AF), the deletion predicate sees all selected external regions only
through their union `U`.  This proves the all-fail factorization and door
collapse without a cap.

Under reversal, the core vertex corresponding to `z_i` is `w_i`, and

```text
N^-_(Gamma^rev)(w_i)=N^+_Gamma(w_i)=S_i.
```

Thus `CW`, the external regions, and their index patterns are literally the
same on both sides.  The comparison of doors is index-preserving.

## 5. Exact counting equivalence

Fix a core shape.  Then the following are equivalent:

1. every valid finite translation quiver with this core shape satisfies
   TQ-OP;
2. for every relevant internal b-choice, every `U subseteq Z`, and every
   occupancy `s`,

   ```text
   N_M(U,s)=N_(M^rev)(U,s).                                  (Door)
   ```

### Proof of `2 => 1`

For a fixed quiver, group a deleted set by:

- its subset `D_cw`;
- the selected vertices in each external pattern region;
- the selected empty-pattern/free projectives.

The exact all-fail lemma says that deletability depends on the external
choices only through their union door `U`.  Region sizes and free vertices
contribute binomial weights.  These weights are common to `Gamma` and
`Gamma^rev`, because their regions are the same point sets.  Equality (Door)
at every `(U,s)` therefore gives equality of the deleted-size profile, hence
also of the kept-size profile.

### Proof of `1 => 2`

For a fixed b-choice, first take the valid quiver consisting only of `CW`
with the relevant internal arrows.  TQ-OP for it says

```text
N_M(empty,s)=N_(M^rev)(empty,s)                 for every s.
```

For nonempty `U`, adjoin one new projective-injective vertex `p_U` and the
paired arrows

```text
p_U -> z_i,       w_i -> p_U                    (i in U).
```

This is a valid translation quiver with the same core shape.  In deleted size
`k`, subsets avoiding `p_U` contribute the empty-door difference at `k`,
while subsets containing it contribute the `U`-door difference at `k-1`.
The empty-door difference is already zero, so TQ-OP for this one-region
quiver forces the `U`-door difference to vanish at every occupancy.  Hence
(Door) holds.

This also proves constructively that a failing exact door cell yields an
explicit finite translation-quiver counterexample.

## 6. Exact three-problem consolidation

The previous note
`2026-07-28-202409-four-lemma-route.md` proves:

- **decoupling:** without an inter-block b-orbit, exact all-fail trajectories
  factor by `tau`-block and the door counts convolve;
- **chain reflection:** for a single chain, flip composed with reversal maps
  the model to itself and turns the same-door comparison into chain
  flip-invariance;
- **cycle framing:** for a single cycle, reversal becomes reflection of the
  door set.

These arguments never require termination and apply verbatim to the exact
statistics above.  Every b-choice is either uncoupled or contains an
inter-block orbit.  Therefore:

```text
TQ-OP for all valid finite translation quivers
    iff
exact Problem A + exact Problem B + exact Problem C.
```

Here “exact” means the uncapped versions stated in
`../OPEN-PROBLEMS-EXACT.md`.

This is a reduction of universal TQ-OP.  By Theorem L, universal TQ-OP implies
graded OP for representation-finite algebras.  The converse is not asserted:
Problems A--C quantify over abstract valid translation quivers, a larger
class than known Auslander--Reiten quivers.

## 7. Why a universal fixed cap cannot be restored

The issue is not hypothetical.  In the single-chain problem take

```text
L=1301,       B={1},       D={0,2,4,...,1300},       j=1300.
```

Only the arrows `p -> p+2` remain internal to `D`, and no tau-guard fires.
Thus

```text
V_r=e_(1300-2r),        0<=r<=650.
```

The source grounds at step 650, so a 600-step engine gives the wrong answer.
The exact theorem above avoids any need for a universal cutoff.

## Evidence status

- Exact core confinement, all-fail formula, door collapse, and counting
  equivalence: `proved/agent` in this note.
- Decoupling and chain reflection: `proved/agent`, with proof provenance
  retained from `2026-07-28-202409-four-lemma-route.md`.
- Previously recorded bounded core, chain, and cycle sweeps:
  `verified-computationally` at their exact stated scopes.
- Problems A, B, and C: `open`.

## Canonical implications

Claims 36 and 37 no longer need a cap-consistency proviso for their structural
reductions.  Claim 38's three-problem consolidation is unconditional for
TQ-OP when the problems use exact uncapped semantics.  The current standalone
handoff is `../OPEN-PROBLEMS-EXACT.md`; the older `../OPEN-PROBLEMS.md` remains
the audited pre-repair artifact.
