Date: 2026-07-15T09:39:25+09:00
Agent: codex
Type: theory
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: lethal-configurations, exact-euler-characteristics, signed-morse-matching, translation-quiver-realizability

# Terminal wall charge: residual-coordinate cancellation and an exact obstruction to the pointwise first-toggle rule

## 0. Outcome

Write `T_wall(Gamma)` for the packets `C` which

```text
zone(C)=V,
C meets the projective wall P,
every sink SCC of Gamma[C] contains a dead vertex,
no nonsink SCC contains a dead vertex.                         (0.1)
```

By the independently reproved sink-SCC theorem, if `s(C)` is the number of
sink SCCs, the terminal wall charge is

```text
chi_wall(Gamma)=sum_(C in T_wall(Gamma))(-1)^(|C|+s(C)).        (0.2)
```

There is a universal, order-relative residual-coordinate sign matching on
this family.  At a coordinate, pair every two still-unmatched packets which
differ only there, remain in `T_wall`, and have the same `s` parity.  Each
pair preserves full zone, wall contact, and SCC admissibility by its exact
legality test and reverses the sign in (0.2).  The matching is acyclic in the
sign-compatible toggle graph by the standard lexicographic Boolean argument.
For scalar cancellation, disjoint sign-reversing pairs are already enough;
full induced-Hasse acyclicity is not needed.

This construction is canonical after a total coordinate order has been
fixed, but it is not yet a universal cancellation theorem: the unmatched
critical charge still has to be controlled.  Nor is the stored labelled
order an intrinsic automorphism-equivariant order on an AR quiver.

The exact seven-control battery gives a sharper boundary.

1. Projective-first residual matching reproduces exactly the four inward-`A3`
   pairs at vertex `3`.
2. Projective coordinates alone leave two critical packets on the reversed
   lollipop and four on each side of the two-cycle Nakayama control.  The
   existing wall-free reversal theorem does not uniformly pair them.
3. Continuing projective-first matching along all tau characteristics cancels
   every remaining wall term on all fourteen displayed shores.  This is
   verified computation, not a universal perfect-matching theorem.
4. The stricter pointwise rule “at each packet toggle its first legal vertex
   along a raw tau-characteristic order” is false.  The exact
   loop-with-two-exits algebra contains a minimal four-spectator family in
   which a later vertex changes the full ladder-death set and hence destroys
   the legality of an earlier toggle.  The pointwise map is not an involution.

Thus the robust stagewise matching survives, while an unqualified pointwise
first-toggle theorem is refuted.  Universal vanishing or reversal invariance
of the residual critical charge, scalar OP at `q=-1`, weak OP, and graded OP
remain open.

## 1. The residual-coordinate sign-matching lemma

The following statement is purely finite signed-set combinatorics once the
terminal family and `s` have been computed.

### Theorem 1.1 (ordered residual-coordinate matching)

Let `F` be a finite family of subsets of a finite ordered ground set

```text
v_1 < ... < v_n,
```

and let `epsilon:F->{+1,-1}` have the form

```text
epsilon(C)=(-1)^(|C|+sigma(C)),                              (1.1)
```

where `sigma(C)` is integer-valued.  Put `R_0=F`.  At stage `i`, simultaneously
match every pair

```text
C, C union {v_i} in R_(i-1),      v_i notin C,              (1.2)
```

for which

```text
sigma(C)=sigma(C union {v_i}) mod 2,                         (1.3)
```

and remove all endpoints to obtain `R_i`.  Then:

1. the selected pairs form an involutive matching;
2. every pair is sign-reversing;
3. in the Boolean cover graph restricted to edges satisfying (1.3), reverse
   the matched edges and direct every other edge upward; this directed graph
   is acyclic;
4. the original signed sum equals the signed sum over the critical residue
   `R_n`.

### Proof

At a fixed coordinate, a set has at most one partner, so the simultaneous
pairs are disjoint.  Removing their endpoints makes pairs from different
stages disjoint as well.  Toggling one vertex changes `|C|` by one, while
(1.3) preserves the other parity, proving sign reversal and the signed-sum
identity.

