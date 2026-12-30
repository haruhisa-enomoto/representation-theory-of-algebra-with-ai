Date: 2026-07-16T17:03:31+09:00
Agent: codex
Type: correction
Campaign: representation-directed-op-invariance
Strand: occurrence-wave transport
Related strands: Boolean-Koszul layers, hammock-current, Iyama-characteristics

# The D4 debt carrier is diagonal in three bidegrees and anti-diagonal at the top

## 1. Correction and outcome

The preceding note
`2026-07-16-164854-codex-d4-occurrence-ladder-and-forced-wall-diagonal.md`
correctly labels the two complete-ladder channels by `I_0,I_2` and correctly
states that `(1,1)` is forced **if** the rank-one debt source has trivial arm
action.  It did not determine the action carried by the actual first-wave
virtual closure-state current.

Retaining the masks determines it.  The debt action is

```text
bidegree (4,4): trivial,
bidegree (5,4): trivial,
bidegree (4,5): trivial,
bidegree (5,5): sign.                                  (1.1)
```

Consequently the primitive arm-equivariant occurrence carrier is not a
uniform diagonal.  It is

```text
trivial degrees:  1 |-> (1, 1),
top sign degree:  1 |-> (1,-1).                        (1.2)
```

This is an integral Koszul orientation sign which the bivariate Hilbert series
`N=x^4z^4(x+1)(z+1)` cannot see.  Both maps in (1.2) remain injective after
base change to every field; in characteristic two their vectors coincide, but
the integral construction still records their different source actions.

## 2. Exact virtual family for the first paired wave

Let `Q_0,S_0` be the full D4 closure families.  After the first two canonical
layers `[1,2,3]|[0]` are removed, let `Q_2,S_2` be the framed residual families
on vertices `4,5,6,7,8,9,10,11`.  Embed a residual state by forcing all four
peeled vertices `0,1,2,3` selected.  The first-wave anomaly is the signed
virtual family

```text
V=(Q_0-S_0)-force_{0,1,2,3}(Q_2-S_2).                 (2.1)
```

Its colored enumerator is `(z-x)C_1`, where the negative part of `C_1` is
`N`.  The D4 arm involution exchanges the full translation chains

```text
(6,10,2) <-> (7,11,3),                                (2.2)
```

and fixes the other vertices.  Direct mask-level enumeration verifies that
`V` is invariant under (2.2).

For a current coefficient in bidegree `(a,b)`, take the signed part of `V` at
total rank `a+b+1` and hammock count at least `b+1`.  This is the exact tail
formula of claim 100, applied to the virtual wave.  Splitting that signed set
into fixed masks and moving two-orbits gives

```text
current degree    fixed net    moving-orbit net
(4,4)                -1                0
(5,4)                -1                0
(4,5)                -1                0
(5,5)                +1               -2.             (2.3)
```

Every total is `-1`, as required by `-N`.

## 3. Integral representation calculation

Let `T` be the trivial integral lattice and `P=Z[C_2]` the two-point
permutation lattice.  A fixed state contributes `T`; a moving orbit contributes
`P`.  The debt is the negative of the virtual tail.

For the first three rows of (2.3), the virtual tail is `-T`, hence the debt is
`T`.  For the top row it is

```text
T-P=-Sign,
```

because there is an integral exact sequence

```text
0 -> T --(1,1)--> P --(1,-1 quotient)--> Sign -> 0.    (3.1)
```

Thus the top debt is the sign lattice.  The wall occurrence lattice is `P`,
with basis `I_0,I_2`.  The primitive equivariant embeddings are therefore
exactly those in (1.2): the diagonal embeds `T`, and the anti-diagonal embeds
`Sign`.

This also explains why a uniform set-level or polynomial carrier was too
strong.  The top Boolean cell changes orientation under arm interchange.  The
sign is not a nuisance introduced by a choice of mesh generators; it is already
present in the closure-state virtual tail.

## 4. Consequence for the live gate

The occurrence-labelled wall target from claim 103 remains valid, and the
dimension calculation is unchanged:

```text
P_2=2N+x^3z^3(x+1)(z+1)(x+z+2).
```

After reserving `N tensor Z{I_0,I_2}` and applying the degree-dependent map
(1.2), the cokernel still has Hilbert series

```text
P_2-N=x^3z^3(x+1)(z+1)(xz+x+z+2)>=0.                 (4.1)
```

The open step is now more rigid and better posed:

> Lift the virtual tail representation (1.1), not merely its Hilbert series,
> to the actual first-wave Boolean/Koszul complex; lift the two wall slots to
> the second wave; and construct a filtered chain map whose three trivial
> components are diagonal and whose top component is anti-diagonal.

No categorical filtered subcomplex or OP proof is claimed.  But a proposed
uniform diagonal is now refuted at the equivariant current level, and the
correct Koszul sign is fixed before attempting the chain construction.

## 5. Reproducibility and status

- mask-level verifier and updated data/result:
  `experiments/op-invariance/source_hammock_bigraded_current.py`,
  `data/op-invariance/source_hammock_bigraded_current.json`,
  `results/op-invariance/source_hammock_bigraded_current.md`;
- occurrence/carrier verifier:
  `experiments/op-invariance/d4_occurrence_ladder_diagonal.py`,
  `data/op-invariance/d4_occurrence_ladder_diagonal.json`,
  `results/op-invariance/d4_occurrence_ladder_diagonal.md`;
- commands:
  `uv run python experiments/op-invariance/source_hammock_bigraded_current.py`
  and
  `uv run python experiments/op-invariance/d4_occurrence_ladder_diagonal.py`.

Status:

- `verified-computationally`: the exact virtual mask family, arm invariance,
  four tail decompositions (2.3), and bidegree actions (1.1);
- `proved/agent`: the integral representation-lattice deduction from (2.3),
  the degree-dependent equivariant carrier (1.2), and its characteristic-free
  injectivity;
- `refuted`: a uniform arm-equivariant diagonal on all four debt bidegrees;
- `open`: realization by a filtered chain map of actual Boolean/Koszul gate
  complexes.

## Proposed ledger changes

1. Correct claim 103: retain the canonical `I_0,I_2` occurrence labelling, but
   replace the uniform formal diagonal by diagonal maps in three bidegrees and
   an anti-diagonal in bidegree `(5,5)`.
2. Record that the top debt is the sign lattice `P/T`, an integral Koszul
   orientation effect invisible to the ordinary current polynomial.
3. Make preservation of the arm representation, not just old/hammock Hilbert
   degree, part of the filtered-realization discriminator.
