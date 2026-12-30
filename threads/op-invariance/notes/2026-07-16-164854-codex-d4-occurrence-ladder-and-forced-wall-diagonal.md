Date: 2026-07-16T16:48:54+09:00
Agent: codex
Type: theory
Campaign: representation-directed-op-invariance
Strand: occurrence-wave transport
Related strands: Iyama-characteristics, hammock-current, mesh-standardness

# The D4 complete ladder canonically labels the two wall channels and forces the diagonal

## 1. Outcome

The unexplained coefficient two in claim 102 is no longer merely numerical on
the hereditary `D4` control.  Before Iyama's positive-part minimalization, the
two copies arise as an integral quotient of three arm-labelled occurrences by
one mesh diagonal.  The source-deletion coloring distinguishes one hammock
arm, and this gives a canonical integral basis of the quotient indexed by the
two old arms.  Following translation twice identifies those basis vectors with
the compulsory coordinate-resolution walls `I_0` and `I_2`.

In this basis, the relevant complete-ladder differential is the incidence
matrix

```text
q = [-1  1  0]
    [-1  0  1],                                      (1.1)
```

and, when the formal rank-one debt channel carries the trivial arm action, the
only primitive map to the two wall channels which is invariant under their
interchange is

```text
delta(1)=(1,1).                                      (1.2)
```

Both matrices are integral, so the construction survives base change to every
field, including characteristic two.  It gives an occurrence-level and graded
current-level carrier for the proposed diagonal.  It does **not** yet prove
that the actual Boolean gate complexes contain the two reserved wall channels
as a functorial filtered subcomplex.  That remaining distinction is the exact
universal gate.

## 2. The complete D4 occurrence ladder

Use the fixed mesh atlas labels from
`data/op-invariance/ladder_law_full_verification_v1.json`.  The old full
subcategory is `B=k(0->1<-2)`.  Direct comparison of its Hom matrix with the
claim-99 ordering gives

```text
6=P_0,  4=P_1,  7=P_2,  2=I_0,  9=I_1,  3=I_2.       (2.1)
```

For `X=4=P_1`, Iyama's recurrence

```text
theta_n X=(theta theta_(n-1)X-tau theta_(n-2)X)_+
```

gives

```text
theta_0 X = 4,
theta_1 X = 5+6+7,
theta_2 X = 2*8,
theta_3 X = 9+10+11,
theta_4 X = 0,              where 0 is the vertex label,
theta_5 X = zero object.                                  (2.2)
```

The domains of the vertical complete-ladder maps are respectively

```text
tau theta_0 X = 8,
tau theta_1 X = 9+10+11,
tau theta_2 X = 2*0,
tau theta_3 X = 1+2+3,
tau theta_4 X = 0.                                      (2.3)
```

This is precisely the occurrence phenomenon which the disjoint peel layers
cannot retain.

Before taking the positive part at `n=2`, the three terms of
`theta theta_1 X` are distinct occurrences

```text
8_5 + 8_6 + 8_7,
```

labelled by their predecessor arms, while `tau theta_0 X` supplies one copy
of `8`.  The mesh copy is diagonal in the occurrence lattice:

```text
d: Z -> Z{8_5,8_6,8_7},       d(1)=(1,1,1).             (2.4)
```

Arm `5` is the unique hammock arm at this level; arms `6,7` are old.  Taking
differences from the distinguished coordinate gives (1.1).  Its kernel is
exactly `Z(1,1,1)`, it is onto, and its three maximal minors are
`1,-1,1`.  Thus it induces an integral isomorphism

```text
Z^3/Z(1,1,1) ~= Z{w_0,w_2}.                            (2.5)
```

The two rows are not arbitrary labels.  Their translation chains are

```text
6=P_0 ->tau 10 ->tau 2=I_0,
7=P_2 ->tau 11 ->tau 3=I_2,                            (2.6)
```

whereas the anchor chain is

```text
5 ->tau 9=I_1 ->tau 1                                 (2.7)
```

and ends at the new simple injective.  Therefore `w_0,w_2` are canonically
the two old end-wall channels.  Swapping the two old arms swaps the rows of
(1.1) and the last two columns, so the identification is equivariant.

## 3. The actual mesh normal form of the ladder differential

This occurrence calculation is compatible with the categorical complete
ladder, not only with its multiplicity vector.  Directed standardness from
Bretscher--Gabriel, already integrated in claim 89, permits the calculation in
the mesh category.

Write `u_i:8->i` and `v_i:i->4` for `i=5,6,7`, and put
`p_i=v_i u_i`.  Write

```text
r_5:9->8,  r_6:10->8,  r_7:11->8.
```

The mesh relations are

```text
p_5+p_6+p_7=0,
u_5 r_5=u_6 r_6=u_7 r_7=0.                             (3.1)
```

Choose the two occurrence basis maps

```text
b_2=[p_6,p_7]: 8{w_0} direct-sum 8{w_2} -> 4.
```

