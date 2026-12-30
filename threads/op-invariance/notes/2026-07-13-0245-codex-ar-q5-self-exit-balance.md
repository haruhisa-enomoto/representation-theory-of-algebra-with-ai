Date: 2026-07-13 02:45 JST
Agent: codex
Type: proof

# Diagonal q5 self exits balance in valuation-one representation-finite AR quivers

## 0. Outcome

The pure finite-translation-quiver parity theorem is refuted by
`2026-07-13-0234-codex-q5-self-exit-translation-quiver-counterexample.md`.
Nevertheless its equality clause has a complete AR repair.

**Theorem (AR q5 self-exit balance).**  Let `Gamma` be the valuation-one AR
quiver of a representation-finite artin algebra, and let `O` be a chain
`sigma`-orbit with occurrence word

```text
y_0,...,y_L,             L>=5,
beta_e=(y_(e+1)->y_e),   tau(y_e)=y_(e+2).              (0.1)
```

Thus `y_1` is injective and `y_(L-1)` projective.  With the exact ordered
channel convention of `lib/python/subcat/op_packet.py`, put

```text
x_Q(O)=M5_Q(O,O),             x_S(O)=M5_S(O,O).          (0.2)
```

Then

```text
x_Q(O)=x_S(O).                                             (0.3)
```

More precisely, the parity rails determine a common raw-candidate number
`r(O)`, and

```text
x_Q(O)=r(O)-[y_(L-4)->y_(L-2)],
x_S(O)=r(O)-[y_2->y_4].                                  (0.4)
```

The two ascent indicators in (0.4) agree.  For even `L` this is propagation
inside one `tau`-component.  For odd `L` it is exactly the consequence of
the proved active cross-isolation theorem: an eligible odd orbit incident
with an ascent-active component is a self-loop at that component.

This proves the diagonal self-exit gate left open in
`2026-07-12-2155-codex-packet-parity-refutation-and-ordered-matrix.md` and
`2026-07-12-2224-codex-periodic-d5tau-and-exact-chain-residue.md`.  It does
not prove the full ordered E1 identity, B4 assembly, or corank four.

## 1. The two strict wall triples

At the Q end of (0.1), write

```text
P=y_(L-1),       u=y_(L-2),       b=y_(L-3).             (1.1)
```

Then `P=tau(b)` and `P->u->b`.  This is an admissible strict wall triple.
Indeed, `u` is nonprojective because `tau(u)=y_L`; `u!=P` by loop-freeness.
If the backarrow `b->u` existed, the 2-cycle `u<->b` and Lemma D would force
`u` to be `tau`-fixed, since `tau(b)=P!=b`.  Fixedness and `P->u` would then
give `u->P`, a 2-cycle at the strictly projective `P`.  Lemma X
(`2026-07-12-1940-claude-wall-2cycle-lemma-E0-proved.md`) excludes this.

Here `P` is strictly projective, not projective-injective: it is in the image
of `tau`, namely `P=tau(y_(L-3))`, so it is noninjective.  Dually, the S wall
in the reversed quiver is

```text
(y_1,y_2,y_3),                                           (1.2)
```

and is also strict and admissible.  Thus no endpoint or blocked-wall term is
being silently lost in (0.4), including at `L=5`.

## 2. Parity rails and the common raw count

Put

```text
E_j=y_(2j),             O_j=y_(2j+1).                   (2.1)
```

Each rail is a consecutive `tau`-orbit segment.  The chain arrows are

```text
O_j -> E_j,                 E_j -> O_(j-1).              (2.2)
```

The second family starts at `j=1`.

### 2.1 Even length

Let `L=2m`.  The odd rail

```text
O_0=y_1,...,O_(m-1)=y_(L-1)                             (2.3)
```

runs from the injective wall to the projective wall and is the whole
nonperiodic `tau`-component.  The even rail cannot meet it: an overlap would
put its `m` consecutive `tau`-steps inside the maximal odd path, which has
only `m-1` steps.  Injectivity of the partial map `tau` also prevents a tail
from entering a cycle.

Hence the even rail is either a vertex-simple path segment or a `tau`-cycle.
If it repeats, it is periodic from its first occurrence; write its minimal
period as `p`.  Period one cannot occur in the AR scope.  It would make
`u=E_(m-1)` `tau`-fixed, and `P->u` would again produce the forbidden strict
wall 2-cycle `P<->u`.

At the Q wall, `b=O_(m-2)` has exactly the base same-orbit arrow

```text
b -> E_(m-2).                                            (2.4)
```

