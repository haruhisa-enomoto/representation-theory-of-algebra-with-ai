# Independent audit of the Keller--CKWW derived-kernel square

Date: 2026-08-31T14:25:44+09:00
Agent: Codex (`/root/keller_derived_square_auditor`)

## Scope and method

This is a mathematical-correctness audit of commit `bfe31bc1`, especially
[`2026-08-31-135748-keller-ckww-derived-kernel-square.md`](2026-08-31-135748-keller-ckww-derived-kernel-square.md).
It is not an exposition, novelty, or manuscript review.  The exact theorem
under audit is the strong canonical-map statement for every finite-dimensional
split basic algebra over an arbitrary field, with arbitrary radical
multiplication.  Thus `A=Lambda^op`, Keller uses right `A`-modules, and the
linear coefficient of the asserted `B_infinity` lift must induce Keller's
specified `Phi_A`.  No split-nonbasic or nonsplit assertion is considered.

I first checked the new proof, the cited earlier proof records, and the local
primary sources.  I reached the provisional verdict below before reading
[`2026-08-31-134332-independent-audit-of-twisting-kernel-repair.md`](2026-08-31-134332-independent-audit-of-twisting-kernel-repair.md).
I then read that report only to test whether its surviving Keller/CKWW kernel
objection had been closed.

## Verdict

**NOT YET CERTIFIED.**

Formula (1.1), Keller's null-subcategory descent, the two-sided twisting
diagonals, the finite bar--cobar section, and the corrected suspended-cell sign
are valid.  The new note also gives the right objectwise graded formula for the
comparison between `Y(E,X)` and a left twisting module and correctly observes
that boundedness removes the product/completion issue.

The first load-bearing unsupported assertion is nevertheless earlier than the
enveloping square: at note lines 119--162, formula (2.3) is promoted from an
objectwise graded identification to a **natural dg identification of
functors** between CKWW's main relative-bar generator functor and the appendix
Koszul--Moore functor.  The proof does not define the appendix-side enhanced
functor on a general homogeneous Yoneda morphism

```text
g in Y_m(X,Y)=Hom_E((sJ)^tensor m tensor_E X,Y),
```

does not give the induced `T`-linear map between the two twisting modules, and
does not check naturality with CKWW composition, the left-module/right-module
duality, and the final opposite.  CKWW's published calculation proves the
displayed nested contraction for `X=E`, hence the endomorphism algebra
`Y(E,E)=T^op`; the appendix constructs a Koszul--Moore equivalence, but the
source does not identify these two dg quasi-functors.  An objectwise family of
complex isomorphisms is not yet a dg-natural transformation or an isomorphism
of the implementing Morita bimodules.

Consequently the natural enveloping square (3.3) and class equality (3.6) do
not yet follow.  No counterexample to the theorem or to the proposed square
was found.  This is a genuine proof gap, but it is plausibly repairable by an
explicit morphism-level comparison; it is not evidence that the theorem is
false.

## Findings on the eight required points

### 1. Expansion of Keller's right adjoint: proved

Keller defines

```text
G=id tensor i,                  F=i tensor id,
G^*(X)=M_i tensor_B^L X,        F^!(Y)=RHom_B(M_i,Y)
```

at `references/items/arxiv/1809.05121v10/source/arxiv-source.tex`, lines
525--574.  Evaluating at `(L,M)` gives

```text
H(X)(L,M)
 =RHom_B(M(B,L), M(B,M) tensor_B^L X).
```

Over a field Keller may take `B=A` (source lines 797--800), and the canonical
equivalence sends `M(B,L)` and `M(B,M)` to `L` and `M`; compare source lines
627--641.  Hence the preceding display is naturally

```text
RHom_A(L, M tensor_A^L X).
```

The order of the tensor factors agrees with Keller's right-module convention.
This derivation uses the defining tensor--Hom adjunction for `F^!`; it neither
identifies `F^!` with `F^*` nor assumes that `F^!` preserves a chosen
cofibrant truncation.  Main-note lines 50--78 are correct.

### 2. Keller's quotient and the exact map `Phi_A`: proved

Keller's completed singular morphisms are the stated truncation colimit;
source lines 467--507 give

```text
colim_q Hom_D(A^e)(A,Sigma^d sigma_(<=q)P)
  =Hom_sgh(A^e)(A,Sigma^d A).
```

At source lines 642--650, `H` carries the closure of projective enveloping
modules under finite extensions to the null subcategory `N` and induces the
functor out of `sgh(A^e)`.  Source lines 651--664 prove that extension along
the dg quotient `p:M->S` factors through the quotient by `N` and takes the
category diagonal to `I_S`.  Source lines 797--808 give the corresponding
complex-level truncation colimit.  Thus applying the natural tensor action of
point 1 stagewise, then passing through Keller's quotient, recovers his
specified `Phi_A`, not an arbitrary action with the same source and target.
Main-note lines 80--93 are concise but mathematically correct.

### 3. Formula (2.3) and the main/appendix functor comparison: unsupported

There are valid subclaims here:

