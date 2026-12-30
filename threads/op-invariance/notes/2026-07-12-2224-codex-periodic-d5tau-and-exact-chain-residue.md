Date: 2026-07-12 22:24 JST
Agent: codex
Type: proof

# Periodic D5tau feeders balance componentwise; the nonperiodic residue is an exact four-row completion table

This is the final packet-gate handoff from the Codex branch of the ultra OP
campaign.  It uses the intrinsic ordered-arrow coordinates and notation of
`2026-07-12-2155-codex-packet-parity-refutation-and-ordered-matrix.md`.
It does **not** prove the full ordered E1 identity, B4 balance, or corank four.

## 1. Durable correction already certified

The proposed self/fold formula

```text
packet = # foreign crossing DR components
         + (1/2)# self crossing DR components
```

is false in the AR quiver of the representation-finite gentle algebra

```text
3 -a1-> 2,   3 -a2-> 4 -a3-> 1,   4 -a4-> 3,
a2 a4 = a4 a1 = 0.
```

On the chain occurrence word

```text
[8,5,12,9,15,14,8,11,12,2,15]
```

the Q and S packets are both `4`, while the proposed right side is `3`.
The field-independent no-band string certificate has 16 indecomposables;
the full `GF(2)` AR certificate and a self-checking verifier are:

- `data/op-invariance/corank4_packet_parity_counterexample.json`;
- `experiments/op-invariance/corank4_packet_parity_counterexample.py`;
- `results/op-invariance/corank4_packet_parity_counterexample.md`.

The exact repair is

```text
packet_Q(O) = foreign crossings + self crossings/2 + x_Q(O)-1,
packet_S(O) = foreign crossings + self crossings/2 + x_S(O)-1,
```

where `x=M5(O,O)` is the diagonal q5 self-exit count.  The parity
involution and `M6(O,O)=self crossings/2` are proved in the preceding note.
The remaining diagonal assertion is `x_Q=x_S`, not `x=1`.

The signed ordered E1 tensor

```text
E=-M2-M3+M5+M6
```

retains this correction and also the multiplicity of distinct descent
feeders.  Its Q and S matrices agree on the certified counterexample and on
the separate genuine periodic-feeder witness `general_m4_00197`; this is an
observation, not a theorem.

For calibration only, an ephemeral hostile scan recomputed all 275 existing
`status=done` rows of the gentle census.  It found entrywise Q/S equality for
both `E` and the ordered `D5tau` matrix, while the false formula above failed
in 38 rows.  This scan lives only in `.research-scratch`, has no paired
data/result artifacts, and is deliberately **not recorded as a computational
claim**.  In particular it supplies no proof status and should not be cited as
an exhaustive theorem check.

## 2. Coordinates for the descent mark

Work in a valuation-one AR quiver (for example over an algebraically closed
field).  Let `O` be a chain sigma-orbit of length `L>=4`, with occurrence
word

```text
beta_e=(y_{e+1}->y_e),       e=0,...,L-1,
tau(y_e)=y_{e+2}.
```

Thus `y_1` is the injective end and `y_{L-1}` the projective end.  The two
raw B4 wall positions are dual to one another.  At the Q wall put

```text
P=y_{L-1},       u=y_{L-2}.
```

The marked descent event is equivalently either arrow

```text
d_Q=(tau^-1 u -> u)=(y_{L-4}->y_{L-2}),
q_Q=(u -> tau u)=(y_{L-2}->y_L)=sigma^2(d_Q).       (1)
```

After reversing the S-side arrows back into the original orbit space, its
dual q5 satellite arrow and descent coordinate are

```text
q_S=(y_0->y_2),
d_S=(y_2->y_4)=sigma^2(q_S).                         (2)
```

Lemma X and the standard no-backarrow/sectionality exclusions make the q5
side conditions vacuous on this tau-marked arrow.  Hence (1) and (2) really
are the `D5tau` events, not merely necessary arrow tests.  The already proved
raw orbit-position count ensures that both strict wall positions exist for
every such chain orbit.

## 3. Periodic-satellite theorem

**Theorem PD (periodic D5tau component balance).**  Fix a chain sigma-orbit
`O` as above and a cyclic sigma-orbit `C`.  Count decorated arrows, so folds
or repeated vertices do not identify incidences.  Then

```text
D5tau_Q(O,C)=D5tau_S(O,C).                            (3)
```

More precisely, an event with satellite orbit `C` forces `L` even, and the
Q and S marked arrows belong to the same Lemma-DR component.  Thus (3)
preserves the ordered pair `(O,C)` and every actual feeder multiplicity.

**Proof.**  Suppose first that the Q event exists.  Regard the q5 arrow
`q_Q` in (1) as the decorated visit `(q_Q,L)` to `O`.  On a cyclic
sigma-orbit, every positive and negative power of `sigma^2` is defined.
Lemma DR therefore propagates it backwards by