For acyclicity, split `F` into the two parity fibers of `sigma`.  The matching
acts independently on them.  Suppose a directed cycle existed in one fiber.
Every downward edge is matched.  Two downward edges cannot be consecutive,
because a matching has disjoint endpoints.  Rank returns to its starting
value, so the number of upward and downward Boolean covers is equal; hence the
cycle alternates between unmatched upward and matched downward edges.

Choose the least matching stage `i` appearing on the cycle.  No upward edge
of the cycle can have coordinate index below `i`: its two endpoints survive
until stages at least `i`, so at that earlier coordinate the algorithm would
have matched them.  But a matched `v_i` edge decreases the `v_i` bit, so some
upward edge must restore that bit.  Its endpoints also both survive to stage
`i`; the algorithm would therefore have matched that unique `v_i` pair,
contrary to the edge being upward and unmatched.  This proves acyclicity.
QED

Apply the theorem with

```text
F=T_wall(Gamma),       sigma(C)=s(C).                        (1.4)
```

Membership of both endpoints in `F` is the exact preservation certificate:
both have full zone and wall contact, and both satisfy the complete sink-SCC
condition (0.1).  Condition (1.3) preserves the SCC sign.  Notice what is not
claimed: the dead set or the actual SCC partition need not be unchanged.  The
two-cycle Nakayama pairs below change their dead sets, and many raw
loop-with-two-exits toggles change the full hammock data.

The theorem proves a canonical reduction relative to an order, not that the
critical residue vanishes or reverses.  A critical packet is characterized
algorithmically: at every stage its sign-compatible toggle either is not a
terminal wall packet or its partner has already been consumed at an earlier
stage.  Converting this into an order-free AR description is the remaining
mathematical content.

The legal-toggle graph in Theorem 1.1 is the graph relevant to the signed
cancellation.  Adding opposite-`s`-parity Boolean covers can in general create
directed cycles for an arbitrary signed family.  Since scalar cancellation
uses only the disjoint pairs, no full induced-Hasse theorem is required here.
The fixed controls below nevertheless pass a direct full-Hasse cycle check.

## 2. A structural projective toggle and the inward-A3 pairs

The exact membership test in Theorem 1.1 is essential because reachability
does not control factor-ladder death.  One useful sufficient case explains
the inward-`A3` matching.

Let `p in C cap P`.  Suppose:

1. `p` is a singleton source SCC of `Gamma[C]` and has an arrow to `C-{p}`;
2. deleting `p` leaves the sink SCCs and the dead set on the retained packet
   unchanged (full hammock inertness);
3. `zone(C-{p})=V`;
4. `C-{p}` still meets `P`.

Then `C` and `C-{p}` have the same `s`, both satisfy (0.1), and form a
sign-reversing terminal-wall pair.  Indeed the singleton source component is
nonsink and dead-free because `p` is projective; deleting it changes no sink
component under (1)--(2), while (3)--(4) preserve the two boundary conditions.
The reverse statement handles adjoining `p`.

On the reversed inward-`A3` mesh,

```text
arrows: 3->4, 5->4, 4->0, 4->2, 0->1, 2->1,
P={3,4,5}.                                                  (2.1)
```

All eight wall terms contain `4`; vertex `3` is a source with `3->4`; and
the full death/SCC data stay

```text
Dead(C)={1},       sinkSCC(C)={{1}},       s(C)=1.           (2.2)
```

Thus the projective-first residual matching gives exactly

```text
{0,1,4}       <-> {0,1,3,4},
{1,2,4}       <-> {1,2,3,4},
{0,1,4,5}     <-> {0,1,3,4,5},
{1,2,4,5}     <-> {1,2,3,4,5}.                              (2.3)
```

This reproduces the mandatory control without using a cross-shore map.

The hammock-inertness clause in the sufficient criterion cannot be replaced
by a graph-path assertion.  Section 4 gives an exact control where zone,
wall, and the induced SCC all survive, but the dead set becomes empty.

## 3. Exact projective-only critical residue and wall-free reversal test

The permanent verifier is