- CKWW define
  `Y(X,Y)=product_(n>=0) Hom_E((sJ)^tensor n tensor_E X,Y)` and its differential
  and composition at
  `references/items/arxiv/2109.11278v3/source/arxiv-source.tex`, lines
  1117--1185.
- If `X` is a bounded finite-dimensional complex, then in each total degree
  only finitely many tensor lengths occur.  Therefore the product equals the
  direct sum degreewise; no completion is introduced.
- For `X=E`, CKWW's formula at source lines 1329--1372 is exactly the nested
  contraction with the `(-1)^n` suspension sign and yields
  `T^op -> Y(E,E)`.  Its differential check identifies the bar multiplication
  face with `partial_+`.
- Objectwise, the same finite duality identifies
  `T tensor_E X` with `Y(E,X)`.  The extra external bar face is the twisting
  term coming from the `Lambda`-action on `X`, while `d_X` supplies the
  internal term.  With the appropriate left twisting convention, (2.3) is a
  correct graded formula.

What is missing is the functor-level assertion made at main-note lines
159--162.  CKWW's main route is a dg category with higher relative-bar
morphisms and composition given at source lines 1150--1168.  The appendix is
written for right modules and comodules (source lines 2035--2087), and the
passage relevant to left `Lambda`-modules uses duality and an opposite (source
lines 2133--2140).  The new proof suppresses this opposite in (2.3), and it
checks neither the action of an arbitrary `g in Y_m(X,Y)` on the twisting
modules nor compatibility with Yoneda composition.  Accordingly, the family
`chi_X` has not been proved to be a dg-natural isomorphism between the selected
quasi-functors.  This is a fixable omission in construction, but it is
load-bearing rather than expository.

### 4. Stabilization versus derived localization: unsupported as a functor statement

At the generator and endomorphism-algebra level, the intended identification
is correct.  CKWW's singular stabilization and its sign are at source lines
1495--1510.  Their Casimir-compatible form-stage square is at lines
1621--1654.  The appendix identifies `T=Omega_E C` and proves that the map
`T->L` is the derived localization inverting

```text
V tensor_E T -> T
```

at source lines 2143--2228.  Thus the stabilization of `E` corresponds to the
multiplication morphism inverted by `T->L`.

However, equation (2.7) is asserted as an identification of the whole selected
generator functor, not just its value and endomorphism algebra at `E`.  That
extension needs the dg-natural comparison missing in point 3.  Once an
implementing bimodule comparison is supplied, the restriction of two-sided
category-bimodule extension is indeed

```text
L tensor_T^L - tensor_T^L L.
```

Without it, this point remains unsupported rather than false.

### 5. The natural enveloping square (3.3): unsupported

The proposed square is formally the correct one: point 1 identifies Keller's
upper functor with derived tensor action, and a verified dg Morita functor
would transport that action by two-sided tensor products.  Restriction to `E`
does not intrinsically lose data.  CKWW prove that `E` generates and obtain
the dg Morita equivalences from its endomorphism algebra at source lines
1736--1751 and 1762--1776.  Therefore restriction is conservative on the
relevant perfect dg category after the Morita identification is fixed.

But main-note lines 224--230 verify only the objectwise value of the two paths
at `(E,E)`.  Equality of these complexes and of their two endomorphism actions
does not, without point 3, produce the claimed natural square of quasi-functors
or category bimodules.  Hence naturality on morphisms representing singular
classes has not been established.  Keller's truncation/quotient mechanism from
point 2 would allow the square to apply to singular classes once such a square
exists; it does not construct the missing square.

### 6. The diagonal models and equation (3.6): unsupported in its final conclusion

The models themselves are proved.  For the canonical twisting cochain
`tau:C->T=Omega_E C`, the two-sided complex

```text
Q_T=T tensor_tau C tensor_tau T
```

is the correct cofibrant relative model of the `T`-diagonal.  The acyclic
twisting-cochain criterion and enveloping transport are at
`references/items/arxiv/1911.00965v2/source/HochschildCohomologyAndKoszulDuality.tex`,
lines 468--498 and 510--555.  Here `E=k^r` makes the relative cells projective,
and nilpotence of `J` gives a finite coradical filtration.  The resulting
semi-free model, its base change

```text
Q_L=L tensor_T Q_T tensor_T L,
```

and the dg isomorphism `Theta:Q_L->P_mu` are checked in
[`2026-08-31-084137-semifree-dg-leavitt-resolution.md`](2026-08-31-084137-semifree-dg-leavitt-resolution.md),
lines 31--78 and 80--216.  The finite bar--cobar map `iota_KM` and
`pi_mu iota_KM=1` are correctly proved in
[`2026-08-31-132007-twisting-kernel-canonicality-repair.md`](2026-08-31-132007-twisting-kernel-canonicality-repair.md),
lines 99--156.

Thus no strict equality of full-bar representatives is needed.  Nevertheless,
the derived class equality

```text
[K_z iota_KM]=[kappa_mu(z)]                              (3.6)
```

