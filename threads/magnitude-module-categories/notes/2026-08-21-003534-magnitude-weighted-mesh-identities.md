# Top--socle weighted mesh identities for magnitude

Date: 2026-08-21T00:35:34+09:00
Agent: Codex (GPT-5)

## Statement

Let `Lambda=kQ/I` be a representation-finite bound path algebra of rank `n`,
in the unvalued Auslander--Reiten-quiver conventions of
Børve--Horiatakis--Kalck.  Let `ell` be the number of irreducible arrows whose
target is projective.  For a nonprojective indecomposable `X`, write

```text
alpha(X) = number of indecomposable middle summands in the AR sequence ending X,
t(X)     = composition length of top X,
u(X)     = composition length of soc(tau X).
```

Then

```text
sum_X t(X)(2-alpha(X)) = ell
sum_X u(X)(2-alpha(X)) = ell.                         (1)
```

Since the source formula is

```text
chi(Lambda-mod)-n = sum_X (2-alpha(X))-ell,
```

equations (1) imply the dual exact reductions

```text
chi(Lambda-mod)-n
  = sum_X (t(X)-1)(alpha(X)-2)
  = sum_X (u(X)-1)(alpha(X)-2).                       (2)
```

Every sum is over the nonprojective indecomposables.

## Proof

Index the indecomposable modules and let

```text
H_{XY}=dim_k Hom_Lambda(X,Y).
```

The inverse `Phi=H^{-1}` is the Auslander--Reiten mesh matrix.  A
nonprojective column indexed by `X` has column sum `2-alpha(X)`: its positive
terms are `X` and `tau X`, and its negative terms are the indecomposable
middle summands of the almost-split sequence.  A projective column indexed by
`P` has column sum `1-d^-(P)`, where `d^-(P)` is the number of irreducible
arrows ending at `P`.

Let `s` be the indicator column of the simple modules.  Then `t=Hs`, because
the `X`-entry of `Hs` is the dimension of the maps from `X` to the direct sum
of the simples, hence the composition length of `top X`.  Therefore
`Phi t=s`.  Multiplication by the all-ones row gives

```text
n = 1^T Phi t.
```

Every indecomposable projective has simple top, so its `t`-entry is one.  The
projective-column contribution to the right-hand side is

```text
sum_P (1-d^-(P)) = n-ell.
```

The remaining columns therefore give the first identity in (1).

The row argument is dual.  If `u_Y` is the composition length of `soc Y`,
then `u^T=s^T H`, so `u^T Phi=s^T`.  The row sum at a noninjective `Y` is
`2-d^+(Y)`, and at an injective `I` it is `1-d^+(I)`.  Indecomposable
injectives have simple socle.  Thus

```text
sum_{Y noninjective} u_Y(2-d^+(Y)) = ell',
```

where `ell'` counts arrows starting at injectives.  Translation gives a
bijection between arrows ending at nonprojectives and arrows starting at
noninjectives, so subtracting from the total arrow count shows `ell'=ell`.
Finally, `Y=tau X` identifies noninjectives with nonprojectives and the
translation-quiver axiom gives `d^+(tau X)=alpha(X)`.  This proves the second
identity in (1).  Subtracting either identity from the unweighted source
formula gives (2).

## Consequence and limitation

Conjecture A is equivalent to nonnegativity of either weighted sum in (2),
with equality exactly when `beta(Lambda)<=2`.  This is a useful exact
reduction, but not a termwise proof: concrete representation-finite algebras
have meshes with `alpha(X)=1` and `t(X)>1`, so negative local terms genuinely
occur and require global compensation.

## Source locator

The conjecture and the unweighted magnitude formulas are in
`magnitude.tex`,
TeX lines 201--207, 327--390, and 493--522.

## Canonical implications

- This is Claim 1 in the dedicated magnitude thread.
- The active proof problem is reduced to a global branching/merger inequality
  for the dual top and translated-socle hammock coverages.
