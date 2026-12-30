Date: 2026-07-15T15:45:15+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: cubical-branching, fixed-face-ownership, Nakayama-relay

# Cyclic Nakayama C3/J^3 has a genuine owner conflict but a separate special terminal transport

## Outcome

The split self-injective cyclic Nakayama algebra

```text
A=k C_3/J^3
```

is the first actual multi-fixed terminal control in which all of the easy A5
branch mechanisms fail.  On each shore it has three maximal alternating wall
cells with two projective coordinates fixed in the base:

```text
[459;4,5],       [470;3,5],       [485;3,4].             (0.1)
```

Every correctly handed original owner is nonsimple.  Its unique radical branch
is fixed in the pulled-back cell base and is not a direction.  Thus both owner
images of every cell in (0.1) are nonzero, normalized-nondegenerate, and
strictly distinct.  There are no graph sources.  Consequently neither the A5
zero-owner mechanism, radical-direction absorption, nor the acyclic global
source primitive removes this primary-owner conflict.

The algebra is nevertheless harmless for terminal reversal for a logically
separate reason.  Genuine completed translation rotates every module top by
one and charge-preservingly permutes all terminal packets on Q to terminal
packets on S.  This works on all 20 terminal terms and on the correctly
restricted 18 wall terms.  Completed translation is an automorphism of the
original translation quiver, not an anti-isomorphism to its reversal, so this
is a special signed-family transport rather than formal TQ reversal.

The anchor/topology calculation also passes after the conflict is kept
visible.  Six unique second-step relays reserve exactly the twelve vertices of
the three cells (0.1).  The wall complement is three disjoint signed edges.  The
union of all six owner-image squares is disjoint from the reserved anchors and
has `(beta_0,beta_1)=(3,0)` with zero current augmentation on every component.
All eight primary allocations satisfy the same relative `H_0/H_1` gates.  This
removes a degree-zero/one homological obstruction on this exact control, but it
does not select a canonical normalized primary owner.

## 1. Exact AR reconstruction and genuine Nakayama handedness

Use canonical module labels, with subscripts modulo three,

```text
P_a=M(a,3),       S_a=M(a,1),       L_a=M(a,2).
```

The exact QPA reconstruction has nine indecomposables and verifies

```text
tau S_a=S_(a+1),          tau L_a=L_(a+1),
rad P_a=L_(a+1),
E(S_a)=L_a,
E(L_a)=S_(a+1) direct-sum P_a.                            (1.1)
```

These are precisely the valuation-one uniserial AR meshes.  In particular
both the original and reversed meshes satisfy exact translation incidence,
and neither arrow graph has a source.

The projective composition series is

```text
P_a: S_a, S_(a+1), S_(a+2).
```

Hence `P_a=I_(a+2)`, and the genuine module Nakayama bijection is

```text
nu(P_a)=I_a=P_(a+1).                                    (1.2)
```

Together with (1.1), completed translation is the order-three permutation

```text
hat_tau M(a,l)=M(a+1,l)       for l=1,2,3.              (1.3)
```

It preserves every original AR arrow.  It does not reverse arrows: for
example `7->0` maps to the original arrow `8->1`, whereas `8->1` is not an
arrow of the reversed quiver.  Thus (1.3) must not be described as a TQ
anti-isomorphism.

On the Q shore, a fixed wall coordinate `P_a` is already its original owner.
On the S shore, a fixed reverse wall coordinate `w` is first pulled back by
`hat_tau^-1`, and its original owner is

```text
P=nu^-1(w).                                               (1.4)
```

All branch computations below use (1.4) and the original rows `rad_A(P)`.
They do not substitute reverse-wall predecessor labels for original owners.

## 2. Twenty terminal terms, but only eighteen wall terms

The sink-SCC/factor-ladder calculation was run on all `2^9` killed packets of
both orientations.  Each shore has 20 terminal terms of total charge zero.
Two do not meet its projective wall:

```text
448(+),       504(-).                                    (2.1)
```

They cancel, but they are not wall terms and must be excluded from primary
ownership.  The remaining 18 masks and charges agree literally between Q and
S.  Their detailed factor-ladder death witnesses need not agree; only the
signed supports do.

The 18-term wall family is the union of nine maximal alternating squares.  The
three and only three having two fixed projectives are (0.1).  More explicitly,