requires the natural square from point 5.  Correct cofibrant models alone do
not identify two independently constructed morphisms out of the diagonal.
The models are proved; equation (3.6) is unsupported.

### 7. Multiplication-independence of `kappa_mu`: unsupported

The underlying graded algebras and object complexes are independent of `mu`.
CKWW source lines 435--576 show that `mu` enters the dg tensor and Leavitt
algebras through `partial_+` and `partial_-`, while their underlying graded
generators and relations are fixed.  The underlying map in the canonical cone
homotopy is also independent of `mu`; source lines 1453--1464 show that the
actual multiplication enters its differential identity.  Likewise, the
Casimir stabilization at source lines 1621--1654 is graded and
multiplication-independent.

These observations justify multiplication-independence for the objectwise
graded transform (2.3).  They do not yet prove it for the claimed map

```text
kappa_mu:C_sg,R,E(Lambda,Lambda)^op
          ->Hom_(L_mu^e)(P_mu,L_mu).
```

That map is induced by the action on singular **morphisms**, and the new proof
does not give its arbitrary-Yoneda-morphism or arbitrary-form-stage formula.
In particular, it does not calculate simultaneously the `J`-output action,
the general CKWW cone homotopy, Casimir stabilization, word reversal,
`B_infinity` opposite, arrow--ghost conjugation, and all Koszul signs.  The
square-zero calculation in
[`2026-08-07-212655-split-action-and-separability-boundary.md`](2026-08-07-212655-split-action-and-separability-boundary.md),
lines 105--158, verifies the two small-cell values in the square-zero model;
it does not by itself show that the deformed Keller/CKWW morphism-level
transform has the same underlying graded map.  Thus the reliance on the
square-zero calculation has not proved cochain or class equality at arbitrary
`mu`.

### 8. The signed map and identification with `Phi_A`: unsupported

The sign in (4.3)--(4.4) is correct.  CLW identify a homogeneous degree-`d`
map with its suspended coordinate by

```text
phi |-> (-1)^d s^(-1)phi(u),
```

at `references/items/arxiv/2007.06895v3/source/Chen-Li-Wang-2021.tex`, lines
3771--3778.  Their primal-generator calculation is at source lines
3843--3882.  Hence coordinate `s^(-1)w` does mean
`phi(u)=(-1)^d w`, and graded bimodule linearity with
`Theta(s d_univ(f))=-uf` gives `-(-1)^d w f`.

The weak comparison identity

```text
F_1^mu=pi_mu^* rho_mu
```

and the quasi-isomorphism of `F_1^mu` are independent of Keller's
invertibility theorem; see
[`2026-08-31-084520-canonical-action-on-corrected-resolution.md`](2026-08-31-084520-canonical-action-on-corrected-resolution.md),
lines 29--72.  Thus the weak theorem is noncircular.

What remains unsupported is (4.5) for every singular cochain, because point 7
has not identified `kappa_mu` with those signed small-cell formulas.  Therefore
(5.2)--(5.3) do not yet identify the weak comparison with Keller's `Phi_A`.
The final inference is noncircular if its premise is proved, but its
canonicality premise is currently missing.

## First gap and sufficient repair

The first exact unproved map is the natural dg comparison

```text
chi: (X |-> Y(E,X))  ==>  (left Koszul--Moore twisting functor on X),
```

asserted after formula (2.3), not Keller's formula (1.1).  A sufficient repair
would provide one of the following equivalent pieces of evidence:

1. define the twisting-side enhanced functor on every homogeneous
   `g in Y_m(X,Y)`, write the induced `T`-linear morphism explicitly, and prove
   that the maps `chi_X` commute with the Yoneda differential and composition,
   including the left/right duality and final opposite; or
2. construct an explicit quasi-isomorphism of the dg Morita bimodules
   implementing the main CKWW and appendix functors, whose component at `E`
   is CKWW's signed nested contraction.

The repair must then show that the stabilization transformation is carried to
the localized multiplication map and pass this comparison to enveloping
bimodules.  This would produce (3.3) in `D(L_mu^e)` and, after Keller's
truncation quotient, (3.6).  Finally it must evaluate the resulting
morphism-level formula on arbitrary `E`- and `J`-output cochains at an
arbitrary form stage, checking the Casimir, opposite, and Koszul signs.  The
already proved small diagonal and signed coordinate would then make
`kappa_mu=rho_mu` and (5.2)--(5.3) follow.

## Comparison with the previous repair audit

The new note closes two parts of the previous objection: it correctly expands
Keller's `F^!G^*`, and it replaces the formerly asserted strict equality of
chosen bar cochains by the appropriate desired equality in `D(L_mu^e)`.  It
also supplies the right objectwise candidate `chi_X` for comparing the two
CKWW routes.

The previous report's exact Keller/CKWW kernel objection is **not closed**.
The missing comparison has moved to the unproved dg naturality of `chi` and
therefore to the existence of the enveloping square (3.3).  Until that
functor-level comparison and the arbitrary-stage morphism calculation are
written, equation (3.6) remains an asserted consequence rather than a proved
derived equality.
