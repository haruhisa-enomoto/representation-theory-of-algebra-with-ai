# One-socle factor hammock excess and boundary dominance

Date: 2026-08-22T07:02:43+09:00

Agent: Codex (GPT-5.6)

## Scope

Retain Claim 22's one-socle setup.  Thus `0 != w in rad A` spans a
one-dimensional two-sided ideal, `B=A/(w)`, `C=ind B`,
`D=ind A \ C`, and `K_D=(H_A^(-1))_(D,D)`.  For `X in D`, write

```text
u_X=|X_w|_oplus,                  v_X=|X/Xw|_oplus,
rho=u-1_D,                        lambda=v-1_D,
q=1^T K_D 1,                     a=u^T K_D 1,
b=1^T K_D v,                     sigma=u^T K_D v.
```

Here `X_w` is the maximal submodule annihilated by `w`, while `Xw` is
the image of the action of `w`.  Put

```text
d_X=dim_k Xw,                     z=d-1_D.
```

The factor category `Q=(A-mod)/[B-mod]` has indecomposables `D`, Hom
matrix `K_D^(-1)`, and mesh matrix `K_D`.  Let `P_Q` and `I_Q` be its
projective and injective vertices.  Its faithful represented and
corepresented hammock has unique unit defects at the ambient projective
`P=P_i` and injective `I=I_j`:

```text
K_D^T d=e_P,                      K_D d=e_I,              (1)
d_P=d_I=1.
```

This note separates the two residual signs in

```text
Delta_w=chi(A-mod)-chi(B-mod)
       =(q-a)+(sigma-b)=(q-b)+(sigma-a).                  (2)
```

## 1. Full defect pairs and weighted boundary conservation

Extend `d` by zero on `C`.  The action of `w in e_i A e_j` is induced by
the map between indecomposable projectives whose image is the simple
right ideal `kw`.  If

```text
P'=P_i/(kw),
```

then `P'` is indecomposable, belongs to `C`, and, for every module `X`,

```text
d_X=dim Hom_A(P_i,X)-dim Hom_A(P',X).                     (3)
```

Indeed, the difference is the rank of the restriction map to `kw`, which
is exactly the rank of the action `X(w)`.  Inverting the Hom matrix in
`(3)` gives the full covariant defect identity

```text
K_A^T d=e_P-e_(P').                                      (4)
```

The opposite-algebra dual gives an indecomposable `I' in C` and

```text
K_A d=e_I-e_(I').                                        (5)
```

In particular, both full defect vectors have total sum zero:

```text
d^T K_A 1=0,                       1^T K_A d=0.            (6)
```

Let `B^+` be the multiset of ambient AR arrows `Y->X` with `Y in C` and
`X in D`, and let `B^-` be the multiset of arrows `X->Y` with `X in D`
and `Y in C`.  Comparing the full and factor row and column sums in `(6)`
with `(1)` proves the two weighted conservation laws

```text
sum_(R in P_Q) d_R = sum_(Y->X in B^+) d_X,
sum_(R in I_Q) d_R = sum_(X->Y in B^-) d_X.              (7)
```

These identities explain a previously empirical feature of every computed
factor: the ambient boundary and the relative projective/injective boundary
have exactly the same hammock mass.  No matching of individual vertices is
asserted.

## 2. Exact factor-excess decomposition

Let `A_D` be the number of internal AR arrows of `D`, with multiplicity.
The projectives of `Q` are `P` together with the nonprojective `X in D`
for which `tau_A X in C`.  Claim 22's boundary-charge formula therefore
gives

```text
a=|B^+|-(|P_Q|-1).
```

Since the number of factor meshes is `|D|-|P_Q|`, it follows that

```text
q-a=2|D|-A_D-|B^+|-1
   =2|D|-1-#{ambient AR arrows with target in D}.         (8)
```

There is a source-dual formula

```text
q-b=2|D|-A_D-|B^-|-1
   =2|D|-1-#{ambient AR arrows with source in D}.         (9)
```

The positive hammock `d` sharpens `(8)`.  Put

```text
E_P=sum_(R in P_Q)(d_R-1),
E_+=sum_(Y->X in B^+)(d_X-1).
```

Expanding `(7)` shows

```text
a=1+E_P-E_+.                                              (10)
```

On the other hand, `(1)` and `d_P=1` give

```text
q-1=z^T K_D z,
q-1-E_P=sum_(X in D)(d_X-1)(indeg_D(X)-2).                (11)
```

Combining `(10)` and `(11)` yields the exact factor formula

```text
q-a
 = e^+(Q,d)+E_+,
e^+(Q,d)
 :=q-1-sum_(R in P_Q)(d_R-1)
  =sum_(X in D)(d_X-1)(indeg_D(X)-2).                     (12)
```

Dually, with

```text
E_I=sum_(R in I_Q)(d_R-1),
E_-=sum_(X->Y in B^-)(d_X-1),
```

one has

```text
q-b
 =e^-(Q,d)+E_-,
e^-(Q,d)
 :=q-1-E_I
  =sum_(X in D)(d_X-1)(outdeg_D(X)-2).                   (13)
```

