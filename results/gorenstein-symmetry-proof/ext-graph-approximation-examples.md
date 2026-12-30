# Ext graphs, ordered filtrations and projective complements: two exact examples

Date: 2026-09-05T15:50:45+09:00
Agent: codex
Status: verified-computationally for the two displayed presentations over
`GF(2)` and `Q`. The arbitrary-field proofs are in the
[Ext-graph note](../../threads/gorenstein-symmetry-proof/notes/2026-09-05-145507-ordered-ext-elimination-and-summand-extraction.md)
and the [projective-stabilization note](../../threads/gorenstein-symmetry-proof/notes/2026-09-05-153229-projectively-stabilized-ordered-filtration.md).
The [canonical-test note](../../threads/gorenstein-symmetry-proof/notes/2026-09-05-155643-canonical-syzygy-test-and-free-complement-obstruction.md)
proves the exact classification of ordered projective complements.

## Scope and method

This verifies four fixed cases, not a search or census of algebras. Both
algebras have global dimension two, hence already satisfy GSC. The tests
compare approximation constructions and their obstructions.

All modules are right modules and paths multiply in travel order. The
engine is the Python binding of `qpa-rust` 0.1.0, running
under Python 3.12.11. Fields are exact `GF(2)` and `Q`.
QPA performs the quotient, module, Hom, Ext, pushout, pullback and
isomorphism calculations;
Python only arranges the graph, calls the engine and records the results.

Exact command from the repository root:

```bash
uv run --no-sync python experiments/gorenstein-symmetry-proof/verify_ext_graph_examples.py --output data/gorenstein-symmetry-proof/ext-graph-approximation-examples.json
```

Local output: `data/gorenstein-symmetry-proof/ext-graph-approximation-examples.json`.
This ignored JSON file contains all four presentations, Ext matrices,
initial defects, graph orders, extension multiplicities, size bounds,
projectively stabilized filtration certificates and verification results.
For the regular-loop algebra it also records a Hom/Ext table and four
constructed ordered certificates over each field.
The tracked verifier reconstructs each fixed
presentation and asserts the expected invariants; it performs no discovery.

## Split syzygy

```text
A=k(1 --a--> 2 --b--> 3, 1 --c--> 3)/(ab), dim A=6.
```

The simple projective dimensions are `[2,1,0]`; those of the injectives
are `[2,1,2]`. The injective syzygies are `S2+S3`, `S3`, `S2+S3`.
For the ordered family `[I1,I2,I3,S2,S3]`, the matrix with entry
`dim Ext^1(C_i,C_j)` is

```text
0 0 0 1 1
0 0 0 0 1
0 0 0 1 1
0 0 0 0 1
0 0 0 0 0
```

The initial vector `dim Ext^1(C_i,A)` is `[3,2,2,2,0]`. Dependency edges
reverse the displayed Ext argument order. The reachable graph is acyclic.
The construction processes `[I2,S2,I1,I3]` with multiplicities `[2,2,3,0]`.
It produces a monomorphism `A->E` with

```text
E = I2^3 + I3^3, dim E=15, dimension vector [6,6,3],
dimension vector of E/A = [5,4,0].
```

All five final first Ext groups vanish. The theorem's size bound is 29.
Nevertheless a whole syzygy `S2+S3` has a one-dimensional self-Ext, so the
older aggregate vanishing condition fails.

## Regular loop and extraction of a summand

```text
A=k(1 --a--> 2, 2 --b,c--> 3)/(ac), dim A=7.
```

The simple projective dimensions are `[2,1,0]`; those of the injectives
are `[2,1,1]`. Put `M=Omega I1`, of dimension `[0,1,1]` with `b=1,c=0`.
The other syzygies are `S3` and `S3^2`. The verifier checks

```text
End(M)=k, pd M=1, dim Ext^1(M,M)=1,
dim Ext^1(M,P_i)=1 for each i.
```

For `[I1,I2,I3,M,S3]` the Ext matrix is

```text
0 0 0 1 0
0 0 0 1 1
0 0 0 1 2
0 0 0 1 1
0 0 0 0 0
```

The initial defect vector is `[0,3,5,3,0]`, and the reachable graph has
a loop at `M`. The note proves that no finite extension using only these
original modules can produce the approximation.

QPA verifies the nonzero extension
`0->M->P1+S2->I2->0`, including the monomorphism, cokernel and decomposition
of its middle term. Thus `S2` is available after an extension and taking a
summand. With the three simples as the new correcting family, the
construction uses `S2^6` followed by `S1^3` and produces

