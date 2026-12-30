Date: 2026-07-16T19:32:10+09:00
Agent: codex
Type: theory
Campaign: representation-directed graded OP
Strand: mesh reciprocity
Related strands: characteristic gate realization, universal mesh reciprocity

# Bounded-harmonic gate telescope and valid endpoint restriction

## Outcome

The bounded-harmonic box model gives an exact local realization of the
nonlinear Q/S gate difference.  If a nonprojective mesh ends at `y` and
`x=tau y`, then the Q gate at `y` and the S gate at `x` use the same mesh
relation.  They differ only in whether the selected/ceiling marker is placed
at the head `y` or the translated tail `x`:

```text
F_y^Q-F_x^S
  =(1_(delta_y=h_y)-1_(delta_x=h_x))(q-R_y).             (1)
```

After the middle values are fixed, the two gate matrices have a common
anti-diagonal relation core and their difference is the difference of two
outer products, hence has rank at most two.  Pair projective Q factors with
injective S factors by the Nakayama evaluation pairing and use the ordinary
product-replacement identity.  This gives an exact global telescope in which
every interior summand is one of the rank-two endpoint defects in `(1)`; only
the projective/injective boundary factors lack a local mesh pairing.

Complete bounded-box enumeration verifies the local identity and global
telescope pointwise on hereditary inward `A3` (288 states), hereditary
subspace `D4` (829,440 states), and equioriented `A4` (34,560 states).  A
literal independent-cycle cancellation is false in the displayed
characteristic-block order on every control.  In `D4`, all four extended
translation-cycle currents are nonzero and cancel only after cross-cycle
aggregation.  Thus an Iyama invertible-pair implementation must retain
branching middle terms and cross-characteristic windows; a separate
transport on each extended `tau`-cycle is insufficient.

There is also a correction to the earlier endpoint-peeling warning.  Deleting
a unit-row final sink or a unit-column initial source preserves the class of
finite valid valued translation quivers.  What the peeling recurrence retains
as a frame is its deleted boundary row/column condition; the principal mesh
itself is a smaller valid translation quiver, although it need not be the AR
quiver of a smaller algebra.  Consequently induction is legitimate only for
the stronger valid-mesh reciprocity theorem.  It does not remove the new
notes' single cross-identity per quiver.

## 1. Actual bounded-harmonic gate factors

Let `K=H^(-1)` be the AR mesh matrix and let

```text
h_X=dim_k X.
```

For `delta` in the finite box `product_X {0,...,h_X}`, define

```text
F_y^Q(delta)=q                         if delta_y=h_y,
             1_((K^T delta)_y=0)      otherwise,

F_x^S(delta)=q                         if delta_x=h_x,
             1_((K delta)_x=0)        otherwise.          (2)
```

The bounded-harmonic theorem says exactly

```text
R_Q(A;q)=sum_delta product_y F_y^Q(delta),
R_S(A;q)=sum_delta product_x F_x^S(delta).                (3)
```

Indeed, a product in `(3)` is zero unless every below-ceiling coordinate
satisfies the relevant harmonic equation; otherwise it is `q` to the number
of ceiling coordinates.

Suppose `y` is nonprojective and put `x=tau y`.  Translation incidence is

```text
K e_y=K^T e_x,                                             (4)
```

so the predicates

```text
R_y(delta)=1_((K^T delta)_y=0)
           =1_((K delta)_x=0)                             (5)
```

coincide.  If `c_v=1_(delta_v=h_v)`, then `(2)` becomes

```text
F_y^Q=R_y+c_y(q-R_y),
F_x^S=R_y+c_x(q-R_y),                                     (6)
```

and subtraction proves `(1)`.  No count of indecomposables, multiplicity-one
hypothesis, or choice of an occurrence owner occurs here.

In deficit variables `g=h-delta`, formula `(1)` has the same interpretation:
the common relation is the additive mesh equation for `g`, while the marker
moves between the conditions `g_y=0` and `g_x=0`.

## 2. The rank-two transfer matrix

Fix all middle values in the mesh ending at `y` and put

```text
s=sum_(z->y) m_(z,y) delta_z,
a=delta_x,                 b=delta_y.
```

