Date: 2026-07-16T17:12:52+09:00
Agent: codex
Type: theory
Campaign: representation-directed-op-invariance
Strand: occurrence-wave transport
Related strands: Boolean-Koszul layers, hammock-current, coordinate-resolutions

# The D4 second wave contains an explicit wall-labelled Boolean square, and the top debt maps to it

## 1. Outcome

The two `D4` wall slots of claims 102--103 are now realized by actual masks in
the second-wave virtual closure-state family.  They form a two-channel Boolean
square: the channel choice is the old arm `P_0` or `P_2`, and the two Boolean
directions are exactly `P_1` and the distinguished hammock anchor `5`.

At the top bidegree, the first-wave debt also has a completely explicit
three-state complex.  Its fixed state omits `I_1`; its moving pair omits `I_0`
or `I_2`.  Translation along the two occurrence chains sends the resulting
sign quotient to the anti-diagonal in the two target arm states.  Thus the top
component of the desired occurrence transport is constructed at the virtual
state-complex level, not only in the representation ring.

The three lower debt degrees still arise after nontrivial virtual cancellations;
their compatible source complexes and the full filtered map remain open.

## 2. The explicit target square

Let `Omega={0,...,11}`.  The arm involution exchanges

```text
(6,10,2) <-> (7,11,3),
```

and fixes the remaining labels.  Let `epsilon_x,epsilon_z in {0,1}`.  Define

```text
T_0(epsilon_x,epsilon_z)
 = Omega - {7}
         - ({4} if epsilon_x=0)
         - ({5} if epsilon_z=0),

T_2(epsilon_x,epsilon_z)
 = Omega - {6}
         - ({4} if epsilon_x=0)
         - ({5} if epsilon_z=0).                       (2.1)
```

Thus `T_0` selects the old arm `6=P_0` and omits the opposite arm `7=P_2`,
while `T_2` does the reverse.  Exact enumeration gives coefficient `+1` for
all eight masks in the embedded second-wave virtual family.  Their decimal
masks are

```text
current bidegree   T_0    T_2
(4,4)              3919   3983
(5,4)              3935   3999
(4,5)              3951   4015
(5,5)              3967   4031.                       (2.2)
```

Toggling vertex `4=P_1` raises old degree; toggling vertex `5` raises hammock
degree.  Hence (2.1) is literally a based `C_2`-equivariant Boolean square with
Hilbert series

```text
2 x^4 z^4(1+x)(1+z)=2N.                               (2.3)
```

This proves that the reserved target `N tensor Z{I_0,I_2}` is not merely an
abstract positive-polynomial summand: at virtual-current level it has a
specific state basis.  The labels `I_0,I_2` come from the occurrence chains

```text
6=P_0 ->tau 10 ->tau 2=I_0,
7=P_2 ->tau 11 ->tau 3=I_2.
```

## 3. The top source complex

At current bidegree `(5,5)`, the first-wave virtual tail has exactly the
following uncancelled orbit data:

```text
F  = Omega-{9=I_1},       coefficient +1, fixed;
E_0= Omega-{3=I_2},       coefficient -1;
E_2= Omega-{2=I_0},       coefficient -1,              (3.1)
```

where `E_0,E_2` are interchanged by the arm involution.  In decimal these are
`3583`, `4087`, and `4091`.

Therefore the top virtual tail is represented by the two-term equivariant
complex

```text
Z{F} --(1,1)--> Z{E_0,E_2}.                            (3.2)
```

Its Euler class is `T-P=-Sign`, and its cokernel is the sign debt lattice.
This is the state-level form of the coordinate-resolution wall row:
the central omission `I_1` maps to the two end-wall omissions `I_0,I_2`.

The top target square consists of

```text
T_0(1,1)=Omega-{7=P_2},
T_2(1,1)=Omega-{6=P_0}.                                (3.3)
```

Following the occurrence chains sends the state selecting `I_0` and omitting
`I_2` to the state selecting `P_0` and omitting `P_2`, and similarly on the
other arm.  Consequently the induced map on the sign cokernel is

```text
[E_0]-[E_2] |-> [T_0(1,1)]-[T_2(1,1)],                (3.4)
```

the anti-diagonal component required by
`2026-07-16-170331-codex-d4-debt-arm-action-and-koszul-sign-correction.md`.
It is integral and arm-equivariant.

## 4. Exact remaining obstruction

The target side of all four debt bidegrees is now a single explicit Boolean
square.  The top source and top map are also explicit.  The lower first-wave
tails, however, are virtual sums involving several fixed states and cancelling
moving orbits.  Their representation classes reduce to one trivial lattice in
each degree, but no compatible three-cell Boolean source square has yet been
extracted from those cancellations.

Thus the next D4 problem is finite and structural:

> Construct simultaneous equivariant cancellations in the lower three
> first-wave tails so that their trivial cokernels, together with the top sign
> cokernel (3.2), form one Boolean/Koszul square; then map that square to (2.1)
> by diagonals below and the anti-diagonal (3.4) on top.

Even success on this control would still require an occurrence-local universal
construction, but it is the correct mechanism test and involves no census by
`|ind A|`.

## 5. Reproducibility and status

- verifier: `experiments/op-invariance/source_hammock_bigraded_current.py`;
- data: `data/op-invariance/source_hammock_bigraded_current.json`, key
  `controls/inward_D4_source_deletion/first_wave_arm_action`;
- complementary occurrence verifier:
  `experiments/op-invariance/d4_occurrence_ladder_diagonal.py`;
- command:
  `uv run python experiments/op-invariance/source_hammock_bigraded_current.py`.

Status:

- `verified-computationally`: all eight target masks and their `+1`
  coefficients, the four bidegrees, the source masks (3.1), and the virtual
  orbit coefficients;
- `proved/agent`: the equivariant Boolean-square interpretation, the top sign
  complex (3.2), and the occurrence-chain map (3.4);
- `open`: compatible cancellation/source complexes in the lower three
  bidegrees and a filtered chain map of the actual gate complexes.

## Proposed ledger changes

1. Refine claim 103 by recording the explicit second-wave wall square (2.1)
   and the constructed top sign transport (3.4).
2. Replace the vague D4 target “find the wall summand” by the precise remaining
   task: extract a compatible lower source square from the three virtual tail
   cancellations and map it to the already explicit target square.
3. Continue to distinguish virtual-current state complexes from functorial
   filtered subcomplexes of the actual Q/S gate construction.
