# Primitive twisting removes the apparent higher-Taylor obstruction

Date: 2026-08-07T01:15:34+09:00
Agent: codex

## Scope and status

This note corrects the first deformation audit for Keller's
singular-Hochschild conjecture and records a new proof mechanism. It does
not yet prove `KSHC_all`. What is proved below is the primitive-twisting
lemma and its application to the known Chen--Li--Wang comparison at the
level of actual `B_infinity` morphisms. Two load-bearing points remain for
the full conjecture:

1. extend the radical-square-zero comparison from split quiver algebras to
   an arbitrary separable semisimple quotient in a basis-free form; and
2. identify the cohomology morphism of the twisted comparison with Keller's
   canonical `Phi`, rather than only obtaining an abstract isomorphism.

The earlier concern that the higher Taylor terms
`Phi_r(mu,...,mu)` change the target differential was based on the wrong
kind of twisting. Those terms govern `A_infinity` Maurer--Cartan twisting.
The multiplication deformation here is a primitive Maurer--Cartan element
in the dg bialgebra defining a `B_infinity` algebra, and a bialgebra
morphism sends a primitive through its linear component only.

## The primitive-twisting lemma

Use the standard equivalence between `B_infinity` algebras `V` and dg
bialgebra structures

```text
(T^c(sV), Delta, D, star)
```

on the cofree conilpotent tensor coalgebra. Let `a in sV` be a homogeneous
primitive element of degree one satisfying

```text
D(a) + a star a = 0.                                      (1)
```

Then

```text
D^a = D + [a,-]_star                                      (2)
```

is again a bialgebra differential. Indeed, commutation with a primitive is
both a derivation and a coderivation, and a direct calculation gives

```text
(D^a)^2 = [D(a)+a star a,-]_star = 0.
```

This calculation does not require division by two, so it is valid in every
characteristic.

Now let

```text
F: T^c(sV) -> T^c(sW)
```

be a dg-bialgebra morphism corresponding to a possibly non-strict
`B_infinity` morphism `(F_1,F_2,...)`. Since `a` is a tensor of length one,
the coalgebra map satisfies

```text
F(a) = s F_1(s^-1 a).
```

Put `b=F(a)`. Multiplicativity and compatibility with `D` give (1) for
`b`, and

```text
F D^a = D^b F.                                             (3)
```

Thus the *same* bialgebra map is a `B_infinity` morphism between the two
primitive twists. In particular, no sum of the higher Taylor components
`F_r(a,...,a)` occurs in (3). Such a sum appears when a group-like
`A_infinity` Maurer--Cartan element is transported, not when the bialgebra
differential is conjugated by a primitive.

For a brace `B_infinity` algebra, the corestriction of `[a,-]_star` changes
all operations obtained by inserting the distinguished cochain `a`. When
`a` is an associative multiplication perturbation, this changes the
Hochschild differential and cup product exactly from those of `m` to those
of `m+a`, while leaving the brace product itself fixed. When `a` is a
unary derivation, it adds the corresponding internal differential to the
Hochschild differential. These assertions follow immediately by
corestricting (2) to tensor lengths one, two, and higher.

## Application to a split finite-dimensional algebra

Let `Lambda` be split basic, let `E=Lambda/rad(Lambda)=k^Q_0`, put
`J=rad(Lambda)`, and choose the Wedderburn splitting
`Lambda=E direct-sum J`. Let

```text
Lambda_0 = E direct-sum J,       J^2=0,
mu: J tensor_E J -> J,           mu(x,y)=xy in Lambda.
```

The underlying graded spaces of the relative singular cochain complexes
of `Lambda_0` and `Lambda` are canonically the same. Wang's circle and
brace operations use only insertion, the projection to `Lambda/E=J`, and
the tensor identifications. The differential and cup product are obtained
by inserting the multiplication cochain. Consequently

```text
C_sg,E(Lambda) = C_sg,E(Lambda_0)^mu.                      (4)
```