The source `u=E_(m-1)` gives the adjacent arrow `u->b`, whose target is
explicitly excluded from the fed set.  If the even rail has period `p>=2`,
its earlier occurrences as a source give precisely

```text
j=m-1-kp,       k>=1,       j>=1,                       (2.5)
```

and hence `floor((m-2)/p)` additional non-base candidates.  Therefore

```text
r(O)=1                         if E is a path,
r(O)=1+floor((m-2)/p)          if E has period p>=2.     (2.6)
```

Reversing the word reverses the same even rail, preserving path/cycle type
and period, so the S wall has the identical raw count.

### 2.2 Odd length

Let `L=2m+1`, so `m>=2`.  The odd rail starts at an injective and the even
rail ends at a projective; both are vertex-simple.  If they do not meet,
each wall has only its base candidate and

```text
r(O)=1.                                                   (2.7)
```

If they meet, they lie in one nonperiodic `tau`-component.  Index it so that

```text
O_j=v_j,                 E_j=v_(c+j),                    (2.8)
```

for a unique `c>=1`; `c=0` would make `beta_0` a loop.  On Q, besides the
base arrow

```text
E_(m-1) -> O_(m-2),                                     (2.9)
```

there is exactly one non-base candidate

```text
O_(m-1)=E_(m-1-c) -> O_(m-2-c)                          (2.10)
```

when `c<=m-2`.  The always-present arrow `O_(m-1)->E_(m-1)` targets the wall
endpoint and is excluded.  When `c=1`, the other occurrence of the source
`E_(m-1)` gives `O_m->E_m`, but `E_m` is projective and is excluded.  There
are no further occurrences because both rails are simple.  Consequently

```text
r(O)=1+[c<=m-2].                                        (2.11)
```

The reversed word has the same offset `c`, now in the reversed component,
so (2.11) is also the S raw count.  This includes every small endpoint:

```text
m=2,c=1:       r=1;
c=1,m>=3:      r=2;
2<=c<=m-2:     r=2;
c>=m-1:        r=1.                                    (2.12)
```

Equations (2.6), (2.7), and (2.11) are statements about decorated orbit
arrows, not bare-vertex multiplicity.  Folds therefore create exactly the
listed occurrences and no hidden identifications.

## 3. Every non-base candidate survives

The Q fed set for the wall `(P,u,b)` is

```text
(N^+(u) union N^+(b))
 minus (Proj union N^-(u) union N^-(b) union {b}).       (3.1)
```

Consider a non-base diagonal candidate `u->s` from (2.5) or (2.10).
The rail indexing shows that `u,s,b` are pairwise distinct, both `u` and
`s` are nonprojective, and neither is `tau`-fixed.

- If `s->u`, then `s<->u` is a 2-cycle with no `tau`-fixed member,
  contradicting Lemma D (ledger row 33).
- If `s->b`, then `u->s->b` together with the chord `u->b` is a transitive
  triangle, excluded by the CBHR no-bypass theorem
  (`2026-07-12-1608-claude-cbhr-triangle-vanishing-simplification.md`).
- If there were also `b->s`, then `u->b->s` together with `u->s` would be
  another forbidden transitive triangle.

Thus `s` is in neither incoming exclusion and its satellite edge is unique.
It is not the endpoint and is not projective, so it survives (3.1).  The
dual argument proves the same assertion for every S non-base candidate.

## 4. The base has exactly one possible suppression

The Q base is

```text
b -> s_Q,             s_Q=y_(L-4),       tau(s_Q)=u.     (4.1)
```

The rail classification, including the exclusion of even period one, makes
`s_Q,u,b` pairwise distinct and makes `s_Q` nonprojective and nonfixed.
The possible fed-set failures are exhaustive:

- `s_Q->b` would be a 2-cycle whose two members are nonfixed
  (`tau(b)=P`, `tau(s_Q)=u`), contrary to Lemma D;
- a second edge `u->s_Q` would make `u->b->s_Q` a transitive triangle with
  chord `u->s_Q`, contrary to CBHR;
- `s_Q->u` is not excluded by either theorem: it is the ascent arrow from
  `s_Q` to `tau(s_Q)`.

Therefore the Q base survives exactly when the last arrow is absent.  In
indicator notation,

```text
x_Q(O)=r(O)-a_Q(O),
a_Q(O)=[y_(L-4)->y_(L-2)].                               (4.2)
```

Applying the same argument in the reversed quiver, its base arrow is
`y_3->y_4`, the reverse of the original `y_4->y_3`, and its sole possible
suppression reverses to

