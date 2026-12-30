# Finite-dual Koszul--Moore action repair

Date: 2026-08-31T19:27:11+09:00
Agent: codex

## Scope and status

Let `Lambda=E direct-sum J` be a finite-dimensional split basic algebra over
an arbitrary field, with `E=k^r`, and retain the actual multiplication

```text
mu:J tensor_E J -> J.
```

Put `A=Lambda^op`, so that Keller's right `A`-modules are left
`Lambda`-modules.  Let

```text
C=Lambda^vee=E direct-sum J^vee,
T=Omega_E(C),
L=L_mu.
```

The preceding category-Morita repair proved that restriction of Keller's
category diagonal to the selected generator, followed by the quotient, is
the Koszul--Moore diagonal

```text
Q_L=L tensor_tau C tensor_tau L.
```

The fresh audit accepted that statement but found no finite-stage map taking
a bimodule cochain `z` through Keller's `H=F^!G^*` to a map on `Q_L`.  This
note supplies that map.  The essential move is to replace a closed Wang
cochain by its finite bar-syzygy map, take finite duals, and then apply the
enveloping Koszul--Moore functor.  This converts Keller's right-adjoint
action into an ordinary twisted cotensor--tensor mate before localization.

No ordinary or derived tensor product involving the acyclic object kernel
`U_L` occurs.  Nor is a Yoneda-category morphism substituted for a bimodule
cochain.

This is a frozen candidate proof of the remaining strong-canonicality step.
Under the owner's gate, claim 6 and the campaign remain open until a fresh
independent mathematical audit returns `PASS`.

## 1. A finite-stage representative of a singular cochain

Write the normalized relative bar terms as

```text
B_q=Lambda tensor_E (sJ)^tensor q tensor_E Lambda
```

and write `Omega_sy^q` for the `q`th relative bar syzygy, with Wang's
suspension convention.  Thus there are exact bar-syzygy sequences

```text
0 -> s^(-1)Omega_sy^(q+1) -> B_q -> Omega_sy^q -> 0.     (1.1)
```

Every term in (1.1) is finite dimensional.  A relative right singular
cochain at form stage `p` has the form

```text
z:(sJ)^tensor n -> (sJ)^tensor p tensor_E Lambda,
d=n-p.                                                    (1.2)
```

If `z` is closed, its bimodule extension on `B_n` vanishes on the image of
the next bar differential.  It therefore induces the actual homogeneous
bimodule map

```text
bar(z):Omega_sy^n -> Omega_sy^p                           (1.3)
```

of total degree `d`.  This is Wang's finite-stage map: its composite with
`B_n->Omega_sy^n` is the bimodule extension of (1.2).  A coboundary factors
through `B_(n-1)`.  Wang's stabilization sends (1.3) to the canonical lift
through the next two sequences (1.1).  Consequently the stable class of
`bar(z)` is precisely the singular bimodule class represented by `z`.

This step is important for the comparison below.  We apply the functors to
the bimodule map (1.3), not to a morphism in the Yoneda category bearing the
same coordinates.

## 2. The tensor--cotensor mate before localization

Finite duality converts a right action of `Lambda` into a coaction of
`C=Lambda^vee`.  On bimodules it converts the diagonal `A` into the
`C`-bicomodule diagonal, with the fixed source transpose and opposite.  In
particular, (1.3) becomes the genuine bicomodule map

```text
D bar(z):D Omega_sy^p -> D Omega_sy^n                    (2.1)
```

of degree `d`.

Let `K` be the Koszul--Moore functor for the universal acyclic twisting
cochain `tau:C->T`.  Its enveloping version is

```text
K^e(M)=T tensor_(tau) M tensor_(tau) T.                  (2.2)
```

It is a dg functor on bicomodule maps.  In particular,

```text
K^e(C)=Q_T=T tensor_tau C tensor_tau T.                  (2.3)
```

We now record why (2.2) computes Keller's restricted action, rather than a
second map with the same diagonal object.

### Lemma 2.1 (finite tensor--cotensor mate)