This is also visible in Wang, arXiv:1801.07990v1, TeX lines 683--701 and
948--970: the differential is `[multiplication,-]` and the opposite cup
product is `multiplication{-, -}`.

Let `Q` be the radical quiver whose arrow space is the whole `E`-bimodule
`J`, and let `L=L(Q)` initially have zero differential. Chen--Li--Wang,
arXiv:2007.06895v3, construct the zigzag

```text
C_sg,E(Lambda_0)
  <-strict-> C_sg(Q)
  ->strict  C_hat(L)
  ->(Phi_1,Phi_2,...) C_E(L,L),                            (5)
```

up to the recorded opposite/transpose identifications. The last arrow is
a non-strict `B_infinity` quasi-isomorphism. For the multiplication
element `mu`, Chen--Keller--Yu Wang--Zhengfang Wang,
arXiv:2109.11278v3, TeX lines 1843--1858, check that the linear dg-Lie map
underlying (5) sends `mu` to the derivation `partial` defining the dg
Leavitt algebra associated to `(J,mu)`:

```text
Phi_1(mu) = partial.                                       (6)
```

Apply the primitive-twisting lemma to every arrow of (5). Equations
(4)--(6) give an actual zigzag of `B_infinity` morphisms

```text
C_sg,E(Lambda)  ~~~>  C_E((L,partial),(L,partial)).        (7)
```

The nonzero higher terms in the test algebra `k[x]/(x^3)` therefore do not
alter `partial`: they are Taylor components of the morphism, not components
of the transported primitive. This is the correction to the preceding
audit.

At this point (7) is a morphism statement. To call every arrow a
quasi-isomorphism after twisting still needs either a filtered perturbation
argument or identification of the induced map with Keller's canonical
graded isomorphism. The latter is preferable because it also supplies the
canonicality required by `KSHC_all`.

## Full-scope extension under audit

For a general separable semisimple `E`, the quiver formulas in (5) have a
basis-free candidate. For the finite projective left `E`-module `J`, write
`J^*=Hom_E(J,E)` and let

```text
c in J^* tensor_E J
```

be the Casimir element corresponding to `id_J`. The Cohn and Leavitt
relations, the small two-term Leavitt bimodule resolution, and all
insertion formulas in Chen--Li--Wang can be written using only evaluation
and `c`. The general dg Leavitt construction already uses exactly this
notation in arXiv:2109.11278v3, TeX lines 300--430 and 432--580.

The next audit is therefore precise:

- construct the relative radical-square-zero comparison over `E` using
  evaluation and the Casimir element;
- check the `B_infinity` identities after a finite separable splitting
  extension, where the construction becomes the matrix-Morita version of
  the quiver calculation;
- trace its linear component through the singular Yoneda generator `E` and
  verify that on cohomology it is Keller's `H` followed by `p^*`.

If these checks pass, Keller's graded theorem supplies the
quasi-isomorphism of the twisted linear component and completes
`KSHC_all`; no convergence of the higher Taylor series is needed.

## Sources and exact locators

- Zhengfang Wang, arXiv:1801.07990v1, TeX lines 408--543 for the singular
  complex and singular-Hochschild identification; lines 683--701 for the
  differential as a bracket with multiplication; lines 920--970 for braces
  and the cup product as multiplication insertion.
- Xiao-Wu Chen, Huanhuan Li, Zhengfang Wang,
  arXiv:2007.06895v3, TeX lines 284--305 and 3479--3488 for (5), lines
  3768--3835 for the small-to-bar deformation retract, lines 3933--4055
  for the Taylor components, and lines 4088 onward for the `B_infinity`
  verification.
- Xiao-Wu Chen, Bernhard Keller, Yu Wang, Zhengfang Wang,
  arXiv:2109.11278v3, TeX lines 300--430 for the basis-free Leavitt algebra,
  lines 432--580 for its differential, lines 1734--1810 for the dg
  singularity model, and lines 1843--1858 for (6).
- Bernhard Keller, arXiv:1809.05121v10, TeX lines 270--390 for the canonical
  comparison and conjecture and lines 500--817 for the construction of the
  graded comparison.
