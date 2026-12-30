# Twisting-kernel repair of strong split-basic canonicality

Date: 2026-08-31T13:20:07+09:00
Agent: codex

## Scope and theorem

Let `Lambda` be a finite-dimensional split basic algebra over a field `k`,
choose its radical splitting

```text
Lambda=E direct-sum J,             E=k^r,
```

and retain the arbitrary multiplication

```text
mu:J tensor_E J -> J.
```

Put `A=Lambda^op`, so left `Lambda`-modules follow Keller's convention of
right `A`-modules.  This note repairs the two defects isolated by the
independent strong-canonicality audit:

1. it constructs the comparison from Keller's full-bar/Morita tensor action
   to the corrected small resolution `P_mu`; and
2. it retains the sign in the Chen--Li--Wang suspended-cell coordinate.

The resulting statement has status `proved/agent`:

> For every finite-dimensional split basic algebra `A` over any field, with
> arbitrary radical multiplication, there is an isomorphism
>
> ```text
> C_sg^*(A,A) ~= C^*(S_dg(A),S_dg(A))
> ```
>
> in `Ho(B_infinity)` whose linear coefficient induces Keller's specified
> morphism `Phi_A`.

The weak `B_infinity` quasi-isomorphism, its factorization through `P_mu`, and
the split relative-to-absolute normalization were proved in earlier notes.
The only new obligation here is the strong canonical-map comparison.  No
claim is made for a nonsplit semisimple quotient or for the still-unproved
split-nonbasic extension with nonzero radical multiplication.

## 1. The canonical diagonal behind `P_mu`

Let

```text
C=Lambda^vee=E direct-sum J^vee,
T=Omega_E C=(T_E(J^vee),partial_+),
```

and let `tau:C->T` be the canonical relative twisting cochain.  The reduced
comultiplication on `J^vee` is dual to the actual multiplication `mu`; it is
conilpotent because `J` is nilpotent.  The relative two-sided twisting
complex is

```text
Q_T=T tensor_tau C tensor_tau T -> T.                    (1.1)
```

The relative version of the acyclic-twisting-cochain theorem identifies
(1.1) with the standard Koszul--Moore image of the coalgebra diagonal.  It
is the totalization of

```text
s Omega_E^1 T -> T tensor_E T -> T.                     (1.2)
```

The finite coradical filtration of `C` makes (1.1) relative semi-free.  The
usual proof over `k` applies over `E`: every tensor product is taken over
`E`, and every relative cell is projective because `E^e` is semisimple.

Let `T->L=L_mu` be the CKWW derived localization.  Base change gives

```text
Q_L=L tensor_T Q_T tensor_T L
   =L tensor_tau C tensor_tau L -> L.                    (1.3)
```

The homological-epimorphism property of the derived localization makes
(1.3) a relative semi-free resolution of the `L`-diagonal.  The isomorphism
proved in the semi-free-resolution note is

```text
Theta:Q_L -> P_mu,
Theta(s d_univ(f))=-u f,
Theta^(-1)(u)=-sum_i s d_univ(f_i)m_i,                  (1.4)
```

where `(m_i,f_i)` is a left dual basis of `J` and
`sum_i f_i m_i=1` in `L`.  Thus `P_mu` is not an unrelated projective
replacement: it is the diagonal transported by the Koszul--Moore and
localization kernels used in the CKWW equivalence.

## 2. The finite bar section

Bar--cobar adjunction sends `tau` to a canonical dg coalgebra map

```text
j:C -> Bar_E(T).                                         (2.1)
```

For `c` in the coaugmentation coideal, it has the finite formula

```text
j(c)=sum_(n>=1) (s tau)^tensor n (barDelta^(n)(c)),       (2.2)
```

where `barDelta^(n)` is the iterated reduced comultiplication.  The sum is
finite by conilpotence.  Formula (2.1) induces the standard map from the
two-sided twisting resolution to the relative bar resolution.  Base change
along `T->L` and the induced map of bars give a dg bimodule map

```text
iota_KM:Q_L -> Bar_E(L).                                 (2.3)
```

In the coordinates (1.4),

```text
iota_KM(v)=[],
iota_KM(u)=-sum_i j(f_i)m_i.                             (2.4)
```

The arity-one part of `j(f)` is `[f]`; all its remaining terms have arity
greater than one.  The unchanged projection

```text
pi_mu:Bar_E(L)->P_mu
```

sends `[f]` to `D(f)=-u f` and kills arity greater than one.  Hence

```text
pi_mu iota_KM(u)
 =sum_i u f_i m_i=u,
pi_mu iota_KM(v)=v,                                     (2.5)
```

so `pi_mu iota_KM=1`.  This is a specified dg section, not the existential
lift used in the earlier semi-free proof.

For `Lambda=k[x]/(x^3)`, the only nonzero reduced coproduct is
`barDelta(beta)=alpha tensor alpha`; (2.4) becomes

```text
iota_KM(u)=-[alpha]a-[beta]b-[alpha|alpha]b,
```