Let `a:X->Y` be a homogeneous map of finite `A`-bimodules and let `M,N` be
bounded finite modules, replaced by their relative bar resolutions.  Under
finite duality, the morphism of category bimodules

```text
RHom_A(M,N tensor_A^L X)
   -> RHom_A(M,N tensor_A^L Y)                            (2.4)
```

induced by `1_N tensor a` is taken to the morphism induced by the
bicomodule map `Da:DY->DX`.  After the Koszul--Moore equivalence, this is
the morphism obtained by applying `K^e(Da)`.

#### Proof

Use the relative bar resolution for `M,N,X,Y` and the cofree resolution for
their finite duals.  On one homogeneous cell the comparison is the ordinary
evaluation identity

```text
<D(1_N tensor a)(lambda), n tensor x>
 =(-1)^(|a||lambda|)<lambda,n tensor a(x)>.              (2.5)
```

The balanced quotient defining `N tensor_A X` is dual to the equalizer
defining the corresponding cotensor product.  Hence (2.5) identifies the
whole bar complex for (2.4) with the cofree-bicomodule complex for `Da`.
The relative bar differential and the cofree differential correspond
termwise: their internal faces are respectively multiplication and the
dual comultiplication, and their two external faces are the two action and
coaction terms.

The enveloping twisting differential in (2.2) is the sum of those two
coaction terms and the differential dual to multiplication.  Thus (2.5)
intertwines the differentials and compositions, not just the underlying
graded cells.  Conilpotence of `C` makes every value of the twisting
differential a finite sum.  This proves the assertion on the chosen
bar/cofree replacements, hence in the derived and coderived categories.
`square`

Keller's formula is

```text
H(X)(M,N)=RHom_A(M,N tensor_A^L X).                      (2.6)
```

Lemma 2.1 therefore gives a natural chain model of the restriction of
`H(a)` after the finite-dual/Koszul--Moore equivalence.  On projective bar
cells it is also the evaluation model of Keller's canonical
`F^*G^*->F^!G^*`; the comparison is invertible there.  Passing to the
cofree totalization is exactly the right-adjoint totalization.  It is not
replaced by ordinary tensor with `U_L`.

The main CKWW equivalence and the Koszul--Moore equivalence used here are
the same selected equivalence.  Indeed, on every object and every Yoneda
morphism their comparison is the previously established signed
tensor--Hom map `chi`, and stabilization on both sides inserts the same
coevaluation.  Thus Lemma 2.1 computes the lower-left functor in the
accepted category-Morita square.

## 3. The finite-stage map on the localized diagonal

For `q>=0`, put

```text
S_q=L tensor_T^L K^e(D Omega_sy^q) tensor_T^L L.         (3.1)
```

In (3.1) use the cofree bicomodule resolutions from Lemma 2.1.  Their
twisted tensors are relative semi-free, so the displayed derived tensors
are represented by the corresponding ordinary tensors on those chosen
models.  No unqualified ordinary tensor with an acyclic kernel is used.

Dualizing (1.1), applying (2.2), and extending along `T->L` gives a
triangle whose middle term is the image of `D B_q`.  The latter is a
cofree `C^e`-bicomodule.  It is the finite-dual image of a projective
`A^e`-bar cell, so its category bimodule factors through the perfect
subcategory.  It is therefore killed by the quotient.  Equivalently, its
Koszul--Moore image is built from the `T`-module `E`, which is killed by the
derived localization `T->L`.

It follows that the finite dual of the iterated Wang stabilization gives a
canonical isomorphism

```text
b_q:S_q -> S_0                                             (3.2)
```

in `D(L^e)`.  At `q=0`, finite duality identifies `D Lambda` with the
coalgebra diagonal `C`, so (2.3) gives

```text
S_0=Q_L.                                                   (3.3)
```

The chain representative of (3.2) is specified, not merely chosen in the
derived category.  In the main CKWW model the undualized connecting map is
the natural transformation `theta`.  Its inverse is the roof through
`Cone(i_X)`, with maps `(m_X,0)` and `pr`.  CKWW's degree `-1` map

