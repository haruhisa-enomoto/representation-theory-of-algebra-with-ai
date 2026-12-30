# The Keller--CKWW derived kernel square

Date: 2026-08-31T13:57:48+09:00
Agent: codex

## Scope and result

Let `Lambda=E direct-sum J` be a finite-dimensional split basic algebra over
an arbitrary field, with `E=k^r`, and put `A=Lambda^op`.  Retain the actual
multiplication on `J`.  This note addresses the exact surviving defect in the
independent audit of the twisting-kernel repair: the comparison between
Keller's `H=F^!G^*` construction and the selected CKWW
Koszul--Moore/localization kernel.

The result has status `proved/agent`:

> After restriction to the CKWW generator and the fixed opposite
> conjugation, Keller's functor `p^*H` is naturally the two-sided
> Koszul--Moore transport followed by derived localization.  Consequently the
> class obtained by pulling Keller's representative back to the corrected
> diagonal `P_mu` is the signed map `rho_mu`.

Together with the already proved weak quasi-isomorphism and split
relative-to-absolute normalization, this proves the strong canonical-map
theorem at the owner-approved split-basic arbitrary-radical scope.

The comparison is proved in `D(L_mu^e)`.  No strict equality between chosen
full-bar representatives is asserted or needed.

## 1. Expanding Keller's right adjoint

Work first with right `A`-modules, as in Keller.  Over a field Keller may take
`B=A`.  Let `M` be his dg category of right-bounded projective resolutions,
let `P` be its full dg subcategory of perfect objects, and put `S=M/P`.  The
one-object dg functor

```text
i:A -> M
```

sends the unique object to the regular module.  Keller defines

```text
H=F^!G^*:D(A^e)->D(M^e),
```

where `G=id tensor i`, `F=i tensor id`, `G^*` is extension of scalars, and
`F^!` is the right adjoint to restriction.

For an `A`-bimodule complex `X`, expand these two functors before making any
cofibrant replacement.  At objects `L,M` of the derived dg category,

```text
(G^*X)(A,M)=M tensor_A^L X,

(F^!G^*X)(L,M)
  =RHom_A(L,M tensor_A^L X).                             (1.1)
```

The second equality is the defining tensor--Hom adjunction for `F^!`; it is
natural in `X`, `L`, and `M`.  For `X=A`, (1.1) is

```text
H(A)(L,M)=RHom_A(L,M),                                  (1.2)
```

which is Keller's displayed identification of `H(A)` with the category
diagonal.  For a morphism `z:X->Sigma^d Y`, (1.1) sends it to

```text
RHom_A(L,M tensor_A^L z).                               (1.3)
```

Thus Keller's `H(z)` is literally the coherent derived tensor action after
the right adjoint is expanded.  The canonical transformation `F^*->F^!`
explains why this action sends projective enveloping-bimodule cells to the
category diagonal, but it is not being replaced here by an unsupported
claim that `F^!=F^*` on an infinite truncation.

Extension along the dg quotient `p:M->S` gives `p^*H`.  Keller defines the
null subcategory `N` as the image under `H` of the closure of projective
`A^e`-modules under finite extensions and proves that `p^*` factors through
the quotient by `N`.  Therefore (1.3), with Keller's proved null-subcategory
control rather than an objectwise perfectness assertion, descends to
Keller's

```text
Phi_A:Hom_sgh(A^e)(A,Sigma^d A)
        -> Hom_D(S^e)(I_S,Sigma^d I_S).                 (1.4)
```

This recovers Keller's construction, not merely another map with the same
source and target.

## 2. The main CKWW functor is the twisting functor

We now use left `Lambda`-modules, which are the same objects.  Let

```text
B_Lambda=Lambda tensor_E T_E(sJ) tensor_E Lambda
```

be the normalized relative bar resolution.  CKWW's Yoneda dg category has

```text
Y(X,Y)=Hom_Lambda(B_Lambda tensor_Lambda X,Y)
      =product_(n>=0) Hom_E((sJ)^tensor n tensor_E X,Y). (2.1)
```

The dg functor from the derived category to `Y` is induced by the bar
resolution and acts identically on objects.  In particular,

```text
Gamma(X)=Y(E,X)                                         (2.2)
```

