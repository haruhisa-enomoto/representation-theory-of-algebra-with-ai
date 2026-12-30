# Canonical action on the corrected dg Leavitt resolution

Date: 2026-08-31T08:45:20+09:00
Agent: codex

## Scope and verdict

Let `Lambda=E direct-sum J` be a finite-dimensional split basic algebra,
where `E=k^r`, and put `A=Lambda^op` to follow Keller's right-module
convention.  Let `L_mu` be the CKWW dg Leavitt algebra and let `P_mu` be the
corrected semi-free bimodule resolution constructed in the two preceding
campaign notes.

This note proves claim 4, with status `proved/agent`: the linear coefficient
of the primitive-twisted relative `B_infinity` morphism is a quasi-isomorphism
and induces Keller's specified canonical map under

```text
S_dg(A) ~= per_dg(L_mu).
```

The repair does not assert that the original bar representative of Keller's
action and `F_1^mu` are equal as graded maps.  That was the invalid step found
by the first-reader mathematical audit.  Instead, Keller's action is computed
on the certified semi-free resolution `P_mu`; its two cell components agree
with the small comparison `rho`.  Precomposition with the dg bar projection
then preserves the derived class.

## 1. The deformed small cochain model

Let

```text
pi:Bar_E(L_mu) -> P_mu
```

be the unchanged surjective dg quasi-isomorphism.  The semi-free proof gives
a dg section and deformation retract, so precomposition is a homotopy
equivalence

```text
pi^*:Hom_(L_mu^e)(P_mu,L_mu)
      -> Hom_(L_mu^e)(Bar_E(L_mu),L_mu).                  (1.1)
```

As a graded module, the small Hom complex is still

```text
W=Z_E(L_mu) direct-sum s^(-1)Z_E(L_mu),                  (1.2)
```

given by evaluation on the generators `v in P_0` and `u in P_1`.
The square-zero path formulas define the same graded isomorphism

```text
rho:C_sg,R,E^*(Lambda,Lambda)^op -> W.                   (1.3)
```

The primitive-twisting construction gives a cochain map

```text
F_1^mu=pi^* rho.                                          (1.4)
```

The map `pi^*` is injective already on cochains because `pi` is surjective.
Since both `F_1^mu` and `pi^*` commute with the deformed differentials,
(1.4) implies that `rho` does as well.  Thus (1.3) is a chain-complex
isomorphism for the corrected small differential.

It follows immediately from (1.1)--(1.4) that `F_1^mu` is a
quasi-isomorphism.  This conclusion no longer uses Keller's invertibility
theorem and is therefore independent of the canonicality argument below.

## 2. How the canonical action is represented on `P_mu`

Keller sends a singular bimodule class to its derived tensor action and then
passes that action through the dg quotient defining `S_dg(A)`.  Restrict the
resulting coherent natural transformation, in the CKWW singular-Yoneda
model, to the compact generator `E`.  CKWW identify its dg endomorphism
algebra with `L_mu^op`.  After the standard opposite reversal, the resulting
Hochschild class lies in

```text
HH^*(L_mu)=H^* Hom_(L_mu^e)(P_mu,L_mu),                  (2.1)
```

where (2.1) is valid because `P_mu` is semi-free.

A map from the two-term diagonal resolution is determined by two pieces:

1. its value on `v`, the object component of the natural transformation at
   `E`; and
2. its value on `u`, the homotopy component enforcing naturality with
   respect to the generating Leavitt morphisms.

These are exactly the two components computed in the square-zero proof.  The
point requiring verification is that their derivation there did not use
`J^2=0`.

## 3. The two components for arbitrary multiplication

Choose bases of the spaces `e_j J e_i` and use the associated enlarged
quiver.  The relative singular cochains have the same path basis as in the
square-zero model.  Write `w` for the Leavitt word associated by the CKWW
tensor--Hom map to a basis cochain.

For an `E`-output cochain, restriction of the tensor action to the object `E`
is multiplication by `w`; its stabilization homotopy component is zero.
Thus its small representative has

```text
v |-> w,                    u |-> 0.                      (3.1)
```

This is exactly its value under `rho`.

