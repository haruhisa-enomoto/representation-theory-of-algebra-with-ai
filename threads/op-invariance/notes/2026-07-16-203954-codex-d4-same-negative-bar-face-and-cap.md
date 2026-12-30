Date: 2026-07-16T20:39:54+09:00
Agent: codex
Type: synthesis
Campaign: representation-directed graded OP
Strand: mesh reciprocity
Related strands: D4 occurrence carrier, augmented Schur bars

# The D4 same-negative residue is the face and cap of the existing mesh diagonal

## Outcome

The five same-negative states found in the double-boundary Schur audit are not
a new branching obstruction.  Their negative boundary entries are Euler
deficits of the augmented factorization bars from
`2026-07-16-202951-codex-augmented-bar-realization-of-schur-pivots.md`.
The four-state Boolean square is the two-arm face of the `D4` mesh relation,
and the fifth state is its full three-arm cap.  At the cap, the bar differential
is exactly the already proved occurrence quotient

```text
q = [-1  1  0]
    [-1  0  1]
```

of claim 103, with kernel `Z(1,1,1)`.  Thus the Schur-pivot residue and the
Boolean--mesh/Yoneda splice of claims 103--108 are literally the same complex,
not merely shapes with matching coefficients.

This is a mechanism identification on the fixed hereditary `D4` control.  It
does not prove the arbitrary-ladder boundary comparison or OP.

## 1. The four-state face

Use the mesh labels and endpoint frame `(omega,z)=(1,4)` of the permanent
double-boundary certificate.  For

```text
E_T={0,2,3,6,7} union T,             T subset {10,11},
```

the unique negative pair is `(u_9,v_9)=(-1,-1)`.  The augmented bar term
dimensions are independent of `T` on the two boundary legs:

```text
B_(E_T)(9,4):       (dim B_0,dim B_1,...)=(1,2,0,...),
B_(E_T)(1,9):       (dim B_0,dim B_1,...)=(0,1,0,...).          (1)
```

For the first complex, the two degree-one generators are the factorizations
through arms `6` and `7`.  In the standard mesh category, write
`u_i:8->i`, `v_i:i->4`, `p_i=v_i u_i`, and `r_5:9->8` as in claim 103.
The relations

```text
p_5+p_6+p_7=0,              u_5 r_5=0
```

give `(p_6+p_7)r_5=0`.  Since `dim Hom(9,4)=1`, the two nonzero arm
factorizations span that Hom space and have a one-dimensional relation.
Hence (1) has one-dimensional `H_1` and zero `H_0`, giving Euler
characteristic `-1`.  The second complex maps its one factorization to the
zero space `Hom(1,9)=0`, so it also has one-dimensional `H_1` and Euler
characteristic `-1`.

The two toggles `10,11` leave these leg complexes unchanged.  They only add
the higher endpoint-bar terms

```text
|T|=0:  (0,1,2,0,...),
|T|=1:  (0,2,4,1,0,...),
|T|=2:  (0,3,6,2,0,...),                              (2)
```

all of Euler characteristic `rho=1`.  This is the exact Boolean square
recorded in the JSON, now with its internal bar degrees visible.

## 2. The three-arm cap

The fifth state is

```text
E_cap={0,2,3,5,6,7,10,11}.
```

Now both `8` and `9` have negative boundary pairs.  For `8->4`, the bar has

```text
B_(E_cap)(8,4):      (2,3,0,...).                     (3)
```

Its degree-zero basis is `[p_6,p_7]`, while its three degree-one generators
are the factorizations through arms `5,6,7`.  Composition is therefore
exactly

```text
(p_5,p_6,p_7) |-> (-p_6-p_7,p_6,p_7),
```

whose matrix in the `[p_6,p_7]` basis is `q`.  It is onto with diagonal
kernel `Z(1,1,1)`, so (3) has `H_1=Z` and Euler characteristic `u_8=-1`.
This is precisely claim 103's occurrence quotient before positive-part
minimalization.

The remaining cap profiles are

```text
B_(E_cap)(1,8):      (1,4,2,0,...),
B_(E_cap)(9,4):      (1,2,0,...),
B_(E_cap)(1,9):      (0,1,0,...),
B_(E_cap)(1,4):      (0,4,9,4,0,...),                 (4)
```

with Euler characteristics `-1,-1,-1,+1`, respectively.  Thus the endpoint
cap is a higher bar/Yoneda totalization, while its new primitive boundary
class is exactly the three-arm diagonal already used in the integral splice
`0->T->T^2->P->Sign->0` of claims 104--105.

## 3. Consequence for the active route

The hard-stratum split from the first Schur note should not create a separate
case in a uniform proof.  The face/cap family is generated automatically by
the support filtration of the augmented bar complex:

```text
two-arm face + free wall toggles -> three-arm mesh-diagonal cap.
```

The occurrence-pushout Koszul staircase already supplies the correct integral
overlap resolution for this transition.  The remaining theorem is to show
that, for an arbitrary directed AR characteristic, the Q and S endpoint gate
filtrations select the two boundary subquotients of the same bar/mesh
totalization and that Iyama's invertible ladders give the filtered comparison.
No additional D4-specific carrier is required.

## Reproducibility and status

The bar term dimensions and their Euler values are permanently checked by

```text
experiments/op-invariance/double_boundary_schur_pivot.py
data/op-invariance/double_boundary_schur_pivot.json
results/op-invariance/double_boundary_schur_pivot.md
```

The identification of the cap differential with `q` uses the proved standard
mesh normal form in
`2026-07-16-164854-codex-d4-occurrence-ladder-and-forced-wall-diagonal.md`.

- `proved/agent`: the face relation and cap differential identification;
- `verified-computationally`: all term-dimension profiles (1)--(4) and their
  boundary Euler values;
- `open`: arbitrary-ladder filtered boundary comparison and OP.

## Proposed ledger changes

1. Record the D4 same-negative square plus cap as a specialization of the
   augmented-bar pivot filtration and claim 103's mesh diagonal, not as an
   independent obstruction.
2. Remove the proposed need for a separate same-negative branch rule; retain
   the general filtered Q/S boundary comparison as the sole remaining gate.
