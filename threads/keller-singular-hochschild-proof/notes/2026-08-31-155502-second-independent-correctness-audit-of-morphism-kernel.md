# Second independent correctness audit of the morphism-level kernel repair

Date: 2026-08-31T15:55:02+09:00
Agent: Codex (`/root/keller_second_pass_auditor`)

## Audited statement and frozen state

This is a fresh mathematical-correctness audit of the claimed strong theorem:
for every finite-dimensional split basic algebra over an arbitrary field, with
arbitrary radical multiplication, the constructed isomorphism in
`Ho(B_infinity)` induces Keller's specified map `Phi_A`.

I audited the repository at commit
`4c376782426a5e1f1c7eedb0dbfad898536a66b8`.  The proof itself is frozen at
commit `d9e7a9cee82d0e4acb1883837cb541cff8a7c7aa`; the audited repair note has blob
`db48e65f50e03c34dfd3c18949fa49fdb1237f65` at both commits.  The chief object
of audit was
[`2026-08-31-150748-morphism-level-representable-kernel-repair.md`](2026-08-31-150748-morphism-level-representable-kernel-repair.md).
I checked it against the local primary sources and the cited certified
semi-free, weak-comparison, and split-normalization prerequisites.

I did not audit exposition, novelty, the circulation manuscript, or any scope
beyond the split-basic arbitrary-radical theorem.  I made no repair.

For independence, I completed a first source-based pass and recorded the
provisional verdict `PASS` before opening
[`2026-08-31-152845-independent-audit-of-morphism-level-representable-kernel-repair.md`](2026-08-31-152845-independent-audit-of-morphism-level-representable-kernel-repair.md).
Only afterward did I use that report as a regression and adversarial checklist.
That regression exposed the derived-tensor error below and changed the final
verdict.

## Overall verdict

**FAIL / NOT CERTIFIED.**

The first exact gap is repair-note formulas (3.2)--(3.3), lines 229--276: the
selected CKWW representable functor is replaced there by ordinary algebraic
derived tensor with the `(L_mu,Lambda)` complex `U_L`.  This replacement is not
legitimate.  In fact `U_L` is acyclic as a right `Lambda`-complex, so its
standard derived tensor is zero, whereas the non-derived tensor

```text
U_L tensor_Lambda U_L^R = Q_L
```

is the nonzero cofibrant `L_mu`-diagonal.  Thus the strict ordinary tensor
identity with `Q_L` cannot be the asserted derived identity, and it does not
identify Keller's actual `F^!G^*` transport with the subsequently calculated
map `kappa_mu`.  The strong canonical-map conclusion is therefore unsupported.

This is a gap in the proof, not a counterexample to Keller's conjecture.  The
weak `B_infinity` quasi-isomorphism, the signed two-cell calculation, and the
split normalization survive this audit.

## 1. The exact derived-tensor obstruction

Put `Lambda=E direct-sum J`, `T=(T_E(s^(-1)J^vee),partial_+)`, and let

```text
U=T tensor_E Lambda,
U_L=L_mu tensor_T U.
```

The repair correctly constructs, for a bounded complex `X`, an ordinary
twisted complex

```text
K(X)=T tensor_E X
```

and then an ordinary localization

```text
L_mu tensor_T K(X).
```

The maps on general Yoneda morphisms are extra bar/Yoneda structure, supplied
by repair formulas (1.6)--(2.4).  On ordinary chain maps the object formula can
be written `U tensor_Lambda X`, but this does not make the selected
representable functor the standard derived tensor functor
`U tensor_Lambda^L -` on `D(Lambda)`.

The distinction is forced after localization.  Repair formula (2.3), applied
to the regular left `Lambda`-module, gives a dg isomorphism

```text
U_L = L_mu tensor_T K(Lambda)  ~=  SY(E,Lambda).
```

The object `Lambda` is perfect, hence becomes zero in the dg singularity
category.  CKWW's quotient/localization comparison therefore makes
`SY(E,Lambda)` acyclic.  Consequently `U_L` is acyclic as an
`(L_mu,Lambda)` dg bimodule and represents zero in
`D(L_mu tensor Lambda^op)`.  Standard derived tensor is invariant under this
quasi-isomorphism to zero, so

```text
U_L tensor_Lambda^L Lambda tensor_Lambda^L U_L^R = 0.       (1.1)
```

On the other hand, the strict ordinary tensor calculation gives

```text
U_L tensor_Lambda U_L^R
  =L_mu tensor_tau (E direct-sum J^vee) tensor_tau L_mu
  =Q_L,
```

