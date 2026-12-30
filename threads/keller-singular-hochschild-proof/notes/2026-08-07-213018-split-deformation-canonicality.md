# Canonicality survives the radical-multiplication twist in the split case

Date: 2026-08-07T21:30:18+09:00
Agent: codex

## Statement

Let `Lambda` be a finite-dimensional split basic algebra over a field `k`,
write

```text
Lambda=E direct-sum J,       E=k^r,
```

and use Keller's right-module convention by putting `A=Lambda^op`.  Let
`L_mu` be the dg Leavitt algebra of `(J,mu)`, where

```text
mu:J tensor_E J -> J
```

is multiplication in `Lambda`.  The linear coefficient of the primitive-
twisted `B_infinity` morphism

```text
F^mu:C_sg,R,E(Lambda)^opp -> C_E(L_mu)
```

induces Keller's canonical graded comparison after the CKWW equivalence

```text
S_dg(A) ~= per_dg(L_mu).
```

This is `proved/agent`.  It closes the canonical-action obligation for all
split basic finite-dimensional algebras.  It does not supply the nonsplit
separable comparison.

## 1. The two multiplications as primitive twists

Let `R=E direct-sum J` have square-zero radical.  The relative singular
cochain complexes of `R` and `Lambda` have the same underlying graded
vector space.  Their brace insertions and stabilization maps depend only on
the `E`-bimodule `J`; inserting the multiplication changes the differential
and cup product.  Thus

```text
C_sg,R,E(Lambda)^opp=(C_sg,R,E(R)^opp)^mu.                (1.1)
```

The underlying graded Leavitt algebra `L_E(J)` is also independent of
`mu`.  The multiplication changes its differential from zero to `partial`.
The primitive-twisting lemma (claim 2) and the CKWW calculation
`F^0_1(mu)=partial` give

```text
C_E(L_mu)=C_E(L_E(J))^partial                             (1.2)
```

and the same dg-bialgebra map defines `F^mu`.  In particular,

```text
F^mu_1=F^0_1                                               (1.3)
```

as a graded map.

## 2. The canonical tensor action is the same graded map

It remains to check that Keller's representative-level tensor action also
has the same graded formula before and after the twist.  This is a direct
feature of the relative bar/Yoneda models, not a deformation-theoretic
assumption.

The relative bar terms for both algebras have underlying `E`-bimodules

```text
(sJ)^tensor_E n,
```

and the relative singular cochain spaces are

```text
Hom_(E-E)((sJ)^tensor_E(m+p),(sJ)^tensor_E p tensor_E(E+J)).
```

Only their differentials contain `mu`.  The finite-stage tensor action of a
cochain, tensor--Hom adjunction at the generator `E`, and stabilization by
`1_(sJ) tensor -` are the same graded maps for `R` and `Lambda`.

On the target side, CKWW's isomorphisms `widetilde psi_p` (arXiv:
2109.11278v3, TeX lines 1621--1654) identify these operations with the same
underlying graded Leavitt algebra `L_E(J)`.  Their formulas use `mu` only
when checking the differential (TeX lines 1696--1710).  Likewise, the cone
homotopy

```text
kappa_X(a tensor x,0)=s a tensor x
```

used to invert the stabilization has the same underlying graded formula;
`mu` changes the differential in its identity, not `kappa_X` itself.

For `R`, claim 3 checks the two possible output summands of a singular
cochain:

```text
E-output:  the object component is the corresponding Leavitt word;
J-output:  the object component is zero and
           h_(f,1)(s alpha)=-alpha u.                     (2.1)
```

These cochains form a basis after choosing bases of the spaces `e_jJe_i`.
Every operation used to obtain (2.1) is one of the graded operations just
listed.  Hence (2.1), and therefore the entire graded linear coefficient,
is unchanged for `Lambda`.  Combining this with (1.3) gives

```text
K^gr_Lambda=F^mu_1                                      (2.2)
```

where `K^gr_Lambda` denotes Keller's finite-stage tensor action after
restriction to `E` and the CKWW Leavitt model.

## 3. Passage to cohomology

Equation (2.2) is an equality of graded representative formulas.  The
primitive-twisting identity makes its right side a cochain map for the
deformed differentials.  The left side is precisely the representative
whose class Keller defines by applying `H=F^!G^*` and then `p^*`: `H` is
derived tensor action on modules, restriction to `E` is the tensor--Hom
step above, and CKWW identifies the quotient with `per_dg(L_mu)`.

It follows that

```text
H(F^mu_1)=Phi_K                                           (3.1)
```

under the standard transpose/opposite and dg Morita identifications.  No
invertibility theorem is used to identify the map.  Keller's smoothness
theorem may therefore be applied afterward: `Phi_K` is an isomorphism, so
`F^mu_1` is a quasi-isomorphism.

Thus the relative primitive-twisted comparison is a `B_infinity`
quasi-isomorphism inducing Keller's canonical map for every split basic
finite-dimensional algebra.

## Scope boundary

The argument is relative to `E=k^r`.  For a nonsplit separable quotient, the
basis-free Leavitt construction still exists and primitive twisting still
works, but two descent operations remain:

1. identify the basis-free radical comparison with the split comparison
   after scalar extension and Morita reduction; and
2. compare relative singular cochains with Wang's absolute complex by a
   homotopy-coherent map.  A strict map built from a separability section is
   impossible, as shown in
   [`2026-08-07-212655-split-action-and-separability-boundary.md`](2026-08-07-212655-split-action-and-separability-boundary.md).

## Canonical implications

- The canonical-action square is no longer an open obligation in the split
  basic case, including nonzero radical multiplication.
- The linear coefficient is a quasi-isomorphism in the split basic case by
  Keller's already-proved graded theorem.
- `KSHC_all` remains open only at the arbitrary-separable descent and
  relative-to-absolute `B_infinity` comparison.