exactly the lift checked directly in the preceding test.  Thus (2.2)
captures, rather than suppresses, the higher bar corrections caused by
nonzero radical multiplication.

## 3. Tensor actions commute with the two kernel transports

We use the following standard kernel fact in an explicit form.  Suppose an
enhanced equivalence is implemented by a dg bimodule `U`.  The associated
bimodule transport is

```text
X |-> U^R tensor_A^L X tensor_A^L U.                    (3.1)
```

Associativity of derived tensor products gives, naturally in a right
`A`-module `M` and an `A`-bimodule `X`,

```text
G(M tensor_A^L X)
  =G(M) tensor_T^L G^e(X).                              (3.2)
```

Consequently (3.1) carries a morphism from the algebra diagonal to the
coherent natural transformation defined by its derived tensor action.  On a
semi-free diagonal model this is an equality of chain maps, not merely an
identification of abstract Ext groups.

Keller's functor `H=F^!G^*` has this tensor-action description on projective
bimodule cells.  His canonical transformation `F^*->F^!` is invertible on
sums of copies of the algebra enveloping bimodule, `H` takes the algebra
diagonal to the category diagonal, and restriction to the dg quotient gives
the map `p^*H` defining `Phi_A`.  Projective `Lambda^e`-bimodules act through
perfect `Lambda`-modules, so the action descends through the singular
quotient.

For the CKWW equivalence, the first kernel is the twisting functor attached
to `tau`; its two-sided action on the diagonal is exactly (1.1).  The second
kernel is extension along the derived localization `T->L`; its diagonal is
(1.3).  Both constructions are dg functors.  In the main CKWW model and in
its Koszul--Moore appendix they send the same generator `E` to the regular
module and induce the same endomorphism map

```text
End_SY(E)=L^op.                                          (3.3)
```

The map in (3.3) is the displayed nested tensor--Hom contraction, and its
localization structure map inserts the Casimir element
`sum_i f_i tensor m_i`.  A dg Morita functor is determined on the thick
subcategory by its value on the generator and the induced endomorphism map.
Thus the Koszul--Moore/localization kernel is the chosen CKWW dg Morita
identification, rather than a second unspecified equivalence with the same
target.

Now let `z` be a homogeneous relative singular cocycle and let

```text
K_z:Bar_E(L)->L[d]                                       (3.4)
```

denote the bar representative obtained by applying Keller's tensor action,
passing to the singular quotient, restricting to `E`, and using (3.3).  The
kernel identity (3.2), applied first to `tau` and then to `T->L`, gives the
strict comparison

```text
psi_z=K_z iota_KM:Q_L->L[d].                             (3.5)
```

Here `psi_z` is the morphism of the transported diagonal obtained directly
from the finite-stage tensor action of `z`.  This is the comparison absent
from the rejected proof.  It also explains why the higher terms of (2.2)
cannot be discarded: they are the bar--cobar components which make (3.5) a
dg identity for the deformed differential.

For completeness, the compatibility of (3.5) with all higher terms can be
checked on a reduced element `f in J^vee`.  Every summand of `j(f)` is paired
with a factorization of a radical input, and

```text
<barDelta^(n)(f),x_1 tensor ... tensor x_n>
   =f(x_1 ... x_n).                                      (3.6)
```

Thus the sum over (2.2) reconstructs the actual product in `Lambda`.  The
successive stabilization maps insert
`sum_i f_i tensor m_i`, which contracts to the identity.  Equations
(3.6) and `sum_i f_i m_i=1` show directly that (3.5) includes every
radical-multiplication and stabilization contribution.  No square-zero bar
homotopy is transported to the deformed algebra.

## 4. Evaluation on the transported diagonal

Choose radical bases only to write the already established path
coordinates.  Let `w in L` be the Leavitt word associated with a homogeneous
basis cochain `z` of degree `d`.  The nested contraction defining (3.3) and
the finite-stage tensor action give the following values on (1.3).

For an `E`-output cochain,

```text
psi_z(v)=w,
psi_z(s d_univ(f))=0.                                   (4.1)
```

For a `J`-output cochain,

```text
psi_z(v)=0,
psi_z(s d_univ(f))=-(-1)^d w f.                         (4.2)
```

We justify the second line, which is the load-bearing one.  CKWW's cone
homotopy for the localization of noncommutative forms is defined for the
actual extension `E->Lambda`; its external component is

```text
s alpha tensor (a tensor x,0) |-> -s alpha tensor ax.   (4.3)
```

After restriction to `E`, the remaining tensor--Hom contractions in (4.3)
give `w`, while the free dual generator contributes the final factor `f`.
The degree-`d` bimodule map crossing the degree-one dual generator supplies
`(-1)^d`.  This gives (4.2).  Equivalently, after (1.4), it is the unique
sign for which the primal-generator formula remains

```text
D(alpha)=-alpha u |-> -alpha w,
```

the formula independently obtained from (4.3).  The multiplication `mu`
changes the differentials and the higher terms (2.2), but not this graded
tensor order.

Using (1.4), (4.2), and the Casimir relation gives

