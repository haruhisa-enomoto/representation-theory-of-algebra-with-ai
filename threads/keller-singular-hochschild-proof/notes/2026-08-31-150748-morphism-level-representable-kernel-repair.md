# Morphism-level representable-kernel repair

Date: 2026-08-31T15:07:48+09:00
Agent: codex

## Scope and status

Let `Lambda=E direct-sum J`, where `E=k^r`, retain the actual radical
multiplication, and put `A=Lambda^op`.  The weak primitive-twisted
`B_infinity` comparison is already proved.  The remaining obligation is to
identify its linear coefficient with Keller's specified map.

This note supplies a candidate repair of the exact defect in the independent
derived-kernel audit.  It does not compare two abstract equivalences from
their value on a generator.  CKWW choose the representable dg functor
`SY(E,-)`; below this functor is written in twisting coordinates on every
homogeneous Yoneda morphism.  Its implementing bimodule and enveloping
transport are then explicit, so Keller's restricted tensor action can be
evaluated on the two cells of the transported diagonal.

The canonical status of the strong theorem remains `open` until the
owner-required fresh independent mathematical audit returns `PASS`.  No
manuscript change is made here.

## 1. The representable functor before localization

Put

```text
V=s^(-1)J^vee,       T=(T_E(V),partial_+).
```

CKWW's signed nested contraction is the dg-algebra isomorphism

```text
phi:T^op -> Y(E,E).
```

For a word `t=s^(-1)f_1 ... s^(-1)f_n`, its length-`n` component is

```text
phi_n(t)(s a_1 tensor ... tensor s a_n)
 =(-1)^n f_n(a_1 f_(n-1)(...a_(n-1)f_1(a_n)...)).       (1.1)
```

If `X` is a bounded complex of finite-dimensional left `Lambda`-modules and
`x` is homogeneous, define

```text
chi_X(t tensor x)(s a_1 tensor ... tensor s a_n)
 =(-1)^(n|x|) phi_n(t)(s a_1 tensor ... tensor s a_n)x. (1.2)
```

Finite `E`-duality makes this a degree-preserving graded isomorphism

```text
chi_X:T tensor_E X -> Y(E,X).                            (1.3)
```

There is no completion hidden in (1.3): in a fixed cohomological degree only
finitely many `n` occur because `X` is bounded.  The right action of
`Y(E,E)` on `Y(E,X)` is precomposition.  Via `phi:T^op->Y(E,E)` it becomes
the left `T`-action

```text
t dot f=(-1)^(|t||f|) f odot phi(t).                     (1.4)
```

Direct substitution in CKWW's composition formula shows that (1.2) carries
(1.4) to ordinary left multiplication on `T tensor_E X`.

Let `(m_i,f_i)` be a left dual basis of `J`.  The differential transported
by `chi_X` is

```text
d(t tensor x)=partial_+(t) tensor x
             +(-1)^n t tensor d_X(x)
             +(-1)^n sum_i t s^(-1)f_i tensor m_i x.    (1.5)
```

The factor `(-1)^n` in the twisting term is essential.  To check it, put
`q=n+|x|`, the total degree of `chi_X(t tensor x)`.  CKWW's first external
bar face has sign `(-1)^(q+1)`.  On the other hand,

```text
sum_i phi_(n+1)(t s^(-1)f_i)(s a_1 tensor ... tensor s a_(n+1))m_i x
 =-a_1 phi_n(t)(s a_2 tensor ... tensor s a_(n+1))x.
```

Together with the sign `(-1)^((n+1)|x|)` in (1.2), the coefficient
`(-1)^n` in (1.5) gives exactly `(-1)^(q+1)`.  The internal bar faces give
`partial_+`; the differential of `X` gives the middle term; and the last
external face is zero because `J` annihilates the source object `E`.

Now take a homogeneous Yoneda morphism

```text
g in Y_m(X,Y)=Hom_E((sJ)^tensor m tensor_E X,Y)
```

of CKWW total cohomological degree `|g|`.  Define

```text
K(g)=chi_Y^(-1) o (f |-> g odot f) o chi_X.              (1.6)
```

This is not merely an objectwise definition.  If `t` has length `n`, then
`K(g)(t tensor x)` is the unique finite element whose image under `chi_Y`
has length-`m+n` value

