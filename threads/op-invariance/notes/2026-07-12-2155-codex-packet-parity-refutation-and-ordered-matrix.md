Date: 2026-07-12 21:55 JST
Agent: codex
Type: counterexample

# Formula (2) is false; the exact repair is a self-exit coordinate, and the ordered E1 tensor retains the periodic B4 feeders

This attacks the packet gate in
`2026-07-12-2050-codex-paused-corank4-handoff.md`.  It starts from Codex
Lemmas G/DR and does not use the later Claude timestamps as proof input.
The verdict is a critical correction:

```text
packet = # foreign crossing DR components
         + (1/2)# self crossing DR components                 (2)
```

is **false on a genuine representation-finite AR quiver**.  The parity
pairing of self components is correct, but a parity pair need not have
weight one.  The missing integer is the number of admissible self exits at
the projective/injective wall.

## 1. Genuine AR counterexample to (2)

Over `GF(2)`, take the gentle algebra

```text
3 -a1-> 2,   3 -a2-> 4 -a3-> 1,   4 -a4-> 3,
a2 a4 = a4 a1 = 0.                                      (CE)
```

This is old census case `general_m4_00018`, used only as a hostile test.
The field-independent no-band string certificate gives exactly 16
indecomposables.  QPA reconstructs the full AR mesh.  A chain sigma-orbit
has occurrence word

```text
[8,5,12,9,15,14,8,11,12,2,15]                         (3)
```

and length `L=10`.  Its even strand contains the period-three tau-cycle
`8 ->tau 12 ->tau 15 ->tau 8`; the odd strand runs between the walls.
Thus this is precisely a repeated/folded strand which the proposed lemma
was required to handle.

The exact simplified packet values are

```text
Q packet = 4,       S packet = 4,
foreign crossing components = 1,
self crossing components = 4.
```

Formula (2) gives `1+4/2=3`, not `4`.  This is a refutation in the target
AR scope, not merely a synthetic warning.

Paired permanent artifacts:

- verifier: `experiments/op-invariance/corank4_packet_parity_counterexample.py`;
- certificate: `data/op-invariance/corank4_packet_parity_counterexample.json`;
- summary: `results/op-invariance/corank4_packet_parity_counterexample.md`.

Command:

```text
bash tools/uv-run python \
  experiments/op-invariance/corank4_packet_parity_counterexample.py
```

The verifier also records the entire mesh, every DR count, all signed E1
terms, all sigma-arrow orbits, and both ordered-pair matrices.

## 2. What remains true: canonical parity pairing

Let a chain orbit have

```text
beta_f=(y_{f+1}->y_f),  f=0,...,L-1,
tau(y_e)=y_{e+2}.
```

A self decorated visit is exactly a pair

```text
(f,e),       0<=f<=L-1, 0<=e<=L,       y_f=y_e.       (4)
```

Lemma DR sends `(f,e)` to `(f+2,e+2)`.  Hence a component has constant

```text
delta=f-e,       epsilon=e mod 2.                        (5)
```

There is a canonical fixed-point-free involution on the self components
crossing the two packet cuts:

1. If `delta != 0`, transpose `(f,e)` to `(e,f)`.  It exchanges the
   component `(delta,epsilon)` with `(-delta,epsilon+delta mod 2)`.
   The terminal occurrence `e=L` causes no ambiguity: any crossing
   component contains a pair with `e<=L-4`, and that pair already
   determines the transposed component.
2. If `delta=0`, transpose fixes the diagonal, so pair its even and odd
   DR components by the one-step shift `(f,e) -> (f+1,e+1)`.

Transposition preserves crossing.  Indeed, an interval calculation using
`0<=f<=L-1`, `0<=e<=L` shows that the only possible failures are

```text
delta=L-3 with e even,       or delta=L-4 with e odd,
```

and their negatives.  They respectively force

```text
y_2=y_{L-1},                 or y_3=y_{L-1}.
```

But `y_2,y_3` are nonprojective for `L>=5`, whereas `y_{L-1}` is the
terminal projective.  Thus both are impossible.  This proves the parity
pairing for arbitrary repeated words, including merged strands and
periodic strands.  It does not use vertex-simplicity.

There is also a canonical bijection

```text
{self crossing pairs}
   <-> {diagonal ordered-pair q6 terms}.                 (6)
```