```text
base 459 fixes P_0,P_1 and varies 4,5;
base 470 fixes P_1,P_2 and varies 3,5;
base 485 fixes P_0,P_2 and varies 3,4.                   (2.2)
```

Thus the scratch prediction survives the exact wall restriction, while its
raw count `20` must not be used as the wall count.

## 3. Corrected branch currents

For an alternating cell current `z_e` and fixed original owner `P`, use

```text
K_P(z_e)=sum_(y in rad P) u_y d_P(z_e).                  (3.1)
```

Every radical in this algebra is indecomposable with multiplicity one.  On Q,
the six normalized image squares are:

| source cell | owner | radical branch | image square |
|---|---:|---:|---|
| `[459;4,5]` | `P_0` | `7=L_1` | `[458;4,5]` |
| `[459;4,5]` | `P_1` | `8=L_2` | `[457;4,5]` |
| `[470;3,5]` | `P_1` | `8=L_2` | `[468;3,5]` |
| `[470;3,5]` | `P_2` | `6=L_0` | `[466;3,5]` |
| `[485;3,4]` | `P_0` | `7=L_1` | `[484;3,4]` |
| `[485;3,4]` | `P_2` | `6=L_0` | `[481;3,4]` |

In every row the radical branch is already fixed in the source base.  It is
not a direction, so it is not a normalized degeneracy.  Each displayed square
therefore represents a genuinely nonzero top-cell image, and its alternating
zero-current has four nonzero coefficients.  For each source cell the two
image supports are disjoint, hence the maps differ strictly.

Applying (1.4) on S cyclically permutes the source cells and produces exactly
the same six original-shore image squares.  This equality is a check of the
handed normalization, not permission to ignore it.

## 4. Raw global transport is a separate solution on this control

Although (1.3) is not a TQ anti-isomorphism, direct exact evaluation gives

```text
a_Q(C)=a_S(hat_tau C)                                   (4.1)
```

for every one of the 20 terminal masks.  It restricts to a bijection on the
18 wall masks.  Representative mask orbits are

```text
459 -> 470 -> 485 -> 459,       all negative multi-fixed bases;
474 -> 500 -> 489 -> 474,       complementary negatives;
505 -> 506 -> 508 -> 505,       complementary positives.
```

The other wall terms form analogous charge-constant three-cycles, while the
two interior masks in (2.1) are individually invariant.

Equation (4.1) proves the terminal-charge comparison for this algebra without
choosing between the branch owners in Section 3.  The two facts must remain
separate:

1. the normalized fixed-owner maps really conflict; and
2. an independent special permutation already transports the signed terminal
   family globally.

No reusable family theorem is claimed.  In particular, because `hat_tau` is
not an anti-isomorphism, support preservation in (4.1) is not formal and has
only been certified for this `n=L=3` control.  Extending it to other cyclic
Nakayama parameters would require a separate owner-approved investigation.

## 5. Anchors and exact relative topology

The complete 18-term wall complex, generated by all nine maximal squares, has

```text
(C_0,C_1,C_2)=(18,27,9),
(rank d_1,rank d_2)=(17,9),
(beta_0,beta_1)=(1,1).                                  (5.1)
```

Its boundary has an outer twelve-cycle and an inner six-cycle.  The latter has
vertex set

```text
{505,506,507,508,509,510}                                (5.2)
```

and represents the unique `H_1` hole.  Thus the full wall support does not
pass the naive path-choice gate before anchor reservation.

Every positive wall term is a positive raw `hat_tau` anchor.  There are nine.
The exact second-step rule `rho(x)=tau(hat_tau(x))` has a unique valid relay at
six of them.  The twelve source endpoints and the twelve target endpoints are
the same set,

```text
{459,470,475,478,485,491,493,501,502,507,509,510},       (5.3)
```

which is exactly the disjoint union of the vertices of the three multi-fixed
squares.  Removing (5.3) leaves

```text
474(-) -> 506(+),        coordinate 5,
489(-) -> 505(+),        coordinate 4,
500(-) -> 508(+),        coordinate 3.                 (5.4)
```

Hence the anchor-relative complement has `(C_0,C_1)=(6,3)`,
`(beta_0,beta_1)=(3,0)`, and zero current augmentation on each component.
There is no single global free coordinate; the three components use the three
different coordinates in (5.4).

