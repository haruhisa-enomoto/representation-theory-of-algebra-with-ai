Date: 2026-07-15T16:02:04+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: cubical-branching, fixed-face-ownership, Nakayama-relay

# Kupisch `(2,3,4,3)` has a corrected all-owner terminal sector not removed by total translation

## Outcome

For the cyclic Nakayama algebra on

```text
0 -> 1 -> 2 -> 3 -> 0
```

with Kupisch series `(2,3,4,3)`, the corrected terminal discriminator produces
five reverse-shore maximal cubes with at least two walls fixed.  Exactly two of
them survive for **every** fixed owner:

```text
[2987;2,4,6],             [3945;2,4,7].                 (0.1)
```

Here `[b;d_1,d_2,d_3]` denotes the alternating cube with base mask `b` and
directions `d_1,d_2,d_3`.  For both cubes in (0.1), every genuine original
owner is nonsimple, its unique radical branch lies outside the inverse-total
pulled-back directions, and the resulting branch current is nonzero.  Within
each cube the two owner currents are strictly different and have disjoint
supports.  Neither shore's arrow graph has a source.

Unlike the self-injective `kC_3/J^3` control, this sector is not globally
neutralized by completed translation.  Q has 32 terminal wall terms and S has
28; completed translation sends only 10 of the 32 Q terms to S terms.  It is
neither a translation-quiver automorphism nor an anti-isomorphism, and an exact
relation-colored search finds no TQ anti-isomorphism at all.  The current
positive-anchor rule gives five raw anchors and two unique second-step relays,
but one cube in (0.1) contains no raw positive target and no reserved relay
endpoint.

Thus this is the first asymmetric control in the current exact screen where a
corrected all-owner multi-fixed sector survives the simple-owner,
radical-direction, graph-source, special-total-transport, TQ-anti-isomorphism,
and present unique-relay tests simultaneously.  It is a genuine discriminator
witness, not yet a terminal-reversal, weak-OP, or OP counterexample.

This also illustrates why the target-strength terminal rephrasing should stay
active despite being OP-equivalent in strength: its wall/owner/anchor language
exposes a sharply localized obstruction that is invisible in a bare
restatement.  The reformulation has not itself completed the target, but it is
currently tool-bearing.

## 1. Exact algebra and AR reconstruction

The QPA presentation kills the paths

```text
ab,       bcd,       cdab,       dab,
```

starting respectively at vertices `0,1,2,3`.  These give Kupisch lengths
`(2,3,4,3)`.  There are exactly twelve indecomposable uniserial modules.  Use
canonical labels

```text
0=P_0=M(0,2)       1=P_1=M(1,3)
2=P_2=M(2,4)       3=P_3=M(3,3)
4=S_0              5=S_1
6=S_2              7=S_3
8=M(1,2)           9=M(2,2)
10=M(2,3)          11=M(3,2).
```

QPA's raw indices are relabeled only by simple top and composition length.
The exact AR translation and projective radical rows are

```text
tau: 4->5, 5->6, 6->7, 7->4,
     8->9, 9->11, 10->3, 11->0;

rad P_0 = 5,       rad P_1 = 9,
rad P_2 = 3,       rad P_3 = 0.                         (1.1)
```

The remaining AR middle terms are

```text
E(4)=0,       E(5)=8,       E(6)=9,       E(7)=11,
E(8)=1+6,     E(9)=7+10,    E(10)=2+11,  E(11)=3+4.
```

The mesh and its reversal both satisfy exact translation incidence.  Every
vertex has an incoming arrow on both shores, so the graph-source sets are
empty.

The injectives are obtained from their socles:

```text
I_0=M(2,3)=10,       I_1=P_2=2,
I_2=M(1,2)=8,        I_3=P_1=1.                        (1.2)
```

Consequently the co-Kupisch series is `(3,4,2,3)`, which is not in the
dihedral orbit of `(2,3,4,3)`, and the genuine Nakayama bijection is

```text
nu: 0->10,       1->2,       2->8,       3->1.          (1.3)
```

Completing `tau` by (1.3) gives the total permutation