```text
(v->y_e,e) |-> (tau^-1 v->y_{e-2},e-2).              (4)
```

If `L=2m+1` were odd, applying (4) `m` times would produce

```text
(tau^-1 y_1 -> y_1,1).
```

This is impossible: `y_1` is injective, hence is not in the image of
Auslander--Reiten translation.  Therefore `L=2m` is even.  Applying (4)
`m-1` times now gives

```text
(y_0->y_2,2)=(q_S,2).
```

This is exactly the S-side marked q5 arrow in (2), in the same decorated
component and the same satellite orbit `C`.  Reversing the argument starts
from an S event and gives the Q event.  The construction never forgets the
hook orbit, satellite orbit, or decorated arrow, so it is a multiplicity-
preserving bijection.  This proves (3).  The same odd-length contradiction
on the reversed quiver also shows directly that no S event with cyclic
satellite orbit occurs when `L` is odd.  ∎

The genuine witness `general_m4_00197` is the smallest hostile illustration:
the feeder orbit is the length-four chain orbit `4`, the descent/ascent
spiral is cyclic orbit `3`, and both sides contribute one to ordered entry
`(4,3)`.  Lemma X''' is false there, but Theorem PD explains why the periodic
feeder still balances.

## 4. Exact nonperiodic chain-to-chain residue

It remains to treat the case that the satellite orbit `C` is a chain.  Write

```text
gamma_f=(x_{f+1}->x_f),       f=0,...,M-1.
```

For every decorated occurrence `q_Q=gamma_f`, its DR component in the
rectangle of occurrence indices is

```text
(gamma_f,L), (gamma_{f-2},L-2), ... .                 (5)
```

Similarly, if `q_S=gamma_g`, its forward component is

```text
(gamma_g,2), (gamma_{g+2},4), ... .                   (6)
```

Equations (5)--(6) give the complete boundary table below.  `T` means the
same component reaches both marked cuts.  `A_r` is a Q event clipped first
at the lower `C`-wall arrow `gamma_r`, and `B_r` is an S event clipped first
at the upper `C`-wall arrow shown.

| row | exact index condition | Q mark | S mark | endpoint |
|---|---|---:|---:|---|
| `T` | `L` even and `f>=L-2` (equivalently `g+L-2<=M-1`) | 1 | 1 | the component contains both `(q_Q,L)` and `(q_S,2)` |
| `A_0` | Q event, and (5) stops at `gamma_0` before occurrence `2` | 1 | 0 | lower even `C` wall |
| `A_1` | Q event, and (5) stops at `gamma_1` before occurrence `2` | 1 | 0 | lower odd `C` wall |
| `B_0` | S event, and (6) stops at `gamma_{M-2}` before occurrence `L` | 0 | 1 | upper penultimate `C` wall |
| `B_1` | S event, and (6) stops at `gamma_{M-1}` before occurrence `L` | 0 | 1 | upper terminal `C` wall |

For even `L`, every non-through event lands in exactly one of the four
clipped rows.  For odd `L`, `T` is empty: continued propagation of a Q event
would require `tau^-1 y_1`, and continued propagation of an S event in the
dual would require the corresponding translate beyond its injective end.
Thus it too lands in a clipped row.  Folds cause no extra rows because the
coordinates are decorated occurrences, not bare vertices.

Reversal sends the two lower wall arrows to the two upper wall arrows in
the crossed order

```text
gamma_0 <-> gamma_{M-1},       gamma_1 <-> gamma_{M-2}.
```

Consequently the entire nonperiodic B4 burden is precisely the strict-
completion table

```text
#A_0 = #B_1,       #A_1 = #B_0,                       (7)
```

either for each ordered pair after its canonical reversal, or only after
summation if one seeks scalar B4 balance.  The through row already cancels.
Lemma AO proves that an aligned alternative ascent branch cannot die at the
injective wall and supplies its forced overhang.  What has **not** yet been
proved is that every clipped `A_r/B_r` component has exactly that AO
completion with no additional collision, and hence that (7) follows.
This is the exact remaining nonperiodic chain-to-chain gate; calling it a
generic “spiral end pairing” would conceal the two parity rows and would not
be a proof.

## 5. Status after this note

1. The old weight-one self/fold formula is refuted by a genuine certified AR
   example.
2. Self-component parity pairing and its q6 half-count survive; the missing
   coordinate is the q5 self-exit excess.
3. Periodic `D5tau` feeders balance componentwise by Theorem PD, including
   multiple external feeders and folded occurrences.
4. Ordered E1 equality, self-exit balance, and the nonperiodic completion
   identities (7) remain open.  Therefore W4/B4 balance and corank four are
   not claimed.

## Proposed ledger changes

None without owner instruction.  If this work is later recorded, cite the
counterexample artifacts for the refutation, record Theorem PD only as
`proved/agent`, and leave the ordered packet identity, the two completion
rows (7), B4 balance, and corank four open.