```text
(-1)^(m(n+|x|))
g(s a_1 tensor ... tensor s a_m tensor
  chi_X(t tensor x)(s a_(m+1) tensor ... tensor s a_(m+n))). (1.7)
```

Formula (1.7) is the requested morphism-level formula; its sign is precisely
CKWW's `(-1)^(m|f|)` with `|f|=n+|x|`.  The inverse in (1.6) is the finite
dual-basis inverse of (1.2), so (1.7) is an explicit finite formula.

Associativity of `odot`, including its Koszul sign, now gives graded
`T`-linearity and

```text
d K(g)-(-1)^|g| K(g)d=K(delta g),                        (1.8)
K(h odot g)=K(h)K(g).                                    (1.9)
```

Thus `K` is a dg functor on all Yoneda morphisms and `chi` is a dg-natural
isomorphism from `K` to the selected representable functor.  On ordinary
degree-zero module maps it is the usual left Koszul--Moore twisting functor.
Equivalently, it is tensor with the explicit `(T,Lambda)` dg bimodule

```text
U=T tensor_E Lambda,
```

whose differential is (1.5) with `X=Lambda`.  The radical filtration of a
bounded `X` makes `K(X)` a finite semi-free left `T`-module.

## 2. Localization on every form stage and every morphism

For `p>=0`, put `b=s b_1 tensor ... tensor s b_p` and define

```text
chi_(p,X):T tensor_E (sJ)^tensor p tensor_E X
              ->Y(E,Omega_nc^p X)
```

by

```text
chi_(p,X)(t tensor b tensor x)(s a_(1,n))
 =(-1)^(pn+n|x|) phi_n(t)(s a_(1,n))(b tensor x).        (2.1)
```

This is just (1.2) for the complex `Omega_nc^p X`, whose element
`b tensor x` has degree `|x|-p`.  For `X=E`, (2.1) is CKWW's
`tilde psi_p`: the displayed sign is `(-1)^(pn)` in addition to the
`(-1)^n` already in `phi_n`.

Under (2.1), stabilization is exactly

```text
t tensor b tensor x
 |->sum_i t s^(-1)f_i tensor s m_i tensor b tensor x.   (2.2)
```

For a complex `X`, the extra `n|x|` before stabilization and the extra
`(n+1)|x|` after it differ by the `|x|` contained in CKWW's
`(-1)^|f|` stabilization sign, so no additional sign occurs in (2.2).
This is the general-`X` version of CKWW's published commutative square.

Taking colimits gives a dg isomorphism of left `L_mu`-modules

```text
chi_X^sg:L_mu tensor_T K(X) -> SY(E,X).                  (2.3)
```

The ordinary tensor computes the derived tensor because `K(X)` is finite
semi-free.  For a homogeneous singular morphism represented by

```text
[g;q],       g in Y_m(X,Omega_nc^q Y),
```

the selected representable functor sends `[f;p]` to

```text
[Omega_nc^p(g) odot f;p+q].                              (2.4)
```

Define its localization-side map by conjugating (2.4) with (2.3).
Equations (1.7), (2.1), and CKWW's explicit formula
`Omega_nc(g)=Id_(sJ) tensor g` give every matrix coefficient of this map.
The naturality of `theta` proves independence of a colimit representative;
associativity proves composition; and (1.8) proves the differential identity.
Consequently (2.3) is an isomorphism of the implementing dg bimodules, not an
objectwise family.

CKWW's generator proposition applies the actual representable functor
`SY(E,-)` and targets

```text
per_dg(End_SY(E)^op)=per_dg(L_mu).
```

Thus (2.3), together with their explicit `End_SY(E)=L_mu^op`, identifies
the twisting/localization kernel with CKWW's selected Morita kernel.  The
left/right conversion and the final opposite have already been accounted for
by (1.4), not suppressed.

## 3. The specified enveloping kernel

Keller's audited right-adjoint formula is

```text
H(X)(M,N)=RHom_A(M,N tensor_A^L X).                      (3.1)
```

After the quotient and restriction to `E`, it is the tensor action transported
by the selected representable kernel.  In the left-`Lambda` convention that
kernel is

```text
U_L=L_mu tensor_T U,
```

