# Independent audit of the morphism-level representable-kernel repair

Date: 2026-08-31T15:28:45+09:00
Agent: Codex (`/root/keller_morphism_kernel_auditor`)

## Scope and method

This is a fresh mathematical-correctness audit of frozen commit
`d9e7a9cee82d0e4acb1883837cb541cff8a7c7aa`, chiefly of
[`2026-08-31-150748-morphism-level-representable-kernel-repair.md`](2026-08-31-150748-morphism-level-representable-kernel-repair.md).
It audits only the strong Keller singular-Hochschild theorem for
finite-dimensional split basic algebras over arbitrary fields, with arbitrary
radical multiplication.  It does not review exposition, novelty, or the
manuscript.

I checked the frozen repair against the local primary sources and the certified
semi-free, weak-comparison, and split-normalization prerequisites.  I reached a
provisional verdict before opening the immediately preceding independent audit;
I then used that report only as a regression checklist.  No earlier audit verdict
was used to determine the provisional verdict.

## Verdict

**PASS.**

At the exact audited scope, the strong theorem is fully supported at
`proved/agent` level.  The repair supplies the previously missing dg-natural
morphism-level comparison with CKWW's selected representable functor, carries it
through singular stabilization and the final opposite, identifies the resulting
enveloping transport with Keller's `F^!G^*`, and computes its two diagonal-cell
values with the required suspended sign at every form stage.  I found no
load-bearing gap or counterexample.

## 1. The morphism-level twisting functor

CKWW define the Yoneda differential and composition at
`references/items/arxiv/2109.11278v3/source/arxiv-source.tex`, lines 1150--1168,
and the signed dg-algebra isomorphism

```text
phi:T^op -> Y(E,E)
```

at source lines 1329--1373.  The repair's formula (1.1) is CKWW's formula with
the same word order and `(-1)^n` sign.

For a word `t` of length `n` and homogeneous `x`, the factor
`(-1)^(n|x|)` in `chi_X` is forced by grading.  Direct substitution gives the
three terms of the transported differential:

```text
partial_+(t) tensor x,
(-1)^n t tensor d_X(x),
(-1)^n sum_i t s^(-1)f_i tensor m_i x.
```

For the last term, CKWW's first external face has coefficient
`(-1)^(n+|x|+1)`, while

```text
sum_i phi_(n+1)(t s^(-1)f_i)(s a_1 tensor ... tensor s a_(n+1))m_i
 =-a_1 phi_n(t)(s a_2 tensor ... tensor s a_(n+1)).
```

Multiplying by the `chi_X` sign in length `n+1` and by the proposed
`(-1)^n` gives exactly the external-face coefficient.  At `n=0` this reduces
to the useful check

```text
delta_ex(x)(s a)=(-1)^(|x|+1)a x,
```

which agrees with the image of `sum_i s^(-1)f_i tensor m_i x`.

The action

```text
a dot f=(-1)^(|a||f|)f odot phi(a)
```

is the correct left action arising from `T^op`.  If `a` has length `r`, the
graded-opposite identity

```text
phi(a t)=(-1)^(rn)(phi(t) odot phi(a))
```

together with CKWW's composition sign shows directly that `chi_X(a t tensor
x)=a dot chi_X(t tensor x)`.

For a homogeneous `g in Y_m(X,Y)`, formula (1.7) is precisely CKWW's
composition formula with `|chi_X(t tensor x)|=n+|x|`.  Conjugation by `chi`
therefore defines a degree-`|g|` graded `T`-linear map.  The dg-category
Leibniz identity and associativity give, without an omitted sign,

```text
dK(g)-(-1)^|g|K(g)d=K(delta g),
K(h odot g)=K(h)K(g).
```

Because `X` and `Y` are bounded, a homogeneous Yoneda morphism has only
finitely many filtration-length components, so the displayed construction
also covers a general homogeneous morphism, not only one pure component.
Thus repair-note lines 95--139 genuinely define a dg functor and a dg-natural
isomorphism, closing the first gap in the preceding audit.

## 2. Stabilization, localization, and opposites

For `Omega_nc^p X`, the element `b tensor x` has degree `|x|-p`, so the sign in
repair formula (2.1) is

```text
(-1)^(n(|x|-p))=(-1)^(pn+n|x|).
```

This specializes at `X=E` to CKWW's `tilde psi_p` at source lines
1621--1650.  A direct transition check also confirms that repair formula
(2.2) has no extra sign.  Before stabilization the total degree is
`n+|x|-p`; after inserting the dual-basis pair, the minus sign from
`phi_(n+1)(t f_i)` makes the two relevant exponents

```text
n+|x|-p+pn+n|x|
```

and

```text
(p+1)(n+1)+(n+1)|x|+1,
```

which agree modulo two.  This is exactly CKWW's transition at source lines
1495--1510 and its Casimir square at lines 1631--1650.

For a singular morphism `[g;q]`, repair formula (2.4) is CKWW's singular
composition formula at source lines 1508--1509.  Naturality of `theta`
(source lines 1405--1415), the morphism formula from Section 1, and the dg
composition identities show that conjugation is independent of the chosen
colimit representative and remains compatible with the differential and
composition.  Hence

```text
L_mu tensor_T K(X) -> SY(E,X)
```

is an isomorphism of dg functors and of their implementing bimodules, not an
objectwise comparison.

The opposite bookkeeping is also complete.  CKWW's representable Morita
functor is `SY(E,-)` and targets
`per_dg(End_SY(E)^op)` (source lines 928--942 and 1764--1776).  Since their
explicit endomorphism identification is `End_SY(E)=L_mu^op` (source lines
1604--1711), the target is `per_dg(L_mu)`.  The precomposition action above is
exactly the intervening graded opposite.  Passing from right `A`-modules to
left `Lambda=A^op`-modules introduces no second, unrecorded opposite; the fixed
source `B_infinity` opposite and word reversal are the same ones used in the
certified weak comparison.

## 3. Keller's specified enveloping transport

Keller defines `H=F^!G^*` at
`references/items/arxiv/1809.05121v10/source/arxiv-source.tex`, lines 525--574.
Evaluating the tensor--Hom adjunction, and using `B=A` over a field as at
source lines 797--800, gives naturally

```text
H(X)(M,N)=RHom_A(M,N tensor_A^L X).
```

Keller's null-subcategory and quotient construction at source lines 627--664
then produces his specified `Phi_A`; it is not merely an abstract derived
tensor action with the same endpoints.

The repaired one-variable functor is tensor with the explicit `(T,Lambda)`
dg bimodule

```text
U=T tensor_E Lambda,
d(t tensor lambda)=partial_+(t) tensor lambda
 +(-1)^|t| sum_i t s^(-1)f_i tensor m_i lambda.