Then `R_y=1_(a+b=s)`.  Let `V_x` and `V_y` be free `Z[q]`-modules on the
values `0,...,h_x` and `0,...,h_y`.  Write `J_s:V_x->V_y` for the rectangular
partial anti-diagonal matrix

```text
(J_s)_(b,a)=1_(a+b=s),
```

and write `z_x=e_(h_x)`, `z_y=e_(h_y)`.  Put

```text
r_x=q 1_x-J_s^T z_y,
r_y=q 1_y-J_s z_x.                                        (7)
```

The Q transfer matrix and the transpose of the paired S transfer matrix are

```text
T_y^Q(s)=J_s+z_y r_x^T,
(T_x^S(s))^T=J_s+r_y z_x^T.                               (8)
```

The first formula replaces the ceiling row of `J_s` by a row of `q`'s; the
second replaces the ceiling column.  Hence

```text
T_y^Q(s)-(T_x^S(s))^T=z_y r_x^T-r_y z_x^T.                (9)
```

This is an exact identity over `Z[q]`; in particular every minor of size
three in the difference vanishes.  Formula `(9)` is the arbitrary-capacity,
arbitrary-middle-multiplicity version of the two-toggle Boolean--mesh
comparison in claims 105--106.  It realizes the actual selected grading at
the decategorified gate-tensor level.  It does not yet identify these tensors
with the categorical coordinate or arrow-image complexes.

## 3. The exact global paired-factor telescope

Let `nu` match an indecomposable projective `p` with the corresponding
indecomposable injective.  Evaluation gives

```text
H_(p,-)=H_(-,nu p),                                        (10)
```

which is also how the computation recovers `nu`.  Extend translation to a
permutation of all indecomposables by

```text
sigma(y)=tau y           for y nonprojective,
sigma(p)=nu p            for p projective.                 (11)
```

Choose any ordering `y_1,...,y_n`, and for a fixed box state put

```text
A_i=F_(y_i)^Q,                 B_i=F_(sigma y_i)^S.
```

Since `sigma` is a permutation, `product_i B_i=product_x F_x^S`.  Therefore

```text
product_i A_i-product_i B_i
 =sum_i (A_i-B_i)
          product_(j<i) A_j product_(j>i) B_j.             (12)
```

For every nonprojective `y_i`, `(1)` or `(9)` is the exact local factor in
the corresponding summand.  For a projective `p`, the factor compares the
projective boundary equation with the injective boundary equation at
`nu p`; it is precisely the part not supplied by translation incidence.
Summing `(12)` over the box gives an exact finite signed decomposition of
`R_Q-R_S` into hybrid-orientation gate models.

This is more than the statement that internal linear mesh columns pair: it
includes the nonlinear active-versus-selected gate and the `q`-grading.
But `(12)` is still a reduction, not a proof.  Its prefix and suffix products
couple different characteristics, and the boundary factors must be
transported through a complete characteristic before they can cancel.

## 4. Endpoint restriction stays in the valid-mesh class

Let `Gamma` be a finite valid valued translation quiver with mesh matrix
`K`.

### Unit row

Suppose the row at `z` is the unit row.  In a translation quiver this means
that `z` is a final sink and is not in the image of `tau`: otherwise `z`
would occur with a nonzero translation or middle coefficient in another
mesh column.  Delete `z` and restrict `tau`.  If `z` was nonprojective, then
`tau z` becomes a new injective endpoint.  Every translation-incidence and
valuation equation attached to another nonprojective vertex is unchanged;
the arrows paired only through the mesh ending at `z` become ordinary
injective-boundary arrows.  The new mesh matrix is exactly the principal
restriction `K-z`.

### Unit column

Suppose the column at `omega` is the unit column.  Then `omega` is an initial
simple projective.  Delete `omega`.  If `tau^(-1)omega=y` exists, declare `y`
projective in the restricted translation quiver.  Deleting the `omega` row
from the old `y`-column removes exactly its translation term, leaving the
correct projective-boundary column.  The incidence and valuation equations
at all other vertices are unchanged.  Thus the new mesh matrix is exactly
`K-omega` and is again valid.