```text
experiments/op-invariance/terminal_wall_charge_scc_probe.py
data/op-invariance/terminal_wall_charge_scc_probe.json
results/op-invariance/terminal_wall_charge_scc_probe.md
```

run by

```text
uv run python experiments/op-invariance/terminal_wall_charge_scc_probe.py
```

It exhausts all killed packets on the hand `A2` mesh and six stored exact AR
meshes, on both orientations.  This is a targeted mechanism battery, not a
census.  The wall-term counts are

```text
                         Q       S
A2                       0       0
inward A3                0       8
D4 star                 96       0
lollipop dual            6       2
k[x]/(x^4)               0       0
2-cycle Nakayama         4       4
loop with two exits     192       8.                        (3.1)
```

Every displayed wall charge is zero.  The defining cone-cover coefficient
and the sink-SCC formula agree on every packet, every matched pair has opposite
charge, and every residual-coordinate matching is acyclic both in the legal
toggle graph and, as a stronger bounded check, in the full induced Boolean
Hasse graph.

Projective-only residual matching is perfect except in the following exact
cases.

### 3.1 Reversed lollipop

There are two critical packets:

```text
107 = {0,1,3,5,6},       charge +1,
123 = {0,1,3,4,5,6},     charge -1.                         (3.2)
```

Both have

```text
Dead={0},       sinkSCC={{0}}.                              (3.3)
```

Their unique wall contact is projective `3`, lying in a dead-free nonsink SCC
(`{1,3,5,6}` or `{1,3,4,5,6}`).  Removing it would destroy wall contact.  Thus
the tempting “toggle a projective in a dead-free nonsink SCC” needs at least
the extra non-unique-wall condition, in addition to hammock stability.

Deleting all wall contacts gives cores

```text
{0,1,5,6},       {0,1,4,5,6},                              (3.4)
```

neither of which is a full-zone wall-free terminal term.  Hence the established
wall-free map `C -> tau C` does not already pair this residue.  Continuing the
wall-first coordinate order along tau characteristics pairs (3.2) by toggling
the nonprojective vertex `4`.

### 3.2 Two-cycle Nakayama of Loewy length three

On each shore the projective-only critical masks, packets, and charges are

```text
53 = {0,2,4,5},       -1,
58 = {1,3,4,5},       -1,
61 = {0,2,3,4,5},     +1,
62 = {1,2,3,4,5},     +1.                                  (3.5)
```

Each has a unique wall contact lying in its single sink SCC together with
death.  Thus this is the complementary obstruction to the lollipop context:
the wall is not in a dead-free nonsink component.

After deleting the wall, the cores of `53` and `58` are not full-zone terminal
terms.  The cores of both `61` and `62` equal

```text
{2,3,4,5};                                                  (3.6)
```

this one core is wall-free terminal and is fixed as a set by the tau reversal.
It neither distinguishes nor cancels the two positive wall packets.  Thus
wall-free reversal does not pair the four critical wall terms.  Continuing
along the periodic tau characteristics gives the same-shore pairs

```text
58 <-> 62 by vertex 2,
53 <-> 61 by vertex 3.                                     (3.7)
```

The dead sets change in these pairs (`{4}` to `{2,4}` and `{5}` to `{3,5}`),
while the one sink-SCC sign is preserved.  This is why Theorem 1.1 uses the
complete SCC-admissibility/parity test rather than hammock inertness as a
universal requirement.

After projective-first continuation along every tau characteristic, the
critical set is empty on all fourteen displayed shores.  This exact bounded
observation includes (2.3), (3.2), and (3.7); it does not prove universal
perfectness or universal zero wall charge.

## 4. Exact failure of the raw pointwise first-toggle rule

The Q mesh of the exact loop-with-two-exits algebra has

```text
P={0,1,2},
tau(7)=0, tau(6)=7, tau(10)=6, tau(3)=10,
tau characteristic order
  [0,7,6,10,3, 1,8,4, 2,9,5].                              (4.1)
```

The displayed arrows include the cyclic hammock

```text
0 -> 10 -> 7 -> 3 -> 6 -> 0,                               (4.2)
```

with the two additional exits through `4,5`.  This is the actual AR mesh of
the radical-square-zero loop-with-two-exits algebra, not a synthetic ladder
record.