```text
y_2 -> y_4.
```

Hence

```text
x_S(O)=r(O)-a_S(O),
a_S(O)=[y_2->y_4].                                      (4.3)
```

This is the complete audit of the projective, endpoint, two incoming-set,
and uniqueness exclusions in `op_packet.py`.

## 5. The two base indicators agree

### 5.1 Even `L`

For `L=2m`, both arrows in (4.2)--(4.3) are ascents on the even rail:

```text
a_Q=[E_(m-2)->E_(m-1)],       a_S=[E_1->E_2].           (5.1)
```

Ascent activity propagates by `sigma^2`.  Explicitly, if
`z_j->z_(j+1)` and `tau(z_j)=z_(j+1)`, the mesh relation first gives
`z_(j+2)->z_j` and then `z_(j+1)->z_(j+2)`.  The converse is the same
rotation backwards.  All vertices between `E_1` and `E_(m-1)` are present;
this works for both path and periodic rails.  Thus `a_Q=a_S`.

### 5.2 Odd `L`

For `L=2m+1`, the chain defines the eligible directed edge

```text
[tau-component containing E_m=y_(L-1)]
       --->
[tau-component containing O_0=y_1]                     (5.2)
```

of the graph `G_odd` in
`2026-07-13-0207-codex-active-cross-isolation-and-strict-completion.md`.
The indicator `a_Q` says that the target component is ascent-active; by
propagation it is equivalent to activity anywhere on that component.
Similarly, `a_S` says that the source component is ascent-active.

The active cross-isolation theorem states that every eligible odd orbit
incident with an active component is a self-loop at that component.  Hence,
if `a_Q=1`, (5.2) has the same active source and target, so propagation gives
`a_S=1`.  Conversely `a_S=1` gives `a_Q=1`, using the dual half of that
theorem.  Therefore `a_Q=a_S`.

I rechecked the dependency in the exact orientation needed here.  The
outgoing-cross contradiction in the cited proof produces the forced tube
from the last five decorated arrows and uses the three exhaustive positions
of the first injective; the opposite-algebra argument excludes an incoming
cross.  Its independent audit
`2026-07-13-0214-codex-active-cross-isolation-independent-audit.md` checks
the length inequalities and endpoint cases.  Our `L` is odd and at least
five, and (5.2) uses precisely its source/projective-rail and
target/injective-rail convention, so no strengthening is being imported.

Combining Sections 2--5 proves (0.4), `a_Q=a_S`, and hence (0.3).

## 6. Relation to the refuted numerical formula

The correct invariant is the raw rail number minus the common activity
indicator.  In the merged odd case `c=1`, the hook word itself contains both
base-suppressing ascents.  Thus (2.12) gives

```text
m=2,c=1:       x_Q=x_S=0,
m>=3,c=1:      x_Q=x_S=1,                               (6.1)
```

recovering the two proposed special values.  The other proposed values are
the raw numbers `r(O)` and hold whenever the relevant parity component is
not active.  This proof does not replace (0.4) by a rail-only value without
an additional inactivity theorem.

The six-vertex translation-quiver counterexample has `r=1` but
`a_Q=1,a_S=0`; its failure is exactly the activity imbalance that positive
AR length and active cross-isolation remove.

## 7. Exact controls

The permanent verifier

```text
experiments/op-invariance/q5_self_exit_tq_counterexample.py
data/op-invariance/q5_self_exit_tq_counterexample.json
results/op-invariance/q5_self_exit_tq_counterexample.md
```

checks (0.4) directly against `op_packet.py` for all 23 eligible chain
orbits in the 16 fixed AR meshes and both eligible orbits in the genuine
packet counterexample mesh.  All 25 pass.  The nonzero activity control is
the folded lollipop (`L=7,c=1`): `r=2`, both base indicators are one, and
`x_Q=x_S=1`.  The packet word of length ten has an even period-three rail,
`r=2`, both indicators zero, and `x_Q=x_S=2`.

The computation is not used to prove the theorem; it checks handedness,
folds, and the `L=5` endpoints against the canonical implementation.

## Proposed ledger changes

None without owner instruction.  If the owner records this result, add the
AR q5 self-exit theorem (0.3)--(0.4) as `proved/agent`, cite this note and the
control artifacts, mark the pure finite-translation-quiver rail theorem
refuted using the 02:34 note, and remove q5 diagonal self-exit balance from
the remaining corank-four gate list.  Keep the full ordered E1 identity,
B4 replacement assembly, and corank four at their existing status.