```text
0->10, 1->2, 2->8, 3->1,
4->5, 5->6, 6->7, 7->4,
8->9, 9->11, 10->3, 11->0.                             (1.4)
```

For a reverse wall `w in {1,2,8,10}`, inverse total translation agrees with
`nu^{-1}`:

```text
1->3,       2->1,       8->2,       10->0.              (1.5)
```

Equation (1.5) is the owner map used below.  No reverse predecessor label is
substituted for an original owner.

## 2. Terminal families and maximal reverse cells

The exact factor-ladder/sink-SCC calculation was run on all `2^12` packets of
each orientation.  A terminal charge is

```text
(-1)^(packet size + number of sink SCCs).
```

Every terminal term meets the projective wall of its shore.  The counts and
total charges are

```text
             Q                    S
terms        32                   28
charge        0                    0.                    (2.1)
```

The Q family is a union of nine maximal alternating 3-cubes, whereas the S
family is a union of eight.  Of the eight S cubes, the five with at least two
fixed reverse walls are:

| S cell | fixed reverse walls | inverse-total base/directions | original owner branches | result |
|---|---|---|---|---|
| `[2987;2,4,6]` | `1,8` | `[3932;1,5,7]` | `3->0`, `2->3` | both survive |
| `[2987;4,6,10]` | `1,8` | `[3932;0,5,7]` | `3->0`, `2->3` | owner `3` absorbed |
| `[3883;4,6,7]` | `1,8,10` | `[3869;5,6,7]` | `3->0`, `2->3`, `0->5` | owner `0` absorbed |
| `[3945;1,4,7]` | `8,10` | `[3893;3,6,7]` | `2->3`, `0->5` | owner `2` absorbed |
| `[3945;2,4,7]` | `8,10` | `[3893;1,6,7]` | `2->3`, `0->5` | both survive |

In each absorbed row, the indicated radical branch is itself a pulled-back
cube direction, so opposite faces collide and its alternating branch current
vanishes.  This explains three cubes but leaves both cubes in (0.1).

## 3. The two genuine owner conflicts

For the first survivor, inverse-total normalization gives

```text
[2987;2,4,6]_S  ->  [3932;1,5,7]_Q.
```

Wall `1` has owner `P_3`, whose branch is `0`, and wall `8` has owner `P_2`,
whose branch is `3`.  Neither `0` nor `3` is a direction.  Their image cubes
are

```text
[3925;1,5,7],             [3928;1,5,7].                 (3.1)
```

Both have eight nonzero alternating coefficients, and their vertex supports
are disjoint.

For the second survivor,

```text
[3945;2,4,7]_S  ->  [3893;1,6,7]_Q.
```

Wall `8` has owner `P_2` with branch `3`, and wall `10` has owner `P_0` with
branch `5`.  Again neither branch is a direction.  Their image cubes are

```text
[3897;1,6,7],             [3892;1,6,7].                 (3.2)
```

They too have disjoint eight-vertex supports.  Since all four projectives have
length at least two, no zero-owner interpretation is available.  Equations
(3.1)-(3.2) certify strict normalized owner conflict, not merely nonzero total
augmentation.

## 4. Failure of the special global transports

Completed translation (1.4) fails at the raw TQ level in both directions.  For
example, the Q arrow

```text
5 -> 0
```

maps to `6 -> 10`, which is an arrow of neither Q nor S.  Thus (1.4) is neither
a TQ automorphism nor a TQ anti-isomorphism.

Independently, an exact NetworkX `MultiDiGraphMatcher` search treats AR arrows
and `tau` edges as two distinct edge colors and compares Q with its reversal.
It returns zero isomorphisms.  This is a finite exact computational claim for
the twelve-vertex colored TQ, corroborated by the non-dihedral Kupisch/co-
Kupisch pair; it is not inferred from that pair alone.

At the terminal-family level, completed translation maps only 10 of the 32 Q
terms into the 28-term S family.  All ten happen to preserve charge, while the
other 22 images are nonterminal.  A first failure is

```text
3883(-) -> 3663,              3663 not S-terminal.       (4.1)
```