is the standard generator Morita functor.

Put `C=Lambda^vee=E direct-sum J^vee` and
`T=Omega_E C`.  For the bounded finite complexes in CKWW's generator model,
there is a natural graded identification between (2.2) and the canonical
twisting functor attached to `tau:C->T`.  In each total degree only finitely
many tensor lengths occur, so the product in (2.1) introduces no completion.
On tensor length `n`, suppressing the fixed final opposite, it is

```text
chi_X((s^(-1)f_1 tensor ... tensor s^(-1)f_n) tensor x)
  (s a_1 tensor ... tensor s a_n)

 =(-1)^n
   f_n(a_1 f_(n-1)(a_2 ... f_1(a_n)...)) x.             (2.3)
```

The displayed nested `E`-valued contraction acts on `x`.  Formula (2.3) is
natural in `X`.  For `X=E` it is exactly CKWW's map

```text
T^op -> Y(E,E)                                          (2.4)
```

including their `(-1)^n` suspension sign and their displayed tensor order.

The differential check is also the same check, not a new uniqueness
argument.  Under (2.3):

- an internal relative-bar face multiplying two adjacent radical inputs is
  dual to `partial_+:J^vee->J^vee tensor_E J^vee`;
- the terminal module-action face is the coaction term in the twisted tensor
  differential; and
- the internal differential of `X` is unchanged.

The identity

```text
sum_r h_r(a_1 g_r(a_2))=f(a_1a_2)                       (2.5)
```

for `partial_+(f)=sum_r g_r tensor h_r` is the entire
multiplication-dependent check.  Thus `chi_X` is a natural dg isomorphism
between CKWW's main relative-bar functor and the appendix
Koszul--Moore twisting functor.  It works for the actual multiplication on
`J`; no square-zero specialization occurs.

Under `chi_E`, CKWW's stabilization transformation `theta_E` becomes
insertion of the coevaluation

```text
sum_i f_i tensor m_i.                                   (2.6)
```

Their commutative square for successive form stages says precisely that
(2.6) is the multiplication map inverted by the derived localization
`T->L_mu`.  Consequently the natural dg isomorphism (2.3) extends after
localization:

```text
Gamma_sg(X)=Y(E,X) tensor_T^L L_mu.                     (2.7)
```

The left side is the generator functor for CKWW's singular Yoneda category;
the right side is the appendix Koszul--Moore functor followed by derived
localization.  Equations (2.3)--(2.7) are the generator-level comparison
which was missing from the previous repair.  They show that the two CKWW
routes are the same selected dg Morita functor, with its signs fixed, rather
than two abstract equivalences having the same endpoint.

## 3. The enveloping kernel square

Before the final opposite, write

```text
R=End_Y(E)=T^op,
R_sg=End_SY(E)=L_mu^op.
```

For `X in D(A^e)`, restrict (1.1) to the pair `(E,E)` and put

```text
K_T(X)=RHom_A(E,E tensor_A^L X).                        (3.1)
```

Pre- and postcomposition give (3.1) its two endomorphism-algebra actions.
By (2.3), these are exactly the two `T`-actions of the enveloping
Koszul--Moore transport, after the fixed opposite.  Derived extension along
`T->L_mu` gives

```text
K_L(X)=L_mu tensor_T^L K_T(X) tensor_T^L L_mu.           (3.2)
```

The following square of functors commutes up to the displayed natural
isomorphisms:

```text
              H                         p^*
D(A^e) ----------------> D(M^e) ----------------> D(S^e)
  |                         |                          |
  | K_T                     | restrict to (E,E)        | CKWW Morita
  v                         v                          v
D(T^e) -------------------------------> D(L_mu^e).
                 L_mu tensor_T^L - tensor_T^L L_mu     (3.3)
```

To verify (3.3), evaluate its upper path at `(E,E)`.  By (1.1) the result is
`RHom_A(E,E tensor_A^L X)`.  By (2.1)--(2.3), the lower-left path is the
same bar-derived Hom complex with the same endomorphism actions.  Finally,
extension of a category bimodule along the quotient and restriction to the
generator is two-sided extension along the induced endomorphism map
`T->L_mu`, which is (3.2).  Each comparison is natural in `X`; hence the
square also commutes on morphisms.