For each pair, exactly one component reaches the projective satellite
arrow `beta_{L-2}`.  Its visit is `(L-2,e)` with `2<=e<=L-2`, hence is
the q6 term whose projective satellite is `y_{L-1}`.  Conversely every
such q6 term lies in a crossing component.  The other component cannot
reach `beta_{L-1}` at an interior occurrence, since its head is the
projective `y_{L-1}`.  Therefore

```text
q6_diag(O,O) = (1/2)#self-crossing-components.           (7)
```

This is the precise proved content behind the observed factor `1/2`.

## 3. The missing unit: diagonal q5 self exits

Define the signed ordered-pair E1 matrix intrinsically.  For an admissible
mesh triple

```text
h=(a,u,b),       a=tau(b),       a->u->b,
```

allocate the hook to the sigma-orbit of `a->u`.  Allocate its satellite
arrow to a second sigma-orbit, with four channels:

```text
q2: -1 for s->u,  s in P cap N^-(u),     wall a in P;
q3: -1 for s->b,  s in P cap N^-(b),     wall a in P;
q5: +1 for the unique u->s or b->s in the wall fed set;
q6: +1 for s->a,  s in P cap N^-(a),     interior a notin P.
```

Write these nonnegative channel matrices as `M2,M3,M5,M6` and

```text
E_Q = -M2-M3+M5+M6.                                    (8)
```

On the S side compute the same data in the reversed quiver and transpose
every arrow back into the original sigma-orbit space.  The reusable exact
implementation is `lib/python/subcat/op_packet.py`; its local regression is
`lib/python/tests/test_op_packet.py`.

For a chain orbit `O`, the diagonal has

```text
M2_Q(O,O)=1,       M3_Q(O,O)=0,
M6_Q(O,O)=(1/2)#self crossings.                         (9)
```

The first term is the terminal wall arrow itself; a diagonal q3 term would
identify the terminal projective head with an earlier nonprojective head;
and (7) gives the last equality.  Put

```text
x_Q(O):=M5_Q(O,O) = # admissible self exits at the Q wall.
```

Then the exact diagonal formula is

```text
E_Q(O,O)=(1/2)#self crossings + x_Q(O)-1,               (10)
```

and dually for S.  Formula (2) silently assumed `x_Q=x_S=1`.

For the counterexample (3),

```text
#self crossings=4,       x_Q=x_S=2,
E_Q(O,O)=E_S(O,O)=2+2-1=3.
```

There is one foreign ordered entry of value `1`, so the row sum is the
correct packet `3+1=4`.  This identifies the **minimal missing coordinate**:
the self-exit excess `x-1`.  It is not a new guessed statistic; it is
already the diagonal q5 channel of the signed E1 tensor.

The corrected crossing expression is therefore

```text
packet_Q(O)
 = #foreign crossings + (1/2)#self crossings + x_Q(O)-1,
packet_S(O)
 = #foreign crossings + (1/2)#self crossings + x_S(O)-1.  (11)
```

The remaining self/fold theorem is `x_Q(O)=x_S(O)`, not `x_Q=x_S=1`.
The counterexample supports the equality (`2=2`) while refuting the
constant value.

## 4. Exact short wall table `L=2,3,4`

Let `M_d=(y_{d+2},y_{d+1},y_d)`.  Denote an interior q6 contribution by
`I_d` and a wall contribution `-q2-q3+q5` by `H_d`.  On S use `I_d^*,H_d^*`
after transposing its arrows into the original orbit space.  In the AR
scope, Lemmas X/NF remove the strict-wall 2-cycle and tau-fixed-head
degeneracies.  The resulting exact small-length table is

| `L` | Q-side signed E1 row | S-side signed E1 row | wall fact |
|---:|---|---|---|
| 2 | `0` | `0` | `y_1` is both projective and injective, so the sole mesh is blocked on both sides |
| 3 | `H_0` | `H_1^*` | the Q wall mesh and S wall mesh are the two consecutive end meshes |
| 4 | `I_0+H_1` | `H_1^*+I_2^*` | one interior mesh is attached to each side of the common wall position |

For every `L>=3`, the raw marked-incidence packet is the displayed signed
row plus the common base `|P|=|I|`; for `L=2` it is zero.  On the diagonal
self pair the table evaluates to

```text
L=2: 0,
L=3: -1              (only the wall q2 term),
L=4: +1              (q6 at M0, -q2+q5 at M1),          (12)
```