and the certified semi-free note proves that `Q_L -> L_mu` is a
quasi-isomorphism.  At every nonzero singular example, in particular
`Lambda=k[x]/(x^3)`, `L_mu` is not acyclic.  Hence (1.1) cannot be identified
with the ordinary tensor `Q_L`.

There is no paradox: tensoring two acyclic or non-`K`-flat complete twisting
complexes over `Lambda` can have nonzero ordinary homology.  That ordinary
tensor is a Tate/stable or Yoneda-level construction, not the standard derived
tensor over the algebra `Lambda`.

The claim that `U` is finite graded free as a left `T`-module justifies

```text
RHom_T(U,T)=Hom_T(U,T);
```

it does not justify dropping `^L` from tensor product over `Lambda`.  Likewise,
being bounded below with projective right-`Lambda` terms does not imply
`K`-flatness in the cohomological convention used here.  The usual automatic
criterion is bounded above projective/flat, and the twisting complex points in
the opposite direction.

Therefore the strict dg identity

```text
U tensor_Lambda U^R=Q_T
```

may be correct as an ordinary tensor identity, including its two-sided
twisting differential, while still failing to compute
`U tensor_Lambda^L U^R`.  The same defect remains after localization and is
even visible there by the acyclicity argument above.

To close strong canonicality one would need a genuine comparison using the
implementing bimodule over the Yoneda/singularity dg category (equivalently, an
explicit stable/Tate coend with its morphism action) and then prove that its
transport of Keller's category bimodule is `Q_L` with the stated map on it.
The frozen repair does not construct that comparison.  Ordinary algebraic
derived tensor cannot supply it.

## 2. What the direct sign and morphism checks do establish

The defect above occurs after the repaired morphism calculations; those
calculations themselves pass.

CKWW define the Yoneda differential and composition at
`references/items/arxiv/2109.11278v3/source/arxiv-source.tex`, lines
1150--1168, and the signed isomorphism `T^op -> Y(E,E)` at lines 1329--1373.
For `t` of tensor length `n` and homogeneous `x`, the factor
`(-1)^(n|x|)` in `chi_X` is correct.  The transported differential is

```text
partial_+(t) tensor x
 +(-1)^n t tensor d_X(x)
 +(-1)^n sum_i t s^(-1)f_i tensor m_i x.
```

Indeed, with total degree `q=n+|x|`, CKWW's first external face contributes
`(-1)^(q+1)`, while

```text
sum_i phi_(n+1)(t s^(-1)f_i)(s a_1 tensor ... tensor s a_(n+1))m_i
 =-a_1 phi_n(t)(s a_2 tensor ... tensor s a_(n+1)).
```

The length-`n+1` `chi_X` sign then forces exactly the displayed `(-1)^n`.
The internal bar faces give `partial_+`, and the last external face vanishes
because `J` annihilates `E`.

The precomposition action

```text
a dot f=(-1)^(|a||f|) f odot phi(a)
```

is the correct left action through `T^op`.  For a pure homogeneous
`g in Y_m(X,Y)`, CKWW's composition formula has sign
`(-1)^(m(n+|x|))`, exactly repair formula (1.7).  Associativity and the dg
Leibniz identity therefore give

```text
dK(g)-(-1)^|g|K(g)d=K(delta g),
K(h odot g)=K(h)K(g),
```

with graded `T`-linearity.  Boundedness ensures that a general homogeneous
Yoneda morphism has only finitely many relevant filtration components.  Thus
the objectwise-only defect in the earlier failed campaign attempt is genuinely
repaired.

## 3. Form stages, localization, module sides, and opposites

For `Omega_nc^p X`, an element `b tensor x` has degree `|x|-p`, so the
form-stage sign

```text
(-1)^(pn+n|x|)=(-1)^(n(|x|-p))
```

is correct.  Before stabilization the exponent is

```text
n+|x|-p+pn+n|x|,
```

whereas after insertion of `sum_i f_i tensor m_i` it is

```text
(p+1)(n+1)+(n+1)|x|+1;
```

these agree modulo two.  Hence repair formula (2.2) has no missing sign.  This
matches CKWW lines 1405--1415, 1495--1510, and 1621--1650.  Their singular
composition formula at lines 1508--1509 proves representative independence,
differential compatibility, and composition after passage to the colimit.

The side bookkeeping also passes.  CKWW use left `Lambda`-modules, equal to
Keller's right modules for `A=Lambda^op`.  Their selected functor is
`SY(E,-)` and targets

```text
per_dg(End_SY(E)^op)=per_dg(L_mu)
```

because `End_SY(E)=L_mu^op`; see CKWW lines 928--942, 1604--1711, and
1764--1776.  The precomposition action supplies the required graded opposite,
and the fixed source `B_infinity` opposite, tensor reversal, and arrow--ghost
conjugation are the same ones used by the certified weak comparison.