```text
kappa_X(a tensor x,0)=s overline(a) tensor x,
kappa_X(0,s overline(b) tensor y)=0                       (3.4)
```

satisfies

```text
delta(kappa_X)=pr-theta_X odot (m_X,0).                  (3.5)
```

We use the finite dual of this roof for `b_q` and (3.4)--(3.5) for
`b_q^(-1)`.  Thus the homotopy entering the reduced-cell calculation below
is the actual connecting isomorphism in (3.2).

For a closed cochain (1.2), define

```text
Gamma_p(z)
 =epsilon_Q[d] b_n K^e(D bar(z)) b_p^(-1)
 :Q_L=S_0 -> L[d],                                        (3.6)
```

where `epsilon_Q:Q_L->L` is the twisting augmentation.  Every arrow in
(3.6) has now been defined at the finite stage `p`: `bar(z)` is (1.3),
`K^e` is (2.2), and the connecting maps use (3.4).  Lemma 2.1 and the
category-Morita square prove

```text
[Gamma_p(z)]=the CKWW-Morita restriction of Keller's p^*H([z]). (3.7)
```

Stabilizing `z` replaces (3.6) by the same composite with `p,n` both
increased by one.  Naturality of the exact sequences (1.1) cancels the new
`b` factors.  Hence (3.6) depends only on the singular class.

## 4. Evaluation on the two Koszul--Moore cells

Choose bases only to display the finite evaluation in (3.6).  Suppose a
basis cochain is supported on the input

```text
s alpha_n tensor ... tensor s alpha_1
```

and has output

```text
(-1)^sigma s beta_p tensor ... tensor s beta_1 tensor beta_0,
sigma=dp+d(d+1)/2.                                       (4.1)
```

After the fixed source transpose, tensor-word reversal, and
arrow--ghost conjugation, put

```text
w_0=beta_1^*...beta_p^* alpha_n...alpha_1
```

when `beta_0` lies in `E`, and put

```text
w_1=beta_0^*beta_1^*...beta_p^* alpha_n...alpha_1
```

when `beta_0` lies in `J`.

We evaluate (3.6) before applying the isomorphism `Q_L~=P_mu`.
Finite duality and (2.2) give the following contributions:

1. the `n` input matrix coefficients give
   `alpha_n...alpha_1`;
2. the `p` form outputs give `beta_1^*...beta_p^*`;
3. an `E` terminal output evaluates on the coradical cell of `C`;
4. a `J` terminal output is curried through the coevaluation

   ```text
   coev_J(1)=sum_i m_i tensor f_i,                       (4.2)
   ```

   and therefore contributes `beta_0^*`; the reduced diagonal cell
   `f in J^vee` remains the final right factor.

This is a direct evaluation of `K^e(D bar(z))`, not an evaluation of a
Yoneda morphism.  It gives

```text
E output: Gamma_p(z)(1 tensor e tensor 1)=w_0,
          Gamma_p(z)(1 tensor f tensor 1)=0;

J output: Gamma_p(z)(1 tensor e tensor 1)=0,
          Gamma_p(z)(1 tensor f tensor 1)
             =-(-1)^d w_1 f.                            (4.3)
```

Here is the sign check in (4.3).  The signs in (4.1), finite transpose, and
word reversal are exactly the signs in the already checked tensor--Hom
coordinates.  Form stabilization contributes no new sign because the signs
before and after insertion of (4.2) differ by the degree already present in
the CKWW composition rule.  The only new homotopy is the specified inverse
of `b_p`.  The external component of (3.5) is

```text
delta_ex(kappa_X)
 (s alpha tensor (a tensor x,0))=-s alpha tensor ax,     (4.4)
```

which supplies the outer minus sign.  Crossing the reduced degree-one cell
with a map of degree `d` supplies `(-1)^d`.  Thus (4.3) follows.  In the
corrected small resolution, the same check is

