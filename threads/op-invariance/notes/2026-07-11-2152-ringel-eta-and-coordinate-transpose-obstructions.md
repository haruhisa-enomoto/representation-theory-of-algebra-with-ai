Date: 2026-07-11 21:52 JST
Agent: codex
Type: computation

# Ringel eta and coordinate transpose do not preserve the D4 trace/coordinate families

## Campaign question

The faithful weak-OP reduction compares, in the costable Auslander boundary

```text
B = Gamma/Gamma i Gamma,
```

the distinct right trace modules `p B e_U B` with the distinct left trace
modules `B e_V B t`.  Both families have 104 members for hereditary D4 over
`GF(2)`.  A proposed explanation was that Ringel's torsionless duality might
carry the first family to the second, after arbitrary projective bookkeeping.

Ringel's exact statement is a stable duality

```text
eta : L(B)/P(B) -> L(B^op)/P(B^op),
eta(U) = image Hom(f,B)
```

for a projective presentation `P1 --f--> P0 -> U`; see
`references/items/papers/ringel-torsionless-modules/source/torsionless.txt`,
lines 8--26 and 205--230.  Thus a stable, rather than merely dimensional,
test is required.

The coordinator also proposed a neighboring full-Auslander-algebra mechanism.
For a quotient-closed coordinate set `C`, the quotient

```text
X_C = Gamma/Gamma e_C Gamma
```

has projective dimension at most one.  One may form its Auslander--Bridger
transpose

```text
Tr X_C = Ext^1_Gamma(X_C,Gamma)
```

and try to turn its vertex support (or the quotient by the complementary
coordinate annihilator) into a submodule-closed coordinate state.  The second
calculation below tests this proposal on every A2 and D4 state.

## 1. A true stable obstruction to the Ringel-eta trace map

The certificate

```text
experiments/op-invariance/ringel_eta_trace_stable_obstruction.py
```

reconstructs the D4 boundary algebra exactly over `GF(2)` from all Hom spaces
modulo maps through injectives.  It then constructs all 104 row and 104 column
trace modules.  For row mask `224`, whose boundary support is

```text
U = {10,11,12},
```

it constructs a minimal right-projective presentation and hence
`eta(M_U)=image Hom(f,B)` as an actual left `B`-submodule.  A second minimal
left-projective cover gives

```text
dim eta(M_U)                         = 29,
top eta(M_U)                         = (0,0,0,0,0,3,3,3),
dim Omega eta(M_U)                   = 7,
dim Ext^1_B(eta(M_U),S_i), all i     = (1,1,1,1,0,0,0,0).
```

For a minimal projective cover `P0 -> N`, its kernel lies in `rad P0`, so

```text
Ext^1_B(N,S_i) = Hom_B(Omega N,S_i).
```

Consequently the displayed vector is the top vector of the syzygy and is
computed directly by exact linear algebra.  It is invariant under adding or
deleting projective summands of `N`.

Among all 104 column modules there are only 16 such Ext-signatures, and none
is `(1,1,1,1,0,0,0,0)`.  Therefore

```text
eta(M_{224}) is not stably isomorphic to any column trace module.       (1)
```

This is stronger than the earlier dimension-vector mismatch: (1) allows
arbitrary projective summands on both sides.  The script checks the algebra
identity, closure of every constructed module under the algebra action,
surjectivity and minimality of every cover, and zero Ext-signature for every
indecomposable left projective.

Exact output is in
`data/op-invariance/ringel_eta_trace_stable_obstruction.json`; the compact run
report is
`results/op-invariance/ringel_eta_trace_stable_obstruction.md`.

## 2. Coordinate transpose support already fails on D4

The second certificate is

```text
experiments/op-invariance/coordinate_transpose_support_obstruction.py.
```

It reconstructs the full Auslander algebra from the complete Hom category.
For every coordinate ideal it tests left and right projectivity exactly from
the top and the projective-cover dimension.  This recovers the canonical
Q/S profiles

```text
A2: (1,2,2,1),
D4: (1,4,9,16,23,28,30,28,23,16,9,4,1).
```

For every Q-state it then constructs the minimal presentation of `X_C` and
the vertex dimension vector of `Tr X_C`.  The aggregate result is:

| case | Q states | distinct Tr supports | supports that are S-closed | support complements that are S-closed | largest support fiber |
|---|---:|---:|---:|---:|---:|
| A2 | 6 | 2 | 6 | 4 | 4 |
| D4 | 192 | 29 | 54 | 25 | 25 |

The A2 collapse is the expected loss of projective summands under transpose.
D4 gives the more serious coordinate obstruction.  The first Q-state is the
singleton mask `2`.  Its transpose has

```text
dimension vector = (4,5,0,0,0,0,0,0,1,0,3,3),
support          = {1,2,9,11,12},
complement       = {3,4,5,6,7,8,10}.
```

The support is not submodule-closed: it contains module 11, of D4 dimension
vector `(1,1,0,1)`, while omitting its simple submodule 4.  The complementary
coordinate set independently fails the exact one-sided projective-ideal test.
Hence neither natural interpretation works:

1. treating `supp Tr X_C` as the killed coordinate set does not give an
   S-state;
2. taking the support/annihilator quotient, whose killed vertices are the
   complement of the support, does not have the required left projective
   coordinate ideal.

All 192 input rows, minimal-presentation dimensions, supports, fibers, and
module metadata are in
`data/op-invariance/coordinate_transpose_support_obstruction.json`; see also
`results/op-invariance/coordinate_transpose_support_obstruction.md`.

## Route verdict and exact limits

Ringel's theorem remains a genuine duality on the ambient stable torsionless
categories, but it does not restrict to the two embedded trace-module
families needed for faithful weak OP.  The Ext-signature witness proves that
projective bookkeeping cannot repair this objectwise restriction.

Likewise, Auslander--Bridger transpose does not preserve coordinate support.
Recording discarded input projectives could distinguish some fibers, but it
does not supply the missing D4 coordinate closure.  A repair would need an
additional support-changing operation with its own theorem; unspecified
closure or state-dependent projective addition is not furnished by transpose
and would merely move the main gap.

Neither calculation refutes OP or weak OP: D4 still has equal Q/S rank
profiles and equal faithful trace counts.  What is refuted is the proposed
objectwise explanation by standard stable transpose dualities.  An aggregate
counting theorem not induced by an objectwise trace/coordinate map remains
possible.

## Reproduction

```bash
bash tools/uv-run python experiments/op-invariance/ringel_eta_trace_stable_obstruction.py
bash tools/uv-run python experiments/op-invariance/coordinate_transpose_support_obstruction.py
```

## Proposed ledger changes

- Under the faithful-boundary/Ringel route, record the `verified-computationally`
  computational obstruction (over `GF(2)`): for hereditary D4 row mask 224,
  `eta(M_U)` has Ext-simple signature `(1,1,1,1,0,0,0,0)`, absent from all
  104 column modules; hence no stable trace-family bijection exists, even
  after arbitrary projective summands.
- Under Dead ends, record that support-level Auslander--Bridger transpose is
  not coordinate-preserving: on D4 only 54 of 192 transpose supports and 25
  of 192 complements are S-closed; mask 2 gives the explicit first failure.
- Keep faithful weak OP and global weak OP open.  These obstructions do not
  address a genuinely aggregate cancellation mechanism.