These checks prove an isomorphism of the actual selected dg functors at the
Yoneda and singular-Yoneda levels.  They do not turn its restriction to
ordinary `Lambda`-module maps into a standard derived-tensor kernel over the
one-object algebra `Lambda`; that is precisely the distinction missed in
Section 3 of the repair.

## 4. Keller's actual map and the unresolved comparison

Keller defines the adjoints at
`references/items/arxiv/1809.05121v10/source/arxiv-source.tex`, lines
525--574.  Over a field, expanding `H=F^!G^*` gives naturally

```text
H(X)(M,N)=RHom_A(M,N tensor_A^L X).
```

His null-subcategory and quotient construction at source lines 627--664 is
what defines the specified `Phi_A`.  Thus the target is not ambiguous: one
must transport this category bimodule through CKWW's selected functor.

The frozen repair instead asserts that this transport is

```text
X |-> U_L tensor_Lambda^L X tensor_Lambda^L U_L^R.
```

The contradiction in Section 1 shows that this formula cannot describe the
selected singular functor when `^L` has its standard meaning.  The valid
morphism-level formulas (1.6)--(2.4) suggest how a category-level stable coend
might be constructed, but no such coend and no natural comparison with
Keller's `F^!G^*` is given.  Therefore evaluating the ordinary tensor `Q_L`
does not yet evaluate Keller's specified transported kernel.

This is the first load-bearing failure.  All later equalities with
`kappa_mu`, although internally consistent, are conditional on the missing
identification.

## 5. Arbitrary-stage cells, signs, and nonzero multiplication

Conditional on having the correct transported diagonal, the two-cell
calculation passes.

CLW's basis sign at
`references/items/arxiv/2007.06895v3/source/Chen-Li-Wang-2021.tex`, lines
3201--3213, is

```text
sigma(n,p)=(n-p)p+(n-p)(n-p+1)/2.
```

Together with the form-stage sign and the fixed conjugations it gives

```text
w_0=beta_1^*...beta_p^* alpha_n...alpha_1
```

with positive zero-cell value for an `E` output and zero for a terminal
radical output.  On the reduced cell, coevaluation is ordered as
`sum_i m_i tensor f_i`, and

```text
sum_i beta_0^*(m_i)f_i=beta_0^*.
```

The remaining contractions give

```text
w_1=beta_0^*beta_1^*...beta_p^* alpha_n...alpha_1.
```

For a degree-`d` bimodule map, `|a|=-1` and graded left linearity turn

```text
D(a)=-a u |-> -a w_1
```

into `lambda(u)=(-1)^d w_1`.  The certified identification
`Theta(s d_univ(f))=-u f` therefore gives

```text
lambda(s d_univ(f))=-(-1)^d w_1 f,
```

which agrees with CLW's signed suspended coordinate at source lines
3771--3778 and 3843--3882.  Casimir insertion and
`sum_i f_i m_i=1` make both values stable at every form stage.

The non-square-zero test `Lambda=k[x]/(x^3)` is consistent with all of these
signs.  With `a=x`, `b=x^2` and duals `alpha,beta`, one has

```text
partial(alpha)=0,  partial(beta)=alpha^2,
partial(a)=alpha b,  partial(b)=0,
d_P(u)=v-alpha v a-beta v b+alpha u alpha b.
```

The dg section necessarily contains the arity-two term
`-[alpha|alpha]b`, dual to `barDelta(beta)=alpha tensor alpha`; hence the test
does not smuggle in a square-zero section.  On the odd Euler class,
`w=alpha a+2 beta b` and the degree-one coordinate gives
`lambda(u)=-w`, as required.  The induced derivation commutes with the actual
deformed differential.  Thus neither arbitrary `mu` nor the odd suspended
sign furnishes a counterexample to the cell formula.

The same example also makes the Section 1 obstruction concrete.  The regular
module `Lambda` is perfect and is killed in `SY`, so `U_L` is acyclic, while
the singularity category of the nonsemisimple self-injective algebra
`k[x]/(x^3)` is nonzero and hence `L_mu` and its diagonal `Q_L` are not
acyclic.  Standard derived tensor cannot identify the former with the latter.

## 6. Weak quasi-isomorphism and normalization

The weak comparison remains noncircular.  Primitive twisting leaves the
linear coefficient unchanged, the corrected forward map satisfies

```text
F_1^mu=pi_mu^* rho_mu,
```

`rho_mu` is a graded isomorphism and a cochain map, and `pi_mu^*` is a homotopy
equivalence because `P_mu` is the certified finite relative semi-free
diagonal with a bar deformation retract.  This proves that `F_1^mu` is a
quasi-isomorphism without using Keller's invertibility theorem.

