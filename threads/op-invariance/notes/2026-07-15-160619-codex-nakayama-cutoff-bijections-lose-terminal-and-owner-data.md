Date: 2026-07-15T16:06:19+09:00
Agent: codex
Type: synthesis
Strand: terminal-wall-charge
Related strands: Nakayama-cancellation, fixed-face-ownership, Nakayama-relay

# The Nakayama cutoff bijections lose terminal, anchor, and owner data

## Outcome

The established proof of OP for Nakayama algebras is the ranked-lattice
isomorphism in
`2026-07-12-2355-codex-nakayama-cancellation-lattice-isomorphism.md`
(ledger row 2), with the explicit threshold argument already given in
`2026-07-11-2202-nakayama-legal-rooted-theorem.md`.  It is a genuine,
noncircular OP proof: uniseriality identifies Q and S with products of cutoff
chains, and actual length layers prove that the projective and injective
chain-capacity multisets agree.

Specializing the proof to the non-self-opposite cyclic Nakayama algebra with
Kupisch series `(2,3,4,3)` produces exactly two possible height-preserving
cutoff bijections.  Neither transports the terminal signed support, terminal
wall cubes, surviving owner-image cells, or the anchor/relay data of the new
exact certificate.  The failure pinpoints the information discarded by the
known proof: it preserves chain height and wall incidence, but not AR arrows,
factor-ladder deaths, completed translation, or projective radical rows.

Thus known Nakayama OP does not descend to a terminal cancellation for this
control.  This is a no-go for the actual established cutoff mechanism, not a
claim that no finer serial terminal proof can exist.

## 1. The actual Nakayama OP recurrence on `(2,3,4,3)`

Write indecomposables as `M_i(ell)`, with top `S_i`, and let

```text
c=(c_0,c_1,c_2,c_3)=(2,3,4,3).
```

The canonical proof represents `M_i(ell)` by the interval
`[i,i+ell-1]`.  If `d_j=length(I_j)`, its threshold bijection is

```text
{i:c_i>=r} -> {j:d_j>=r},        i |-> j=i+r-1 mod 4.  (1.1)
```

Here the four layers are

| `r` | active top chains | corresponding socle chains |
|---:|---|---|
| 1 | `{0,1,2,3}` | `{0,1,2,3}` |
| 2 | `{0,1,2,3}` | `{1,2,3,0}` |
| 3 | `{1,2,3}` | `{3,0,1}` |
| 4 | `{2}` | `{1}` |

Consequently

```text
d=(3,4,2,3),
multiset(c)=multiset(d)={2,3,3,4},                      (1.2)
```

and the proof gives, without using a prior equality of final counts,

```text
R_Q(q)=R_S(q)=[3]_q [4]_q^2 [5]_q.                    (1.3)
```

To turn (1.2) into a ranked-poset isomorphism, one must choose a fixed
capacity matching `pi` and send

```text
M_i(ell) |-> N_(pi(i))(ell),                            (1.4)
```

where `N_j(ell)` is the unique length-`ell` module with socle `S_j`.  The
length-two and length-four entries force `pi(0)=2,pi(2)=1`; the two length-
three entries give exactly

```text
pi_A=(2,0,1,3),           pi_B=(2,3,1,0).               (1.5)
```

Formula (1.4) maps every projective `P_i` to the injective `I_(pi(i))`, and
maps top-cutoff vectors coordinatewise to socle-cutoff vectors.  That is the
full mechanism used in the established OP proof.

## 2. The two induced indecomposable permutations

Use the exact canonical labels from
`data/op-invariance/terminal_nakayama_kupisch_2343.json`:

```text
0=P_0, 1=P_1, 2=P_2, 3=P_3,
4=S_0, 5=S_1, 6=S_2, 7=S_3,
8=M(1,2), 9=M(2,2), 10=M(2,3), 11=M(3,2).
```

Since `N_j(ell)=M_(j-ell+1)(ell)`, the two permutations in label order
`0,...,11` are

```text
phi_A=(8,10,2,1, 6,4,5,7, 11,0,3,9),
phi_B=(8, 1,2,10,6,7,5,4,  9,0,3,11).                 (2.1)
```

These are the sharpest object-level extensions of the two cutoff-lattice
isomorphisms.  They preserve packet cardinality and carry the projective wall
bijectively to the injective/reverse wall.

## 3. Neither permutation transports terminal signed support

The frozen certificate has 32 Q terminal packets and 28 S terminal packets,
all of which meet their shore wall.  Direct application of (2.1) gives:

| map | Q terminal images which are S-terminal | charge-preserving hits |
|---|---:|---:|
| `phi_A` | `16/32` | `16/16` |
| `phi_B` | `18/32` | `18/18` |

For explicit first failures,

```text
phi_A(3883)=3867,       not S-terminal,
phi_B(3883)=3979,       not S-terminal.                (3.1)
```

The preservation of charge on the partial hits is real but insufficient:
neither image is the S signed support, and neither supplies a signed
cancellation for the missing packets.  Because every terminal packet meets
the wall and `phi(P_i)=I_(pi(i))`, wall incidence itself is preserved.  What
fails is terminality after that wall match.  In the terminal criterion, this
is exactly the AR-zone/sink-SCC/factor-ladder-death information absent from
the cutoff vector.