This proof does not infer equality merely because two functors send a
generator to a regular module.  Formula (2.3) identifies the functors and
their endomorphism actions, while (1.1) identifies Keller's right-adjoint
construction with the tensor action before restriction.

For `X=A`, (3.1) is the `T`-diagonal.  A cofibrant model of it is the
relative two-sided twisting resolution

```text
Q_T=T tensor_tau C tensor_tau T.                        (3.4)
```

This is also the image of the coalgebra diagonal under the enveloping
Koszul--Moore equivalence.  Base change in (3.2) gives

```text
Q_L=L_mu tensor_T Q_T tensor_T L_mu,                    (3.5)
```

and the already checked isomorphism `Theta:Q_L->P_mu` identifies (3.5) with
the corrected small diagonal.

Let `z` be a degree-`d` singular bimodule class, and let `K_z` be any
full-bar representative of the image of Keller's `p^*H(z)` after CKWW
Morita restriction.  Naturality of (3.3) gives the derived equality

```text
[K_z iota_KM]=[kappa_mu(z)]
    in Hom_D(L_mu^e)(Q_L,Sigma^d L_mu),                 (3.6)
```

where `kappa_mu(z)` is the morphism obtained by applying (3.1)--(3.2) to
`z`, and `iota_KM:Q_L->Bar_E(L_mu)` is the canonical finite bar--cobar map.
Equation (3.6), rather than the formerly asserted strict equality
`psi_z=K_z iota_KM`, is the required Keller/CKWW kernel comparison.

## 4. Identification of `kappa_mu` with the signed small map

It remains to identify the lower-path morphism in (3.6).  This is a graded
calculation, but it can be made once for all multiplications.

The underlying graded data in (2.1)--(3.5) depend only on the split
`E`-bimodule `E direct-sum J`:

- the graded singular cochain spaces and their path basis;
- the contraction (2.3);
- the graded Leavitt algebra and the Casimir relation;
- the underlying graded modules of `Q_L` and `P_mu`; and
- the tensor action of a homogeneous matrix coefficient.

The multiplication `mu` occurs only in the differentials: the relative bar
faces, `partial_+`, `partial_-`, and the connection on the cell `u`.
Therefore the underlying graded linear map

```text
kappa_mu:C_sg,R,E(Lambda,Lambda)^op
          -> Hom_(L_mu^e)(P_mu,L_mu)                    (4.1)
```

is the same map as `kappa_0` for the square-zero algebra on `E direct-sum J`.
This assertion follows directly from (2.3): every component is a nested
evaluation against the chosen matrix coefficient followed by the
coevaluation (2.6); neither formula contains `mu`.

The square-zero action calculation was made on every path-basis cochain at
every form stage.  Let `w` be the corresponding Leavitt word and let `d` be
the cohomological degree.  On the two cells of `P_mu`, it gives

```text
E-output:  v |-> w,  u |-> 0;
J-output:  v |-> 0,  D(alpha)=-alpha u |-> -alpha w.    (4.2)
```

The second formula is CKWW's canonical cone homotopy for inversion of
noncommutative-form stabilization.  Its underlying degree-`-1` map is
independent of `mu`; the identity for its differential contains the actual
multiplication and is therefore valid for arbitrary `mu`.

Use the CLW suspended coordinate, not unsigned evaluation.  For a degree-`d`
bimodule map with coordinate `s^(-1)w`,

```text
phi(u)=(-1)^d w.                                        (4.3)
```

Graded left linearity then turns (4.3) into the second formula of (4.2).
Under `Theta(s d_univ(f))=-u f`, it gives

```text
kappa_mu(z)(s d_univ(f))=-(-1)^d w f.                   (4.4)
```

Equations (4.2)--(4.4) are precisely the two signed coordinates defining
`rho_mu`.  The CKWW form-stage map used in (2.3) has its explicit
`(-1)^(pn)` sign, and stabilization inserts (2.6); hence this calculation
applies at every form stage and commutes with the colimit.  The fixed
word-reversal, `B_infinity`-opposite, and arrow--ghost conjugation are graded
bialgebra isomorphisms independent of `mu`, so they preserve the equality and
introduce no further degree-dependent sign.  Thus