This corrects the overstatement in
`2026-07-16-130852-codex-marked-sink-recurrence-and-gale-sign-audit.md` and
`2026-07-16-160053-codex-peeling-induction-and-verification-correction.md`:
the principal restriction need not leave the combinatorial valid-mesh class.
What does not descend unmarked is the full-algebra closure recurrence.  The
deleted column `c`, its `C1/C2` signs, or equivalently the Hom-hammock mark
must still be retained to reconstruct packages of the original matrix.
Moreover the smaller valid translation quiver need not be realizable as the
AR quiver of a smaller algebra.

Thus the recent unit-row/unit-column induction is noncircular when stated as
an induction for the stronger valid-mesh reciprocity conjecture.  It is not
an induction merely on smaller representation-directed algebras.  The
`Gamma''` cross-identity remains the load-bearing new identity: ordinary
reciprocity of `K-z` and `K-omega` concerns two different smaller matrices
and does not identify their boundary-refined counts.

## 5. Complete-box diagnostics

The permanent certificate is

```text
experiments/op-invariance/bounded_harmonic_gate_telescope.py
data/op-invariance/bounded_harmonic_gate_telescope.json
results/op-invariance/bounded_harmonic_gate_telescope.md
```

with command

```text
uv run python experiments/op-invariance/bounded_harmonic_gate_telescope.py
```

It reconstructs `K`, recovers `nu` from `(10)`, verifies translation
incidence, checks `(1)` on every box state, checks `(9)` for every possible
middle sum, and checks `(12)` pointwise.  The profiles are

```text
A3: [1,3,5,6,5,3,1],
D4: [1,4,9,16,23,28,30,28,23,16,9,4,1],
A4: [1,4,9,15,20,22,20,15,9,4,1].
```

In the characteristic-block order, the cycles of `sigma` are

```text
A3: [0,3,2,5] | [1,4],
D4: [0,4,8] | [1,5,9] | [2,6,10] | [3,7,11],
A4: [0,4,7,8,3] | [1,5,9,2,6].                            (13)
```

Every cycle current in `(13)` is nonzero.  On `D4` the first cycle is the
central characteristic and the remaining three are the arm characteristics;
their four currents sum to zero only in aggregate.  This is the same
cross-arm phenomenon seen categorically in the diagonal quotient and the
length-two occurrence resolution of claims 103--108.

The individual product-replacement currents depend on the chosen order, so
this does not refute every possible invertible-pair comparison.  It does
refute the literal plan of applying `(9)` and closing each extended
translation cycle independently in this canonical block order.  A viable
invertible-pair construction must act on wall-avoiding radical-layer windows
which include the branching middle variables and then totalize across
characteristics.  This agrees with the earlier whole-coordinate-module
transpose failure; it narrows rather than revives that route.

## Status and remaining gate

Proved here:

1. the actual nonlinear local gate factorization `(1)`;
2. the arbitrary-capacity rank-two transfer identity `(9)`;
3. the global paired-factor telescope `(12)`; and
4. closure of finite valid valued translation quivers under unit-row and
   unit-column endpoint restriction.

Verified computationally in the exact stated controls: the full-box
identities, profiles, Nakayama cycles, nonzero cycle currents, and aggregate
interior/boundary cancellation.

Open: transport the projective/injective boundary rank-two defects through
the branching characteristic complex, prove the resulting cross-cycle
current vanishes without assuming OP, and lift the state-tensor comparison
to the filtered categorical gate/coordinate complexes.  The recent
`Gamma''` cross-identity is another exact form of this same boundary
transport, not a solved consequence of the local telescope.

## Proposed ledger changes

1. Add the bounded-harmonic gate factorization, rank-two transfer matrix, and
   global paired-factor telescope as a proved/agent claim after claim 108.
2. Correct claims 94 and 101 and the active cautions: endpoint principal
   restrictions remain valid translation-quiver meshes; the recurrence is
   framed by its deleted boundary data and the residual need not be
   AR-realizable.  Valid-mesh induction is legitimate, while unframed
   algebra-factor induction is not.
3. Record the A3/D4/A4 discriminator: the displayed extended-translation
   cycle currents are individually nonzero, so invertible-pair transport must
   retain branching cross-characteristic windows.