This conclusion does not merely cite the unequal `32/28` term counts; (3.1)
and the exact hit counts test the two actual induced permutations.

## 4. Maximal cells and the surviving owner sector

There are nine maximal Q terminal cubes and eight maximal S terminal cubes.
Their images under (2.1) are:

```text
phi_A: 0/9 Q cubes become maximal S cubes;
phi_B: 3/9 Q cubes become maximal S cubes.              (4.1)
```

The three `phi_B` hits all start at Q base `3953` and land at the ordinary
one-fixed-wall S cubes

```text
[3049;1,2,4],       [3049;1,4,10],       [3049;2,4,10]. (4.2)
```

Neither map reaches either all-owner-surviving S cube

```text
[2987;2,4,6],       [3945;2,4,7].                       (4.3)
```

More sharply, pull the cubes (4.3) back through the two permutations.  Their
inverse cells and Q-terminal vertex counts are

| map | inverse of `[2987;2,4,6]` | terminal vertices | inverse of `[3945;2,4,7]` | terminal vertices |
|---|---|---:|---|---:|
| `phi_A` | `[4041;2,4,5]` | `6/8` | `[3923;2,5,7]` | `4/8` |
| `phi_B` | `[3939;2,4,7]` | `4/8` | `[3929;2,5,7]` | `6/8` |

Every displayed inverse base is nonterminal, and none is a maximal Q cell.
Therefore the cutoff maps do not even transport the source cubes on which
the surviving owner currents are defined.

They also fail the direct branch-intertwining test.  The original projective
radicals in label form are

```text
rad(P_0,P_1,P_2,P_3)=(5,9,3,0).
```

Since `phi(P_i)=I_(pi(i))`, the correct target owner of the reverse wall is
`P_(pi(i))`.  The required identity would be

```text
phi(rad P_i)=rad P_(pi(i)).                            (4.4)
```

For `phi_A` the two sides, ordered by `i=0,1,2,3`, are

```text
(4,0,1,8) versus (3,5,9,0),
```

so (4.4) fails four times.  For `phi_B` they are

```text
(7,0,10,8) versus (3,0,9,5),
```

and only the `i=1` row agrees.  Hence neither permutation intertwines the
owner branch operators; an owner-image-cell transport cannot be extracted
from the established cutoff conjugacy.

## 5. Anchor data are also lost

The exact certificate records five positive raw anchor pairs.  `phi_A` sends
the source endpoint to the recorded target endpoint in only one of the five
pairs; `phi_B` does so in none.  For the reserved second-step endpoints,

```text
phi_A({3895,3959,4023,4087})={3933,3965,4061,4093},
phi_B({3895,3959,4023,4087})={3023,3039,3055,3071},
```

whereas the actual target reserved set is

```text
{3949,3965,4077,4093}.                                 (5.1)
```

Thus neither cutoff matching commutes with completed translation or the
second-step relay rule.

## 6. Exact limit of the known Nakayama proof

The proof in ledger row 2 remains stronger than an equality of final
polynomials: it constructs a rank-preserving poset isomorphism between the Q
and S closed-subcategory lattices.  On this control it preserves precisely:

- module length and cutoff height;
- rank and coordinatewise inclusion of closed states; and
- projective/injective wall incidence.

It does not preserve:

- the AR arrow graph or `tau`;
- terminal zones, sink SCCs, or factor-ladder deaths;
- maximal terminal cubes;
- correctly handed projective radical rows and owner branch currents; or
- raw/relayed anchor endpoints.

This is why Nakayama OP can be proved while the terminal/owner problem remains
live on the same algebra.  The cutoff reformulation is useful and genuinely
noncircular at its own level, but its two possible object permutations do not
induce the desired finer signed transport.

## Provenance and scope

The terminal data are the completed, independently rerunnable artifact set

```text
experiments/op-invariance/terminal_nakayama_kupisch_2343.py
data/op-invariance/terminal_nakayama_kupisch_2343.json
results/op-invariance/terminal_nakayama_kupisch_2343.md.
```

The permutation tests above are the explicit applications of (2.1); all
maps, hit counts, cell preimages, radical comparisons, and endpoint sets are
displayed in this note, so no new computational artifact is required.  The
terminal certificate is over `GF(2)`; the arbitrary-field statement retained
here is only the established Nakayama cutoff-lattice proof itself.

## Proposed ledger changes

- Under the Nakayama terminal discriminator, record that the established
  arbitrary-field cutoff-lattice proof has exactly two capacity matchings for
  `(2,3,4,3)`, and neither transports the certified terminal/wall signed
  support, surviving owner cells, radical branch operators, or anchors.
- Preserve row 2's ranked-poset isomorphism as a genuine noncircular proof of
  Nakayama OP; do not cite it as a terminal cancellation or owner allocation.
- Keep finer serial mechanisms which retain AR/death/radical data open.  The
  result refutes only descent of the actual cutoff-chain bijections.