```

It is right `Lambda`-linear and finite semi-free as a left `T`-module.  After
localization, `U_L=L_mu tensor_T U` is finite semi-free as a left `L_mu`-module,
so its right adjoint is represented by

```text
U_L^R=RHom_(L_mu)(U_L,L_mu).
```

Consequently the tensor--Hom expansion of Keller's right adjoint transports
an enveloping bimodule by

```text
X |-> U_L tensor_Lambda^L X tensor_Lambda^L U_L^R.
```

This conclusion uses the actual dg-natural bimodule comparison proved in
Sections 1--2, so it identifies Keller's `F^!G^*` through CKWW's selected
representable Morita functor, rather than through a different equivalence.

Finite `E`-duality gives strictly

```text
U^R=Hom_T(U,T)=Hom_E(Lambda,T)
   =(E direct-sum J^vee) tensor_E T.
```

Contracting the regular `Lambda` factor gives the graded bimodule

```text
U tensor_Lambda U^R
 =T tensor_E (E direct-sum J^vee) tensor_E T.
```

The Hom differential supplies the right twisting term, the differential of
`U` supplies the left twisting term, and their action on `J^vee` supplies the
reduced coproduct dual to `mu`.  Thus this is the two-sided twisting complex
`Q_T`, not only a graded isomorphism.  This also agrees with Keller's
enveloping Koszul--Moore construction at
`references/items/arxiv/1911.00965v2/source/HochschildCohomologyAndKoszulDuality.tex`,
lines 468--555.

As a direct nonzero-multiplication check, take `Lambda=k[x]/(x^3)`, with
`a=x`, `b=x^2`, duals `alpha`, `beta`, and T-generators again denoted
`alpha`, `beta`.  Since `partial(beta)=alpha^2`, the strict tensor-dual
differential on the two reduced middle elements is

```text
d(alpha)=alpha tensor 1-1 tensor alpha,
d(beta)=alpha tensor alpha+beta tensor 1
        -1 tensor beta-alpha tensor alpha,
```

where in the second line the first `alpha` of the first mixed term is an
outer T-generator and the second is the middle coalgebra element, while their
roles are reversed in the last mixed term.  This is exactly the suspended
universal-form differential dual to `x*x=x^2`; it is the first genuinely
non-square-zero test of the claimed dg identification.

Before localization, `U` is a bounded-below complex of projective right
`Lambda`-modules, so the ordinary middle tensor computes the derived one.
Derived associativity and the finite semi-free models then give

```text
U_L tensor_Lambda^L U_L^R
 =L_mu tensor_T Q_T tensor_T L_mu=Q_L.