```text
E=I3^4, dim E=16, dimension vector [4,8,4],
dimension vector of E/A = [3,6,0].
```

The final first Ext from each simple is zero, and the size bound is 19.
The equality of these listed invariants between `GF(2)` and `Q` is a
four-case check. Field independence follows from the written proofs,
not from agreement of two characteristics.

## Ordered filtrations after adding projectives

For each case the verifier takes the first cosyzygy `Z_1=E(A_A)/A`,
forms `0->Z_1->E(Z_1)->Z_2->0`, and checks that `Z_2` is injective.
It pulls back `E(Z_1)->Z_2` along the projective cover `P(Z_2)->Z_2`.
The resulting middle term is isomorphic to `Z_1 direct-sum P(Z_2)`
and fits into

```text
0 -> Omega Z_2 -> Z_1 direct-sum P(Z_2) -> E(Z_1) -> 0.
```

Both cases give the same following data over `GF(2)` and `Q`:

| Algebra | `Z_1` | `E(Z_1)` | `Z_2` | `P(Z_2)` | `Omega Z_2` |
| --- | --- | --- | --- | --- | --- |
| Split syzygy, dimension 6 | `S_1^3 + S_2^2` | `I_1^3 + I_2^2` | `I_1^2` | `P_1^2` | `(S_2 + S_3)^2` |
| Regular loop, dimension 7 | `I_2^3 + S_2^3` | `I_2^6` | `I_1^3` | `P_1^3` | `M^3` |

The respective middle dimension vectors are `[5,4,2]` and `[6,9,3]`.
The verifier checks both surjective pullback projections and their
kernels, the splitting of the projection onto `P(Z_2)`, the projective
multiplicities, and the asserted decomposition of `Z_1`.

The canonical complement need not be minimal: in the split-syzygy case,
`Z_1` is already filtered by the original family, so no complement is
required for that property. In the regular-loop case, the new note proves
that every projective complement giving such a filtration contains at
least three copies of `P_1`; the displayed complement is minimal.
That lower bound is a field-independent proof, not a computational search.

## Exact constraints on ordered complements

For the regular-loop algebra write `P=P_1^u + P_2^v + P_3^w`.
The new note proves that `Z_1 + P` has the required ordered two-layer
filtration if and only if `u-v>=3`. This is stronger than `u>=3`,
which characterizes arbitrary finite filtrations by the original family.
In particular no free complement `A^r` gives two ordered layers, for
any `r>=0`. This universal nonexistence is a mathematical proof, not an
exhaustive computational search over complements or maps.

The verifier checks the following supporting data over both fields.
With columns `[Z1,P1,P2,P3,I1,I2,I3,M,S3]`, the rows used in the proof are

```text
dim Hom(S1,-)   = [0,0,0,0,1,0,0,0,0],
dim Ext^1(S1,-) = [3,0,0,0,0,0,0,1,0],
dim Hom(S2,-)   = [6,0,0,0,0,1,0,0,0].
```

It also checks `P(I1)=P1`, `P(I2)=P1`, `P(I3)=P1+P2` with respective
kernels `M,S3,S3^2`. It then constructs these four exact sequences
`0->W->Z_1+P->I->0` by taking direct sums of QPA maps:

| `(u,v,w)` | `W` | `I` | Middle dimension vector |
| --- | --- | --- | --- |
| `(3,0,0)` | `M^3` | `I2^6` | `[6,9,3]` |
| `(4,0,0)` | `M^3 + S3` | `I2^7` | `[7,10,4]` |
| `(4,0,0)` | `M^4` | `I1 + I2^6` | `[7,10,4]` |
| `(4,1,1)` | `M^3 + S3^3` | `I2^6 + I3` | `[7,11,7]` |

Each of these eight maps, four over each field, is checked to be onto
with the asserted kernel, middle term and quotient. The proof uses
these same types of projective-cover sequences for arbitrary allowed
multiplicities; the computation has only the eight-map scope stated here.

## Verification boundary

The verifier checks the filtered quotient at every extension stage,
preservation of previously killed Ext groups, all final Ext vanishings,
the monomorphism from `A`, and the isomorphism type of `E` as a sum of
injectives. These are exact finite tests. They neither find a GSC
counterexample nor establish the conjecture outside the stated theorem.