```text
Theta(s d_univ(f))=-u f,
D(alpha)=-alpha u |-> -alpha w_1,                        (4.5)
```

which gives the identical sign.

The actual radical multiplication has not been discarded from (4.3).
It is dual to the reduced coproduct on `C`, hence occurs in the differential
of (2.2) and of `Q_L`.  Equality (2.5) proves compatibility with those
terms.  Formula (4.3) describes only the underlying cell evaluation; its dg
identity is inherited from the actual bicomodule map `D bar(z)`.

The signed small map `rho_mu(z):Q_L->L[d]` is defined by the values (4.3).
Therefore

```text
[Gamma_p(z)]=[rho_mu(z)] in Hom_D(L^e)(Q_L,L[d])         (4.6)
```

for every cocycle `z`.  Equality on non-cocycles is neither claimed nor
needed.

## 5. Canonicality consequence

The weak primitive-twisted comparison was proved independently, with
linear coefficient

```text
F_1^mu=pi_mu^* rho_mu,                                   (5.1)
```

where `pi_mu:Bar_E(L)->P_mu~=Q_L` is a dg quasi-isomorphism and `P_mu` is
relative semi-free.  Equations (3.7) and (4.6) show that the cohomology map
of (5.1) is Keller's specified canonical map after the selected CKWW dg
Morita equivalence.  The quasi-isomorphism of `F_1^mu` was proved from the
small deformation retract and does not use this canonicality conclusion.

Finally, the split triangular normalization identifies the relative source
with Wang's absolute singular brace complex and induces the canonical
identity on singular bimodule morphisms.  Thus, subject to the independent
audit gate, the weak `B_infinity` quasi-isomorphism proves the strong
split-basic theorem with arbitrary radical multiplication.

## Source and evidence locators

- Zhengfang Wang, arXiv:1801.07990v1, TeX lines 485--543: passage from a
  closed finite-stage cochain to the stable bar-syzygy map, factorization of
  coboundaries through a projective bar term, and compatibility with
  stabilization.
- Keller, arXiv:1911.00965v2, TeX lines 468--555: the twisting functors,
  acyclic twisting criterion, enveloping twisting functor, and the image of
  the coalgebra diagonal.
- CKWW, arXiv:2109.11278v3, TeX lines 2020--2168: finite
  module--comodule conversion, Koszul--Moore equivalence, finite duality,
  and the quotient by the object corresponding to `E`.
- CKWW, TeX lines 1378--1465: the exact bar-syzygy triangle, `theta`, and the
  explicit cone homotopy used in (3.4)--(3.5) and (4.4).
- CKWW, TeX lines 1495--1510 and 1604--1711: form-stage localization,
  coevaluation stabilization, the selected endomorphism identification,
  and the actual `mu`-differentials.
- [Category-Morita stable-kernel repair](2026-08-31-183347-category-morita-stable-kernel-repair.md):
  the accepted category-bimodule square and the identification of `Q_L` as
  the restricted category diagonal.
- [Fresh audit of that repair](2026-08-31-185235-fresh-independent-audit-of-category-morita-stable-kernel.md):
  the exact finite-stage gap repaired here.
- [Morphism-level representable-kernel repair](2026-08-31-150748-morphism-level-representable-kernel-repair.md):
  the signed CKWW tensor--Hom and stabilization formulas reused only after
  the bimodule cochain has entered through (1.3)--(3.6).
- [Semi-free dg Leavitt resolution](2026-08-31-084137-semifree-dg-leavitt-resolution.md):
  `Q_L~=P_mu`, the small-cell convention, and dg-projectivity.

## Canonical implications

- The rejected ordinary-derived-`Lambda` kernel remains rejected.
- Formula (3.6) is a finite-stage model of Keller's actual lower-path action
  on a bimodule cocycle.
- The reduced-cell calculation (4.3) now evaluates that model rather than an
  independently proposed map.
- The strong split-basic arbitrary-multiplication claim has a new frozen
  candidate proof, but its canonical status remains `open` until the
  required fresh independent audit returns `PASS`.