```

The certified semi-free note
[`2026-08-31-084137-semifree-dg-leavitt-resolution.md`](2026-08-31-084137-semifree-dg-leavitt-resolution.md),
lines 31--216, proves that `Q_L` is a cofibrant diagonal and that the displayed
map `Theta:Q_L->P_mu`, including

```text
Theta(s d_univ(f))=-u f,
Theta^(-1)(u)=-sum_i s d_univ(f_i)m_i,
```

is a dg-bimodule isomorphism.  Thus no unresolved derived replacement is
hidden in repair formula (3.3).

## 4. Arbitrary-stage two-cell calculation

The basis sign

```text
sigma(n,p)=(n-p)p+(n-p)(n-p+1)/2
```

is CLW's sign at
`references/items/arxiv/2007.06895v3/source/Chen-Li-Wang-2021.tex`, lines
3201--3213.  Combining it with the `(-1)^(pn)` form-stage contraction and the
fixed opposite/reversal conjugation gives the zero-cell word

```text
w_0=beta_1^*...beta_p^* alpha_n...alpha_1
```

with positive sign.  A terminal radical output annihilates the object `E`, so
the zero-cell value is zero for a `J`-output cochain.

On the reduced cell, the explicit tensor-dual identification inserts the
coevaluation `sum_i m_i tensor f_i`.  Therefore a terminal radical output
contracts it by

```text
sum_i beta_0^*(m_i)f_i=beta_0^*.
```

The remaining form contractions give
`beta_1^*...beta_p^*`, the morphism formula gives
`alpha_n...alpha_1`, and the free reduced-cell argument remains on the right.
Thus the word is `w_1 f`, with

```text
w_1=beta_0^*beta_1^*...beta_p^* alpha_n...alpha_1.
```

An `E` terminal output has zero pairing with the reduced `J^vee` cell.

The remaining coefficient is also correct.  CKWW's canonical cone homotopy at
source lines 1453--1464 and the certified square-zero action calculation give,
for every primal generator `a`,

```text
D(a)=-a u |-> -a w_1.
```

If `lambda` has degree `d`, graded left linearity says
`lambda(a z)=(-1)^(d|a|)a lambda(z)`.  Since `|a|=-1`, the preceding formula,
followed by the Casimir relation, gives

```text
lambda(u)=(-1)^d w_1.
```

Applying `Theta(s d_univ(f))=-u f` yields

```text
lambda(s d_univ(f))=-(-1)^d w_1 f.
```

This agrees with CLW's suspended coordinate at source lines 3771--3778 and
their primal-generator calculation at lines 3843--3882.

The calculation is compatible with every stabilization: formula (2.2) inserts
the Casimir pair and `sum_i f_i m_i=1` removes it at the next stage.  It also
works for arbitrary `mu`.  The multiplication-dependent terms occur in the
bar differential, `partial_+`, `partial_-`, and the twisting/connection
differentials; the morphism formula, coevaluation, Casimir transition, and the
two cell identifications just checked are the actual underlying graded maps.
Because the morphism-level functor is dg for those deformed differentials, no
square-zero homotopy or cochain-map identity is being transported by
assertion.

The `E`- and `J`-output basis cochains span every form stage.  Hence these two
cell formulas prove

```text
kappa_mu=rho_mu
```

as cochain maps after `Theta`.

## 5. Final canonicality and noncircularity

The certified weak comparison proves

```text
F_1^mu=pi_mu^* rho_mu
```

and proves it is a quasi-isomorphism using the finite relative semi-free
resolution `P_mu` and the bar deformation retract, independently of Keller's
invertibility theorem; see
[`2026-08-31-084520-canonical-action-on-corrected-resolution.md`](2026-08-31-084520-canonical-action-on-corrected-resolution.md),
lines 29--72.  Sections 1--4 above identify the cohomology map of this already
proved quasi-isomorphism with Keller's specified `Phi_A`.

Finally, the split triangular normalization in
[`2026-08-07-215444-separable-triangular-normalization-and-proof.md`](2026-08-07-215444-separable-triangular-normalization-and-proof.md),
lines 28--173 and 190--227, gives the relative-to-absolute singular brace
zigzag, the ordinary relative-to-absolute target comparison, and the standard
left/right conversion.  Its singular legs induce the identity on singular
Ext, so they preserve the canonical map.  This proves the required absolute
statement in `Ho(B_infinity)` at exactly the split-basic scope.

## Regression against the preceding audit

The preceding audit required: an explicit map on every homogeneous Yoneda
morphism; differential and composition checks; all-stage stabilization; an
implementing Morita-bimodule comparison; passage to enveloping bimodules; and
an arbitrary-stage signed calculation on both output types.  Repair formulas
(1.6)--(2.4), the explicit bimodules `U,U_L,U_L^R`, the strict identifications
with `Q_T,Q_L`, and formulas (4.1)--(4.4) supply all of these items.  The former
objectwise-only obstruction does not recur.

## Canonical implications

- The owner-mandated independent audit gate returns `PASS` for frozen commit
  `d9e7a9cee82d0e4acb1883837cb541cff8a7c7aa`.
- The strong Keller singular-Hochschild theorem for finite-dimensional split
  basic algebras over arbitrary fields and arbitrary radical multiplication is
  supported at `proved/agent` level.
- This audit makes no claim about split nonbasic algebras with nonzero radical
  multiplication, nonsplit descent, or Keller's broader noetherian scope.
- No manuscript conclusion is audited here.