```text
kappa_mu=rho_mu                                         (4.5)
```

as graded maps.  Both sides are cochain maps: the left side by the dg functor
square (3.3), and the right side also by the independently proved weak
factorization.  Therefore (4.5) is an equality of complexes.

## 5. Return to the full bar and Keller's class

The finite bar--cobar section satisfies

```text
pi_mu iota_KM=1,
iota_KM pi_mu homotopic to 1.                           (5.1)
```

Combining (3.6), (4.5), and (5.1) in the derived category gives

```text
[K_z]
 =[K_z iota_KM pi_mu]
 =[rho_mu(z) pi_mu]
 =[pi_mu^*rho_mu(z)].                                   (5.2)
```

The weak campaign proved the cochain identity

```text
F_1^mu=pi_mu^*rho_mu.                                   (5.3)
```

Thus `H(F_1^mu)=Phi_A` under the selected CKWW Morita equivalence.  The proof
that `F_1^mu` is a quasi-isomorphism used only the corrected finite semi-free
resolution, not Keller's invertibility theorem, so there is no circularity.
The triangular normalization then carries the relative result to Wang's
absolute singular Hochschild brace complex while inducing the identity on
singular Ext.

## 6. Checks against the independent audit

1. **Selected CKWW equivalence.**  It is fixed by the natural dg
   identification (2.3), not by generator uniqueness alone.
2. **Keller's right adjoint.**  Formula (1.1) expands `F^!G^*` and identifies
   its action on every `X`; no preservation of cofibrant objects by `F^!` is
   assumed.
3. **Missing equality.**  The proof uses the natural derived square (3.3) and
   the class equality (3.6), not an unsupported strict equality of chosen
   cochains.
4. **All higher bar terms.**  They are contained in the finite map
   `iota_KM`.  Equality (3.6) is a comparison of diagonal models, so no claim
   that Keller's higher components vanish is made.
5. **Arbitrary stages and signs.**  Formula (2.3), CKWW's form-stage sign,
   the Casimir transition, and (4.3) determine them.  Multiplication changes
   differentials but not the graded transform (4.1).
6. **Scope.**  The argument uses `E=k^r`, `A=Lambda^op`, and the fixed CKWW
   opposite.  It proves neither the split-nonbasic nonzero-multiplication case
   nor nonsplit descent.

## Source locators

- Keller, arXiv:1809.05121v10, TeX lines 525--574 and 627--664: adjoints,
  `H=F^!G^*`, the image of the diagonal, and quotient defining `Phi_A`.
- Keller, arXiv:1809.05121v10, TeX lines 797--817: the cofibrancy warning;
  the proof above avoids using a false cofibrancy preservation statement.
- CKWW, arXiv:2109.11278v3, TeX lines 1117--1268: the relative bar/Yoneda dg
  category and its dg equivalence with the relative derived category.
- CKWW, arXiv:2109.11278v3, TeX lines 1329--1372: formula (2.3) at `X=E`,
  its suspension sign, and the multiplication-dependent differential check.
- CKWW, arXiv:2109.11278v3, TeX lines 1495--1510 and 1621--1654: singular
  stabilization and the Casimir-compatible form-stage square.
- CKWW, arXiv:2109.11278v3, TeX lines 1604--1711: the dg isomorphism
  `End_SY(E)=L_mu^op`, including both pieces of the differential.
- CKWW, arXiv:2109.11278v3, TeX lines 1998--2087 and 2135--2228: the
  Koszul--Moore twisting functor and derived localization.
- Keller, arXiv:1911.00965v2, TeX lines 510--555: enveloping
  Koszul--Moore transport of the diagonal.
- CLW, arXiv:2007.06895v3, TeX lines 3771--3780 and 3843--3882: the signed
  small coordinate and primal-generator formula.

## Canonical implications

- The surviving Keller/CKWW dg-kernel comparison is closed at
  `proved/agent` by (1.1), (2.3), and (3.3)--(3.6).
- Claim 6 returns to `proved/agent` at the split-basic arbitrary-radical
  scope, now with the independently requested derived diagram.
- The manuscript has not been edited.  This proof must be independently
  audited before manuscript integration or any stronger evidence status.