with the mirrored values on S.  This is the short wall table omitted from
the prior assembly.  It is an AR-scoped position identity, not a bounded
battery claim; without Lemma NF an abstract `L=4` mesh can have a fixed
repeated head and a different diagonal value.

## 5. W4 and B4 as linear functionals of the augmented tensor

Lemma V kills `q4,q7,q8,q9`, so the monomial reduction is exactly

```text
W4tot_Q = |P| q0_Q + sum_{O,O'} E_Q(O,O'),              (13)
```

and similarly on S.  Theorem E0 already controls `q0`; hence W4 balance is
the total signed linear functional of the ordered channel tensor.  A
stronger entrywise identity `E_Q(O,O')=E_S(O,O')` survives every genuine
test run so far, including (CE), but is **not proved** and is not claimed.
Synthetic seed `93078` has unequal entries and packet rows, so an eventual
proof must use AR realizability.

The B4 correction needs one additional mark, not an exclusion lemma.  Let

```text
D5tau_Q(O,O')
```

count q5 terms at a strict wall mesh `(P,u,b)` whose fed satellite is
`s=tau(u)` and whose satellite arrow is `u->tau(u)`, allocated to `(O,O')`.
For a B4-eligible wall position `u notin I`, applying `sigma^{-2}` shows

```text
u->tau(u)  <=>  tau^{-1}(u)->u.                         (14)
```

The q5 exclusions are vacuous on this marked term by Lemma X, Lemma D and
CBHR.  Thus `D5tau` is exactly the descent-event count.  The other proposed
correction `P->tau(u)` would make the terminal arrow `tau(u)->P` into a
strict-wall 2-cycle, so Lemma X makes the `ptau` count zero in AR scope.
Consequently

```text
B4_Q = #{chain sigma-orbits of length >=4} - sum D5tau_Q,
B4_S = #{chain sigma-orbits of length >=4} - sum D5tau_S. (15)
```

This is a fixed linear functional of the augmented tensor

```text
(M2,M3,M5,M6; D5tau; chain-orbit lengths).
```

It handles multiple feeders with multiplicity: each actual feeder arrow is
a separate decorated term, even when bare vertices or strands fold.

## 6. Genuine periodic-feeder stress test and synthetic seed 93078

The separate genuine X''' counterexample
`general_m4_00197` was re-verified from
`data/op-invariance/x3_spiral_feeder_counterexample.json`.  Its Q descent
event consists of

```text
feeder arrow 2->12       in chain sigma-orbit 4,
descent arrow 8->12      in cyclic sigma-orbit 3.
```

On S, after transposing back to the original coordinates, the two arrows
are

```text
12->5                   in orbit 4,
12->15                  in orbit 3.
```

Thus both sides land in the same ordered pair `(4,3)`.  More precisely,

```text
E_Q(4,3)=E_S(4,3)=1       (q5 channel),
E_Q(3,4)=E_S(3,4)=1       (q6 channel),
E_Q(4,4)=E_S(4,4)=0,
E_Q(3,3)=E_S(3,3)=0.
```

This explains why the periodic external feeder survives while X''' fails:
it is an off-diagonal ordered-orbit intersection, not an illegal second
feeder.  It supports the `D5tau` pivot but is only one genuine stress test,
not a proof of its reversal balance.

Synthetic seed `93078` has packet rows `4/5` and `5/4`; its ordered matrix
has four off-diagonal mismatches.  Exact mesh equations force the length of
vertex 5 to be zero: the mesh rows at vertices `0,2,8` sum to `-ell(5)=0`.
Hence no positive AR length exists.  The diagonal self entries nevertheless
agree.  This cleanly separates the role of AR realizability from the
pure transpose/parity pairing.

## 7. Correct remaining gates

1. Formula (2) and the claimed weight-one self/fold lemma are refuted.
2. The parity involution and the bijection (7) are proved.
3. The W packet gate is now the ordered E1 identity, or more minimally the
   self-exit balance `x_Q=x_S` plus the external DR flux rows.
4. The B4 gate is the aggregate `D5tau_Q=D5tau_S`; X''' cannot be used.
5. A final corank-four assembly remains open even if R10 passes.

## Proposed ledger changes

None without owner instruction.  If the owner records this progress:
mark formula (2) / the weight-one self-fold lemma `refuted`; retain the
parity pairing and (7) as `proved/agent`; replace the packet gate by the
ordered E1/self-exit balance; and replace X''' by the tau-marked descent
functional (15), whose reversal balance remains open.