Thus `e^+(Q,d)>=0` implies `q>=a`, and its dual implies `q>=b`.  The
quantity `e^+` is the exact thick analogue of the Ringel--Vossieck finite
hammock excess: in the classical finite hammock every projective hammock
value is one, whereas here the subtraction is the total excess hammock mass
on all relative projectives.

## 3. Exact correction-side Hall differences

Let

```text
E^+=P_Q\{P},                       E^-=I_Q\{I}.
```

The ambient weighted mesh formulas for the quotient adjoints are

```text
Delta_w=sum_(X in D) rho_X(outdeg_A(X)-2+[X injective]),
Delta_w=sum_(X in D) lambda_X(indeg_A(X)-2+[X projective]).
```

Subtracting the corresponding factor row/column formulas gives

```text
sigma-b
 =sum_(X->Y in B^-) rho_X-sum_(X in E^-) rho_X,           (14)

sigma-a
 =sum_(Y->X in B^+) lambda_X-sum_(X in E^+) lambda_X.     (15)
```

Consequently the correction signs are literal weighted Hall-dominance
problems.  For example, `(15)` follows if the multiset of incoming boundary
targets can be matched to the relative projective entries so that the
matched `lambda` never decreases.  Formula `(14)` is the source-dual target
needed with the first decomposition in `(2)`.

Unlike a targetwise sign assertion for the Schur matrix, `(14)`--`(15)`
retain the freedom to transport a charge through an essential rejective
ladder before matching it.  This is exactly where Iyama II's essential
left/right ladders and the quotient-closed convex geometry can enter.

## 4. Diagnostics and refuted strengthenings

The weighted conservation `(7)`, the direct inequality

```text
sum_(R in P_Q)(d_R-1)<=q-1,
```

and its formula `(11)` were checked in 201 one-socle factors: 134 records
from the mixed cyclic corpus, 31 non-thin S5 records, and 36 bipartite
`D_6,D_7,D_8,E_6,E_7,E_8` arrow deletions.  The incoming `lambda`
dominance suggested after `(15)` holds in all 134 mixed records for which
the full quotient-adjoint data are cached.

Two tempting strengthenings are false.

1. The bound `sum_(P_Q)(d_R-1)<=max d-1` fails in the symmetric S5 records
   `S5_11.12.32_rad3, w=c` and `S5_11.21.23_rad3, w=c`: the left side is
   four and `max d-1=2`.
2. Levelwise positivity

   ```text
   sum_(d_X>=t)(indeg_D(X)-2)>=0
   ```

   fails for the central-arrow factor `E8_bip, w=a2`; its successive level
   contributions are `-1,8,8,4`.  Only their weighted total in `(11)` is
   positive.  This is the same obstruction as in Claim 13's first-Betti
   formulation: branching at later levels compensates a one-middle deficit
   at an earlier level.

A radical-layer-slot probe also rules out a naive injection into distinct
global degrees.  In the two non-thin S5 controls, several relative-projective
radical layers collide in the same degrees.  A proof of `(12)` must therefore
use the complete eta/rejective-ladder complex, not one independent depth slot
per projective basis vector.

The diagnostics use AR knitting through the QPA Python binding over `GF(2)`
for S5 and the fields recorded by the mixed corpus; the backend is qpa-rust
commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  Their ignored artifacts
are

```text
.research-scratch/magnitude-module-categories/claude-layer-hammock/
  factor_width_boundary.py
  factor_width_boundary.json
  factor_level_mixed.py
  factor_level_mixed.json
  dynkin_bipartite_width.py
  dynkin_bipartite_width.json
  factor_radical_slots.py
```

## 5. Live proof frontier

The one-socle induction now has two precise intrinsic lemmas.

1. **Generalized hammock excess.**  Prove `e^+(Q,d)>=0` (or its dual) for
   the special finite factor tau-category `Q`.  This is structurally the
   same global branching-compensation problem as Claim 13, but it has the
   additional sincere represented/corepresented function `d`, unique unit
   defects, and the `mod_sp` realization of Iyama IV.
2. **Boundary dominance.**  Prove `(14)>=0` (or `(15)>=0`) by transporting
   each relative exit/entry through the quotient-closed essential rejective
   chain to a boundary arrow of at least the same adjoint multiplicity.

The diagonal Auslander-regular realization of `Q` is a promising way to
identify `e^+` as the Euler characteristic of an actual Hom/Ext complex.
Alternatively, the radical-layer hammock of the distinguished projective
unfolds `d`; its finite-hammock positivity must be compared with the
compression `(12)` without requiring levelwise positivity.

## Canonical implications

- Record the full defect-pair identities `(4)`--`(6)` and the resulting
  weighted boundary conservation `(7)` as proved.
- Replace the former width split by the exact generalized-hammock formulas
  `(12)`--`(13)` and record the failed maximum-width and levelwise variants.
- Record `(14)`--`(15)` as the exact correction-side Hall differences; the
  remaining inequalities themselves stay open.