For a `J`-output cochain, the object component is zero.  The homotopy
component comes from the cone used to invert noncommutative-form
stabilization.  CKWW construct this cone for an arbitrary extension
`E->Lambda`, not only for a square-zero extension.  Their degree `-1` map

```text
kappa_X(a tensor x,0)=s overline(a) tensor x
```

satisfies

```text
delta(kappa_X)=pr-theta_X(m_X,0),                         (3.2)
```

and its external component is

```text
delta_ex(kappa_X)
 (s overline(alpha) tensor (a tensor x,0))
   =-s overline(alpha) tensor ax.                         (3.3)
```

Equations (3.2)--(3.3) include the actual multiplication of `Lambda` in
their differential and action.  They therefore remain valid for arbitrary
`mu`.

Take `X=E`.  Under CKWW's explicit dg isomorphism

```text
End_SY(E)=L_mu^op,
```

stabilization inserts the Casimir element and the remaining tensor--Hom
contractions multiply to the word `w`.  The sign and ordering calculation
from the audited square-zero case is unchanged, because `mu` changes only
the differential, not the grading, tensor order, or opposite reversal.
Equation (3.3) gives

```text
D(alpha)=-alpha u |-> -alpha w                           (3.4)
```

for every primal radical generator `alpha`.

The values (3.4) determine the value on `u`.  Indeed,

```text
sum_i f_iD(m_i)=-sum_i f_i m_i u=-u,
```

so (3.4) and the Casimir relation imply

```text
u |-> w.                                                  (3.5)
```

The object component for a `J`-output cochain is zero.  Hence (3.5) is again
exactly the value prescribed by `rho`.

The `E`- and `J`-output cochains span every form stage and the formulas
commute with stabilization.  Therefore the representative of Keller's
restricted tensor action in the small complex (2.1) is `rho` on every
cochain.

CKWW's proof that `End_SY(E)=L_mu^op` is a dg-algebra isomorphism checks both
parts of the differential: `partial_+` is dual to radical multiplication,
and `partial_-` is recovered from the nontrivial action on noncommutative
forms.  Thus no square-zero differential has been imported into this
component comparison.

## 4. Passage back to Hochschild cochains

By Section 3, a cocycle `z` in the relative singular complex has Keller
action represented on `P_mu` by `rho(z)`.  Under the derived identification
between the small resolution and the bar resolution, the same class is
represented by

```text
pi^*rho(z)=F_1^mu(z).
```

Consequently

```text
H(F_1^mu)=Phi_A                                             (4.1)
```

after the CKWW dg Morita equivalence and the fixed opposite conventions.
Together with Section 1, this proves both canonicality and quasi-isomorphism
of the linear coefficient.

The reverse section from the preceding note also shows explicitly why the
old and new bar representatives need not be equal: they are related by the
bar deformation-retract homotopy.  The proof uses equality only in the small
semi-free model, where the two cell components exhaust the resolution.

## Source locators

- CKWW, arXiv:2109.11278v3, TeX lines 1378--1465: noncommutative forms and
  the cone homotopy (3.2)--(3.3), for a general algebra extension.
- CKWW, arXiv:2109.11278v3, TeX lines 1604--1711: the explicit dg-algebra
  isomorphism `End_SY(E)=L_mu^op`, including the checks of `partial_+` and
  `partial_-`.
- Keller, arXiv:1809.05121v10, TeX lines 627--663: derived tensor action,
  quotient by the null subcategory, and passage to the dg singularity
  category.
- [Split square-zero canonical-action calculation and sign
  audit](2026-08-07-212655-split-action-and-separability-boundary.md).

## Canonical implications

- Claim 4 is now `proved/agent`.
- For every split basic finite-dimensional algebra, the relative
  primitive-twisted `B_infinity` morphism is a quasi-isomorphism and its
  linear coefficient induces Keller's canonical map.
- The first-reader deformation gap is repaired at its cause: the corrected
  small resolution is semi-free, and canonicality is computed there before
  returning to the bar complex.
- Completion of the exact campaign target now requires assembly with, and a
  fresh audit of, the split relative-to-absolute normalization.