and its right dual is `U_L^R=RHom_(L_mu)(U_L,L_mu)`.  Hence the restriction of
(3.1), including its action on morphisms, is the explicit enveloping functor

```text
X |-> U_L tensor_Lambda^L X tensor_Lambda^L U_L^R.       (3.2)
```

For the diagonal, finite `E`-duality gives, already at the dg-bimodule level,

```text
U^R=Hom_T(U,T)=Hom_E(Lambda,T)
   =(E direct-sum J^vee) tensor_E T.
```

Here no derived replacement is needed: `U=T tensor_E Lambda` is finite graded
free as a left `T`-module.  Contracting the middle `Lambda` factor with this
finite dual gives

```text
U tensor_Lambda U^R
  =T tensor_tau (E direct-sum J^vee) tensor_tau T=Q_T.
```

After localization this is

```text
U_L tensor_Lambda U_L^R
  =L_mu tensor_tau (E direct-sum J^vee) tensor_tau L_mu=Q_L. (3.3)
```

On `E` the differential is zero.  On `J^vee`, the differential dual to the
right `Lambda`-action in `U`, together with the differential of `U`, is the
sum of the left and right `tau` terms and the reduced coproduct dual to
`mu`.  Thus the differentials in these identities are exactly the two-sided
twisting differentials; this is also Keller's enveloping Koszul--Moore
diagonal.

The prior semi-free note proves that `Q_L` is a cofibrant diagonal and gives
the dg isomorphism `Theta:Q_L->P_mu` with

```text
Theta(s d_univ(f))=-u f,
Theta^(-1)(u)=-sum_i s d_univ(f_i)m_i.                   (3.4)
```

Equations (1.6)--(2.4) identify (3.2) with the selected CKWW kernel on every
morphism.  Therefore transporting Keller's `H` and then evaluating at
`(E,E)` gives (3.3), not merely an abstract diagonal isomorphic to it.  This
is the natural enveloping square missing from the preceding campaign attempt.

## 4. Direct calculation on the transported diagonal

At form stage `p`, let `alpha=alpha_n...alpha_1` be the input word and put
`d=n-p`.  Set

```text
sigma(n,p)=dp+d(d+1)/2.
```

An `E`-output basis cochain sends `s alpha_n tensor ... tensor s alpha_1` to

```text
(-1)^sigma s beta_p tensor ... tensor s beta_1 tensor 1,
```

and a `J`-output basis cochain sends it to the same expression with terminal
factor `beta_0 in J`.  After the fixed source `B_infinity`-opposite,
tensor-word reversal, and arrow--ghost conjugation, put

```text
w_0=beta_1^*...beta_p^* alpha_n...alpha_1,
w_1=beta_0^*beta_1^*...beta_p^* alpha_n...alpha_1.       (4.1)
```

Let `kappa_mu(z):Q_L->L_mu[d]` be the map obtained from the specified
enveloping transport (3.2).  Its values are

```text
E-output: kappa_mu(z)(v)=w_0,
          kappa_mu(z)(s d_univ(f))=0;

J-output: kappa_mu(z)(v)=0,
          kappa_mu(z)(s d_univ(f))=-(-1)^d w_1 f.        (4.2)
```

Here is the cell calculation.  The zero-cell of (3.3) is evaluation of the
object component at `E`.  Formula (2.1) contracts the `p` output forms and
the `n` inputs.  The sign `(-1)^(pn)` in (2.1), the basis sign `sigma`, and
the fixed opposite/reversal conjugation give exactly the order and positive
sign in `w_0`.  A terminal radical output annihilates `E`, proving the two
zero-cell assertions.

For the reduced cell, use the explicit graded identification

```text
U tensor_Lambda U^R=T tensor_tau (E direct-sum J^vee) tensor_tau T.
```

The coevaluation in `U^R` inserts `sum_i m_i tensor f_i`.  A terminal output
`beta_0` contracts it by

```text
sum_i beta_0^*(m_i)f_i=beta_0^*.                         (4.3)
```