Then the complete-ladder map can be written

```text
          [ -r_5  r_6   0  ]
a_2 =     [ -r_5   0   r_7 ]
      : 9 direct-sum 10 direct-sum 11 -> 8{w_0} direct-sum 8{w_2}.     (3.2)
```

Indeed,

```text
b_2 a_2 = [-(p_6+p_7)r_5, p_6r_6, p_7r_7]
          = [p_5r_5,0,0]=0.                            (3.3)
```

The mesh ideal says that these are exactly the relations among the two chosen
generators of the second radical layer; equivalently, Iyama's exact sequence

```text
C(-,tau theta_1 X) -> C(-,theta_2 X) -> Jac^2(-,X) -> 0
```

has the normal form (3.2).  Its coefficient matrix is (1.1).  Consequently
the end-wall labeling exists before reverse minimalization at the level of
the genuine complete ladder.

## 4. The forced diagonal and the graded carrier

Let

```text
W=Z{I_0} direct-sum Z{I_2}.
```

The fixed sublattice under the arm swap is `Z(1,1)`.  Give the formal debt
generator the trivial arm action.  Then a primitive arm-equivariant injection
`Z->W` is unique up to sign and is (1.2).  It lies in the split integral exact
sequence

```text
0 -> Z --(1,1)--> Z^2 --(-1,1)--> Z -> 0.              (4.1)
```

Thus it remains injective over every field.  This characteristic-free point
is important: replacing the diagonal by a sum/average projection would fail
in characteristic two.

Let `D` be the formal graded free abelian debt module with Hilbert series

```text
N=x^4 z^4 (x+1)(z+1).
```

Claim 102's second-wave credit satisfies the sharper decomposition

```text
P_2 = N*Hilb(W)
      + x^3 z^3 (x+1)(z+1)(x+z+2).                    (4.2)
```

Thus the positive current has an occurrence-labelled formal realization with
a reserved summand `D tensor W`.  Tensoring (4.1) with `D` gives the unique
equivariant degree-preserving candidate

```text
D --id tensor delta--> D tensor W.                     (4.3)
```

Its cokernel, including the positive complement in (4.2), has Hilbert series

```text
P_2-N
 = x^3 z^3 (x+1)(z+1)(xz+x+z+2),                      (4.4)
```

which is coefficientwise nonnegative.

This explains why the earlier one-copy absorption was numerically enough but
not canonical: selecting one wall breaks the arm swap, while the diagonal into
both labelled wall channels is forced for the trivially acted-on formal debt
module.  The actual Boolean complex could carry an orientation sign; deciding
its arm action is part of the filtered-realization gate below.

## 5. What remains open

Equation (4.2) is a decomposition of the positive **current**, hence of a
formal graded free module.  The current is an Euler quotient of the paired
Boolean layer anomalies; it is not automatically the Hilbert series of a
specified subcomplex.  Therefore the following has not been proved:

> The actual second-wave Boolean/Koszul gate complex has a functorial filtered
> subcomplex whose occurrence module is `D tensor W`, and the first-wave debt
> complex maps into it by (4.3).

Establishing that statement would produce the desired D4 filtered carrier.
Refuting it would show that even complete occurrence labels are insufficient
and that one must totalize a larger packet before taking the current.  No OP
conclusion is drawn here.

## 6. Reproducibility and status

- script: `experiments/op-invariance/d4_occurrence_ladder_diagonal.py`
- data: `data/op-invariance/d4_occurrence_ladder_diagonal.json`
- result: `results/op-invariance/d4_occurrence_ladder_diagonal.md`
- command: `uv run python experiments/op-invariance/d4_occurrence_ladder_diagonal.py`
- literature dependency: O. Bretscher and P. Gabriel, *The standard form of a
  representation-finite algebra*, and O. Iyama, *The relationship between
  homological properties and representation theoretic realization of
  artin algebras*, as already checked under claim 89 and claim 102.

Status:

- `proved/agent`: the old-label identification, occurrence quotient, mesh
  normal form (3.2), end-wall labeling, and uniqueness/characteristic-free
  injectivity of the diagonal for the trivial action on the formal debt source;
- `verified-computationally`: the exact theta recurrence, integral matrix
  identities, arm equivariance, and current/cokernel coefficient inequalities;
- `open`: realization of the reserved current summand and diagonal as a
  filtered map of the actual Boolean gate complexes.

## Proposed ledger changes

1. Add a durable claim that the D4 coefficient-two capacity is canonically
   end-wall-labelled at the complete-Iyama-ladder occurrence level and that
   arm symmetry forces the primitive diagonal `(1,1)` over every field for a
   trivially acted-on formal debt source.
2. Replace “label the two D4 copies” in the active obstruction by the sharper
   gate: lift the now-labelled formal current summand `D tensor (I_0+I_2)` to
   an actual filtered Boolean/Koszul subcomplex.
3. Do not treat the formal positive-current decomposition as a categorical
   subcomplex or as an OP proof.