The six owner-image squares from Section 3 form three components, each made of
two squares glued along exactly one edge from (5.4).  Their union is disjoint
from (5.3), meets the terminal wall precisely in the six masks of (5.4), and
has

```text
(C_0,C_1,C_2)=(18,21,6),
(rank d_1,rank d_2)=(15,6),
(beta_0,beta_1)=(3,0).                                  (5.5)
```

The all-owner current has zero augmentation on every component.  There are
eight choices of one owner per source cell.  Six selected-square unions have
`(C_0,C_1,C_2)=(10,11,3)` and `(beta_0,beta_1)=(2,0)`; the two C3-equivariant
choices have `(12,12,3)` and `(3,0)`.  Every allocation has componentwise zero
augmentation.

Thus existing relative `H_0/H_1` criteria detect no degree-zero/one
obstruction after anchors are reserved.  This is an instance of the existing
cubical criterion, not a new allocation lemma: the computation neither
identifies the two normalized owner maps nor constructs a canonical primary
choice or higher anchor-relative terminal realization.

## 6. Exact provenance and adversarial audit

Permanent artifacts:

```text
experiments/op-invariance/terminal_multifixed_cyclic_nakayama_c3j3.py
data/op-invariance/terminal_multifixed_cyclic_nakayama_c3j3.json
results/op-invariance/terminal_multifixed_cyclic_nakayama_c3j3.md
```

Run:

```text
uv run python experiments/op-invariance/terminal_multifixed_cyclic_nakayama_c3j3.py
```

The recorded run used GAP `4.11.1` and QPA `1.36` over `GF(2)`.  The JSON
contains the exact algebra presentation, raw QPA mesh, QPA-to-canonical module
map, canonical mesh, both terminal families, every branch-current coefficient,
relay tests, allocation rows, topology matrices through their exact ranks, and
the hashes of all extraction sources.

Artifact hashes for this run are:

```text
script  6a719f7b9ecafaa4cf16f409dd8c59c6549aa017879f44ebef46f596bd8bc27f
JSON    6929b17d65ea2ed85838a56d48c62d5310419b6a51ce9c07a60d2c40d586601c
result  e734c7ab38ed5202bf77643b3c57cbab8ec3cdaccff825476f9b13943a52c7ee
```

The QPA computation is over `GF(2)`, but the nine uniserial modules and the
valuation-one mesh (1.1) are field-independent for the split cyclic Nakayama
algebra.  Thus the multi-fixed witness and branch mechanism persist over an
algebraically closed field.

Adversarial distinctions retained:

- total terminal count `20` is not wall count `18`;
- equal Q/S signed supports do not mean equal death-witness data;
- reverse wall labels are pulled back to original owners before branching;
- zero branch-current augmentation is not equality of normalized owner maps;
- `(beta_0,beta_1)` passing is not a canonical higher chain map;
- special raw transport on this control is not a universal cyclic-Nakayama
  theorem and not a TQ anti-isomorphism;
- no OP, weak-OP, or terminal-reversal counterexample is claimed.

## Proposed ledger changes

1. Replace the remaining one-fixed-wall screen boundary by the actual cyclic
   Nakayama `kC_3/J^3` discriminator: each shore has three genuine two-fixed
   maximal wall cells, and every correctly handed owner image is nonzero,
   nondegenerate, and distinct from the alternative.
2. Record the exact count correction: 20 total terminal terms but 18 terminal
   wall terms; the two nonwall terms are `448(+),504(-)`.
3. Record the scoped global resolution: genuine completed translation is an
   order-three TQ automorphism, not an anti-isomorphism, yet it transports all
   20 terminal charges and all 18 wall charges on this control.
4. Record the anchor/topology package: full wall `(beta_0,beta_1)=(1,1)`, six
   unique relays reserve the twelve multi-fixed vertices, relative complement
   `(3,0)`, all-owner branch union `(3,0)`, and all eight allocations pass
   componentwise `H_0/H_1`.
5. Keep general primary-owner allocation, higher anchor-relative realization,
   cyclic terminal reversal, weak OP, and OP open.  Do not promote the special
   total-translation transport to a reusable lemma without a separate proof.