The remaining `p` output contractions in (2.1) give
`beta_1^*...beta_p^*`, and (1.7) gives the input word
`alpha_n...alpha_1`; the uncontracted reduced-cell argument `f` remains as
the final right factor.  Thus the word is `w_1 f`.  An `E` terminal output
has no reduced `J^vee` contraction and gives zero.  The suspension of the
universal form, the degree-`d` bimodule-linearity sign, and (3.4) give the
coefficient `-(-1)^d` in (4.2).

The sign can be checked independently in `P_mu` coordinates.  CKWW's
canonical cone homotopy gives, for every primal generator `a`,

```text
D(a)=-a u |-> -a w_1.                                   (4.4)
```

For a degree-`d` bimodule map, left linearity is
`lambda(a z)=(-1)^(d|a|)a lambda(z)`.  Since `|a|=-1`, (4.4) is equivalent
to `lambda(u)=(-1)^d w_1`.  Applying (3.4) then gives
`lambda(s d_univ(f))=-(-1)^d w_1 f`, as in (4.2).  This agrees with CLW's
signed coordinate `phi |-> (-1)^|phi| s^(-1)phi(u)`.

This calculation is valid at every form stage.  Under stabilization,
(2.2) inserts `sum_i f_i tensor m_i`; (4.3) and
`sum_i f_i m_i=1` leave both values in (4.2) unchanged.  It is also valid for
arbitrary radical multiplication: the multiplication changes
`partial_+`, `partial_-`, the twisting differentials in (1.5) and (3.3), and
the differential identity for the cone homotopy, but the displayed
morphism formula (1.7), form contraction (2.1), Casimir transition (2.2),
coevaluation (4.3), and cell identification (3.4) are the actual graded maps
for that deformed differential.  No square-zero homotopy is transported by
assertion.

The signed small map `rho_mu`, by definition, has precisely (4.2) after
`Theta`.  Since the `E`- and `J`-output basis cochains span every form stage,

```text
kappa_mu=rho_mu                                          (4.5)
```

as cochain maps into `Hom_(L_mu^e)(P_mu,L_mu)`.

## 5. Canonicality consequence

The weak campaign independently proved

```text
F_1^mu=pi_mu^* rho_mu
```

and proved this map a quasi-isomorphism.  Since `Q_L` and `P_mu` are
cofibrant diagonal resolutions, (3.1)--(4.5) show that this cohomology map is
Keller's specified `Phi_A`.  The split relative-to-absolute normalization
then gives the strong absolute statement, conditional only on the audit gate
stated at the beginning of this note.

## Source and evidence locators

- CKWW, arXiv:2109.11278v3, TeX lines 1140--1186: the Yoneda differential
  and composition used in (1.5)--(1.9).
- CKWW, TeX lines 1329--1373: `phi:T^op->Y(E,E)` and the signed nested
  contraction (1.1).
- CKWW, TeX lines 1378--1465: `Omega_nc`, naturality of `theta`, and the
  canonical cone homotopy used to check (4.4).
- CKWW, TeX lines 1495--1510 and 1604--1711: singular composition, every
  form-stage contraction, Casimir stabilization, multiplication, opposite,
  and differential.
- CKWW, TeX lines 928--942 and 1736--1776: the selected representable Morita
  functor and its use in the derived and singular equivalences.
- Keller, arXiv:1809.05121v10, TeX lines 525--664 and 797--808: the
  tensor--Hom right adjoint, null quotient, and specified map `Phi_A`.
- Keller, arXiv:1911.00965v2, TeX lines 468--555: the two-sided twisting
  diagonal and enveloping Koszul--Moore transport.
- CLW, arXiv:2007.06895v3, TeX lines 3201--3213, 3487--3509, 3771--3778,
  and 3843--3882: basis signs, the small map, and the suspended-cell sign.
- [Semi-free dg Leavitt resolution](2026-08-31-084137-semifree-dg-leavitt-resolution.md):
  the cofibrant models `Q_L`, `P_mu`, and the isomorphism `Theta`.
- [Independent derived-kernel audit](2026-08-31-142544-independent-audit-of-derived-kernel-square.md):
  the exact morphism-level defect repaired by (1.6)--(2.4).

## Canonical implications

- This is a frozen candidate proof of the strong split-basic theorem with
  arbitrary radical multiplication.
- Claim 6 and the campaign remain open pending the mandated fresh independent
  mathematical audit.
- The circulation manuscript remains stale and is not changed by this note.
