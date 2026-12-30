Date: 2026-07-15T12:07:34+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: characteristic-hall, auslander-differentials

# Auslander bar homology truncates at minimal relations

This second addendum to
`2026-07-15-115737-codex-actual-bar-owner-differential-and-crossing-unit-cancellation.md`
makes the general `pd<=2` consequence explicit.

Let `A` be representation-finite over the campaign's chosen algebraically
closed field, let `C=add(ind A)`, put `J=rad C`, and let
`S=C/J=direct-sum_x k e_x`.  The Auslander algebra of `C` has global
dimension at most two.  Equivalently, every contravariant simple functor
`s_p` has projective dimension at most two.  For nonprojective `p`, this is
seen directly from its almost-split sequence:

```text
0 -> C(-,tau p) -> C(-,E_p) -> C(-,p) -> s_p -> 0.     (1)
```

The projective case has a shorter resolution; alternatively it is included
in the global-dimension statement.

The endpoint normalized radical bar complex

```text
B_r(m,p)=e_p J^(tensor_S r)e_m                          (2)
```

computes `Tor^C_r(S,S)`, whose finite-dimensional dual endpoint is the
corresponding simple-functor `Ext`.  Hence

```text
H_r B(m,p)=0                  for every r>=3.             (3)
```

Moreover,

```text
H_1 B = J/J^2,                       irreducible maps,
H_2 B = minimal actual relations,    dual to Ext^2.       (4)
```

Thus the canonical positive bar homology contains exactly the irreducible
degree-one layer and the minimal-relation degree-two layer.  A radical
multiple in `JR+RJ` is zero in the minimal relation quotient.  More generally,
every longer relay which is a bar cycle is a boundary by (3); a chain which
is not a cycle does not define a homology entry in the first place.  The unit
pair exhibited in crossing is an explicit one-step instance.  Statement (3)
does not claim that every longer chain individually splits as a unit pair;
exactness can involve linear combinations.

Consequently there is no unexamined higher **bar-homology** owner layer after
the full matrix in
`2026-07-15-120533-codex-full-positive-bar-homology-and-ungraded-scope-addendum.md`.
Once the external contact lines and actual ambient `Hom` entries are included,
every canonical endpoint-homology owner rank is already represented by

```text
contact + Hom_C + Ext^1 + Ext^2.                         (5)
```

On crossing masks `599/6246`, owner `9` has plus witness `p=7`, while the
minus witnesses are `8,3,4`.  The four possible layers in (5) all vanish:

```text
no direct contact;
Hom_C(8,7)=Hom_C(3,7)=Hom_C(4,7)=0;
E_7=5, so none of 8,3,4 occurs in Ext^1;
tau(7)=11, so none occurs in Ext^2.                       (6)
```

Therefore the full canonical endpoint-homology owner matrix has a zero row
and is singular.  The fixed crossing pair refutes a universal owner-rank
theorem based on bar homology, not merely the proposal to stop at simple
`Ext^2`.

The scope is exact.  This does **not** refute the full normalized bar
**chain** complex, based torsion, or a determinant construction with extra
owner boundary maps: those retain contractible chain data rather than only
homology.  Such a mechanism remains open subject to presentation invariance,
unit-stabilization normalization, and proof that its determinant/minor sum is
the required unweighted owner indicator.  It also does not refute a different
nonhomological use of the actual category.

The paired experiment explicitly emits (5) on both fixed discriminators and
passes all thirteen locked checks.

## Proposed ledger changes

- Strengthen the row-69/O9 correction: because the Auslander algebra has
  global dimension at most two, all canonical positive bar homology is already
  `Ext^1+Ext^2`; crossing `599/6246` leaves owner `9` zero even after both.
- Mark a universal bar-**homology** owner-rank theorem as refuted by crossing.
  Keep a fully specified based bar-**chain** torsion/boundary mechanism open
  with the stated normalization requirements.