For `E subset {1,2}`, put

```text
B_E={0,4,5,6,7,8,9} union E,
C_E=B_E union {3},
D_E=B_E union {10}.                                        (4.3)
```

The four choices of `E` give masks

```text
B_E: 1009,1011,1013,1015,
C_E: 1017,1019,1021,1023,
D_E: 2033,2035,2037,2039.                                  (4.4)
```

Every `B_E,C_E,D_E` is a full-zone terminal wall packet with one sink SCC and
`mu=-1`.  Their exact death data are

```text
Dead(B_E)=Dead(C_E)={4,5,6},
Dead(D_E)={6}.                                              (4.5)
```

The pointwise first-legal rule in the order (4.1) gives

```text
B_E -> D_E  by toggling 10,
D_E -> B_E  by toggling 10,
C_E -> B_E  by toggling 3.                                 (4.6)
```

Thus `C_E` chooses `B_E`, but `B_E` chooses `D_E`; the map is not an
involution.  The exact reason the earlier coordinate `10` is not legal at
`C_E` is decisive:

```text
C_E union {10} has full zone and wall contact,
Dead(C_E union {10})=empty,
mu(C_E union {10})=0.                                      (4.7)
```

Presence of the later vertex `3` changes the full factor-ladder hammock and
destroys every dead endpoint once `10` is present.  Reachability, zone, wall,
and the fact that the induced digraph has one SCC do not see this change.
This is the requested exact realizable obstruction to an unqualified
pointwise first-toggle theorem.  `E=empty` is the spectator-minimal member;
vertices `1,2` are optional replicas of the same obstruction.

The residual-coordinate algorithm does not suffer this defect because
packets are removed stagewise and never choose conflicting partners.  Giving
all projective coordinates priority, followed by the nonprojective vertices
along the tau characteristics, also makes the pointwise rule an involution
and gives a perfect residual matching on this fixed control.  The same
wall-priority order gives no critical packets on the whole seven-control
battery.  That repair is only `verified-computationally`; no universal
wall-priority pointwise involution or perfectness theorem is claimed.

## 5. What is proved and what remains

Proved at the finite signed-family level:

1. the ordered residual-coordinate construction is an involutive
   sign-reversing matching;
2. it preserves the exact terminal conditions by testing both endpoints and
   preserves the sink-SCC sign by parity;
3. it is acyclic in the sign-compatible toggle graph;
4. the terminal charge reduces exactly to its unmatched critical charge;
5. the hammock-inert source-toggle criterion explains the inward-`A3`
   projective pairs.

Verified on the exact seven-control battery:

1. the stated wall counts, zero wall charges, pair invariants, and full-Hasse
   acyclicity;
2. the precise projective-only critical residues (3.2) and (3.5);
3. failure of wall-free-core reversal to handle those wall packets;
4. perfect cancellation after wall-priority continuation along full tau
   characteristics.

Refuted:

1. the raw pointwise first-legal toggle along an unqualified tau-characteristic
   order, by (4.3)--(4.7).

Still open:

1. an intrinsic/reversal-compatible characteristic ordering;
2. universal perfectness of wall-priority residual matching, or a structural
   classification and reversal pairing of its critical packets;
3. universal terminal wall-charge balance and scalar OP at `q=-1`.

The pointwise obstruction is not a reason to abandon the equivalent scalar
route.  The stagewise rephrasing exposes a robust signed matching and isolates
the remaining issue as critical-packet control; it is therefore still a
genuinely useful OP-strength coordinate.

## Proposed ledger changes

- Extend row 70 with the proved ordered residual-coordinate sign-matching
  lemma, explicitly noting that it reduces rather than settles the wall
  charge.
- Record the exact projective-only lollipop/Nakayama critical residues and the
  failure of wall-free reversal to pair them.
- Record the raw pointwise tau-characteristic first-toggle rule as refuted by
  the exact loop-with-two-exits family (4.3)--(4.7).
- Record wall-priority full-characteristic perfectness only as
  `verified-computationally` on the seven stated controls; universal critical
  residue control remains open.