```text
psi_z(u)
 =-sum_i psi_z(s d_univ(f_i))m_i
 =(-1)^d w sum_i f_i m_i
 =(-1)^d w.                                             (4.4)
```

This is exactly the Chen--Li--Wang suspended coordinate: a degree-`d`
cochain with coordinate `s^(-1)w` evaluates on `u` as `(-1)^d w`.
Accordingly, in `P_mu` coordinates, (4.1)--(4.4) say

```text
E-output:  v |-> w,  u |-> 0;
J-output:  v |-> 0,  u |-> (-1)^d w.                    (4.5)
```

The `E`- and `J`-output basis cochains span each finite form stage.  The
Casimir identity used above is also the transition identity between
successive stages, so (4.5) commutes with singular stabilization.  It follows
that

```text
K_z iota_KM Theta^(-1)=rho_mu(z)                         (4.6)
```

as maps `P_mu->L[d]`.

## 5. Equality with Keller's class

Since `pi_mu iota_KM=1` and both maps are quasi-isomorphisms between
relative semi-free resolutions of the diagonal, `iota_KM pi_mu` is homotopic
to the identity.  Equations (3.5) and (4.6) therefore give

```text
[K_z]
 =[K_z iota_KM pi_mu]
 =[rho_mu(z) pi_mu]
 =[pi_mu^* rho_mu(z)]                                   (5.1)
```

in `HH^d(L)`.  The weak campaign already established the signed cochain
identity

```text
F_1^mu=pi_mu^* rho_mu.                                  (5.2)
```

Combining (5.1) and (5.2) proves

```text
H(F_1^mu)=Phi_A                                         (5.3)
```

under the selected CKWW dg Morita equivalence and the fixed
left-module/right-`A` and opposite conventions.  The proof of the
quasi-isomorphism of `F_1^mu` was independent of Keller's invertibility
theorem, so (5.3) introduces no circularity.

Claim 5's triangular normalization transfers the relative source to Wang's
absolute singular Hochschild brace complex and induces the identity on
singular Ext.  Ordinary dg Morita invariance identifies Hochschild cochains
of `L` with those of `per_dg(L)`.  Hence (5.3) proves the theorem stated at
the beginning of the note.

## 6. Adversarial checks and limits

- **All higher bar terms.**  They are the finite terms in (2.2), and (3.6)
  shows that their sum is exactly the actual radical multiplication.  The
  argument never uses the square-zero section after deformation.
- **The selected Morita equivalence.**  The main CKWW singular-Yoneda model
  and the appendix kernel send `E` to the regular module and have the same
  explicit endomorphism map (3.3); uniqueness on the generator identifies
  them.
- **The suspended sign.**  Formula (4.4), not unsigned evaluation, is used.
  It agrees with the independently checked primal-generator value and with
  CLW's signed suspended coordinate.
- **No hidden completion.**  Conilpotence makes (2.2) finite for each input;
  the ordinary direct-sum relative bar resolution is sufficient.
- **No invertibility shortcut.**  The weak quasi-isomorphism was proved from
  the finite semi-free resolution before canonicality was invoked.
- **Scope.**  Split basic, arbitrary radical multiplication is proved/agent.
  Split nonbasic algebras with nonzero radical multiplication and nonsplit
  semisimple quotients are not addressed here.

## Source locators

- Keller, arXiv:1911.00965v2, TeX lines 468--555: acyclic twisting cochains,
  the two-sided twisting resolution, and transport of the diagonal under
  Koszul--Moore duality.
- Keller, arXiv:1809.05121v10, TeX lines 563--664: the functors `F^*`, `F^!`,
  and `G^*`, the canonical transformation on projective bimodule cells, the
  image of the diagonal, and descent to the dg singularity category.
- CKWW, arXiv:2109.11278v3, TeX lines 1329--1372: the twisting-cochain
  endomorphism map before localization and its differential.
- CKWW, arXiv:2109.11278v3, TeX lines 1378--1465: noncommutative forms and the
  canonical cone homotopy (4.3) for an arbitrary split extension.
- CKWW, arXiv:2109.11278v3, TeX lines 1495--1510 and 1604--1711: singular
  stabilization, the Casimir transition, and the dg-algebra isomorphism
  `End_SY(E)=L^op`.
- CKWW, arXiv:2109.11278v3, TeX lines 1736--1776 and 1980--2228: the main dg
  Morita equivalences and their Koszul--Moore/derived-localization kernel
  realization.
- CLW, arXiv:2007.06895v3, TeX lines 3771--3780 and 3843--3882: the signed
  suspended-cell coordinate and the corresponding primal-generator formula.

## Canonical implications

- Claim 6 is upgraded from `open` to `proved/agent` at the owner-approved
  split-basic arbitrary-radical scope.
- The independent audit's two decisive objections are repaired: the
  full-bar/Morita comparison is (2.3)--(5.1), and the missing sign is (4.4).
- The circulation manuscript at commit `bdb3b1ca` still lacks this repair and
  must not yet be cited as the proof.
- The exact focused campaign is positively complete.  Manuscript integration
  remains a separate owner-authorized phase.