Likewise, the split triangular normalization in
[`2026-08-07-215444-separable-triangular-normalization-and-proof.md`](2026-08-07-215444-separable-triangular-normalization-and-proof.md)
passes at the required `E=k^r` scope.  Its two strict `B_infinity`
restriction legs induce the identity on singular Ext, and the ordinary target
normalization is the standard separable-relative Hochschild comparison.  It
would preserve Keller's canonical map once the missing relative canonicality
comparison were proved; it cannot supply that comparison itself.

Thus `kappa_mu=rho_mu` is verified as an equality of the calculated ordinary
two-cell maps, but the assertion that `kappa_mu` is Keller's transported map is
not certified.

## 7. Comparison with the first audit after the independent verdict

The first audit and my provisional pass agree on the Yoneda signs, dg
naturality, all-stage stabilization, opposites, strict ordinary identity with
the two-sided twisting complex, cell order, suspended sign, arbitrary
multiplication, weak noncircularity, and split normalization.

The decisive disagreement is its lines 241--248.  It states that `U` is a
bounded-below complex of projective right `Lambda`-modules and therefore the
ordinary middle tensor computes the derived tensor.  That implication reverses
the relevant boundedness criterion and is false here.  It then uses derived
associativity to identify the localized derived tensor with `Q_L`, contradicting
the acyclicity calculation in Section 1 above.  Consequently its conclusion at
lines 250--261 that no derived replacement is hidden is not valid.

This issue was found only after my provisional verdict had been recorded and
the first audit was opened as a regression checklist.  It is the reason the
final verdict differs from the provisional one.

## Source and evidence locators

- CKWW, arXiv:2109.11278v3, TeX lines 1117--1268: relative bar/Yoneda dg
  category, differential, composition, and quotient model.
- CKWW, TeX lines 1329--1415 and 1495--1510: `T^op=Y(E,E)`, noncommutative
  forms, naturality, and singular stabilization.
- CKWW, TeX lines 1525--1590: the dg quotient/singular-Yoneda identification,
  under which perfect objects, including `Lambda`, are killed.
- CKWW, TeX lines 1604--1711 and 1736--1776: `End_SY(E)=L_mu^op` and the
  selected representable Morita functor.
- CKWW, TeX lines 1998--2087 and 2143--2228: Koszul--Moore twisting and derived
  localization.  These support the ordinary twisting model but do not turn the
  acyclic complete kernel `U_L` into a standard derived-tensor bimodule over
  `Lambda`.
- Keller, arXiv:1809.05121v10, TeX lines 525--574 and 627--664: the actual
  `F^!G^*`, its tensor--Hom expansion, null quotient, and specified `Phi_A`.
- Keller, arXiv:1911.00965v2, TeX lines 468--555: two-sided Koszul--Moore
  twisting and the diagonal.  This supports `Q_T`; it does not justify the
  false algebraic derived-tensor equality with `U`.
- CLW, arXiv:2007.06895v3, TeX lines 3201--3213, 3487--3509, 3771--3778, and
  3843--3882: basis signs, the small map, and the suspended-cell sign.
- [`2026-08-31-084137-semifree-dg-leavitt-resolution.md`](2026-08-31-084137-semifree-dg-leavitt-resolution.md):
  `Q_L -> L_mu`, cofibrancy, and `Theta:Q_L->P_mu`.
- [`2026-08-31-084520-canonical-action-on-corrected-resolution.md`](2026-08-31-084520-canonical-action-on-corrected-resolution.md),
  lines 29--72: the independently proved weak quasi-isomorphism.
- [`2026-08-31-130413-kx3-deformed-section-and-euler-test.md`](2026-08-31-130413-kx3-deformed-section-and-euler-test.md):
  the non-square-zero arity-two section and odd Euler sign test.

## Canonical implications

- The strong split-basic arbitrary-radical theorem is **not certified** by the
  frozen proof.  At the current evidence level its canonical-map identification
  remains open; this report does not refute the theorem.
- The earlier `PASS` report fails regression at its derived-tensor step.
- The weak split-basic arbitrary-radical `B_infinity` quasi-isomorphism remains
  `proved/agent`, as does the split relative-to-absolute normalization.
- The morphism-level signs, dg naturality, stabilization, strict ordinary
  twisting-diagonal identity, arbitrary-stage cell values, and suspended sign
  remain valid evidence.  What is missing is their proved identification with
  Keller's quotient-defined `Phi_A` through the selected category kernel.
- No conclusion about the circulation manuscript, split nonbasic algebras,
  nonsplit descent, or Keller's broader noetherian scope is made.