Hence neither formal anti-isomorphism nor the special signed-support
permutation from `kC_3/J^3` resolves this candidate.

## 5. Positive anchors are real but incomplete

There are 16 positive Q terms.  Exactly five have positive completed-
translation images in S:

| positive Q source | positive S target | valid second-step relays |
|---:|---:|---:|
| `3895` | `3949` | 1 |
| `3933` | `4011` | 2 |
| `3957` | `4073` | 0 |
| `4087` | `4093` | 1 |
| `4093` | `4091` | 2 |

Under the previously fixed uniqueness rule, only two relays are selected:

```text
3959(-) -> 3895(+)    maps/relays to    3965(-) -> 3949(+),
4023(-) -> 4087(+)    maps/relays to    4077(-) -> 4093(+). (5.1)
```

Both use source coordinate `6`, raw coordinate `7`, and relayed coordinate
`tau(7)=4`.  The four target endpoints in (5.1) all lie in the second survivor
`[3945;2,4,7]`.  That cube also contains the nonselected raw positive target
`4073`.

In contrast, the first survivor `[2987;2,4,6]` contains none of the five raw
positive targets and none of the four selected target endpoints.  Therefore
the current raw-anchor/unique-second-step rule does not cover the whole
all-owner sector.  This is a precise limitation of that rule, not a proof that
no different anchor system or higher homotopy can work.

## 6. Exact provenance and adversarial audit

Permanent artifacts are

```text
experiments/op-invariance/terminal_nakayama_kupisch_2343.py
data/op-invariance/terminal_nakayama_kupisch_2343.json
results/op-invariance/terminal_nakayama_kupisch_2343.md
```

Run with

```text
uv run python experiments/op-invariance/terminal_nakayama_kupisch_2343.py
```

The JSON contains the presentation, raw QPA mesh, canonical relabeling, full
Q/S terminal masks and death/SCC witnesses, all maximal cells, every corrected
owner current, the exact colored-TQ search result, every raw transport row, and
every anchor test.  The recorded run uses GAP/QPA over `GF(2)`.  For a split
cyclic Nakayama algebra, the uniserial modules indexed by top and admissible
length, the valuation-one AR mesh, and (1.1)-(1.3) are field-independent; the
terminal and owner calculations use only that integer mesh.  Thus the
displayed sector is not a characteristic-two cancellation artifact.

Adversarial distinctions retained:

- reverse walls are injectives `1,2,8,10`, not the original projective labels;
- owners come from genuine `nu^{-1}` after inverse-total pullback;
- five multi-fixed cubes do not mean all five survive every owner;
- a branch outside directions gives a nonzero cell current here because each
  radical row has one branch of multiplicity one;
- zero graph sources rules out only the existing global source primitive;
- absence of a colored-TQ anti-isomorphism does not preclude a nonformal signed
  terminal equivalence;
- unequal terminal support sizes and failure of raw transport do not refute
  equality of total charges, which are both zero in (2.1);
- incomplete unique anchors do not prove that no higher anchor-relative
  realization exists;
- no OP, weak-OP, or terminal-reversal counterexample is claimed.

## Proposed ledger changes

1. Record the exact asymmetric discriminator: Kupisch `(2,3,4,3)` has 32 Q and
   28 S terminal wall terms, with nine and eight maximal cubes respectively.
2. Record the corrected reverse-wall sector: five multi-fixed S cubes, of
   which `[2987;2,4,6]` and `[3945;2,4,7]` have every genuine owner nonsimple
   and every radical branch outside directions; their owner currents are
   nonzero, distinct, and support-disjoint.
3. Record that both shores have no graph source, completed translation maps
   only 10/32 terminal terms, is neither a TQ automorphism nor anti-isomorphism,
   and the exact colored-TQ anti-isomorphism count is zero.
4. Record the scoped anchor limitation: five positive raw anchors and two
   unique relays; `[2987;2,4,6]` contains no raw target or selected endpoint.
5. Keep terminal reversal, higher anchor-relative realization, weak OP, and OP
   open.  Retain the terminal formulation as a tool-bearing target-strength
   reformulation rather than demoting it as a bare OP-equivalent renaming.
