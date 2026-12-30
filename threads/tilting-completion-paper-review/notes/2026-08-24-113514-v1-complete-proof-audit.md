# Complete proof audit of Chang--Tang, arXiv:2608.20722v1

Date: 2026-08-24T11:35:14+09:00<br>
Agent: codex<br>
Type: literature

## Verdict

**Pass.**  I found no mathematical gap in Wen Chang and Quanyu Tang,
*Tilting Completion and Full-Rank Self-Orthogonal Modules*,
arXiv:2608.20722v1.  Every internal lemma, proposition, theorem, corollary,
and mathematical remark was checked in dependency order.  Every external
result carrying a proof step was matched to its exact statement and
hypotheses.  The four principal conclusions are therefore
`proved/literature` at the scope stated in v1.

The only correction produced by this audit concerns how the result is entered
in this repository, not the paper.  Chang--Tang prove the universal
equivalence of the Self-orthogonal Wakamatsu-tilting and Self-orthogonal
Faithful Conjectures over **finite-dimensional algebras over fields**.  The
existing repository nodes `RankWT_all` and `SFC_all` quantify over all Artin
algebras.  The complex counterexamples refute both broader universal nodes,
but the paper does not prove the reverse universal implication at that broader
scope.

This report assumes familiarity with finite-dimensional algebras, bounded
homotopy categories of projectives, self-orthogonal and generalized tilting
modules, and one-point extensions.  All modules below are finitely generated
left modules unless an opposite-algebra transport is stated.

## Exact target and principal conclusions

The audited source is the exact TeX of arXiv:2608.20722v1, announced
2026-08-24:
`Tilting-completion-self-orthogonal.tex`.
Here `|T|` is the number of pairwise nonisomorphic indecomposable summands of a
basic representative, and `n(A)` is the number of simple `A`-modules.

The formal-environment inventory of that source is one problem, five theorem
environments, eight lemmas, two propositions, four corollaries, and seven
remarks.  The dependency audit below covers all 27: the three principal
theorem statements in the introduction are proved in later sections, and each
remaining theorem, supporting statement, and mathematical remark is addressed
at the point where its dependencies enter.

The following four conclusions pass.

1. There is a finite-dimensional basic connected quasi-hereditary complex
   algebra `B` and a faithful basic pretilting `B`-module `M` with
   `|M|=n(B)` which is not a summand of any tilting module (Theorem 1.1,
   source lines 239--245).
2. The same `M`, viewed over `B^op` to match Enomoto's right-module
   convention, refutes Enomoto's rank Wakamatsu-tilting conjecture.  A
   one-point extension then gives a finite-dimensional basic connected
   quasi-hereditary complex algebra `Gamma` and a nonfaithful basic
   self-orthogonal `Gamma`-module `T` of finite projective dimension with
   `|T|=n(Gamma)`; it has no tilting completion (Theorem 1.2, lines
   278--292).
3. Over the class of all finite-dimensional algebras over fields, universal
   validity of the Self-orthogonal Wakamatsu-tilting Conjecture is equivalent
   to universal validity of the Self-orthogonal Faithful Conjecture.  The
   reverse direction is by contraposition and changes the algebra to a
   one-point extension (Corollary 6.5 and Remark 6.6, lines 1414--1438).
4. There is a finite-dimensional basic connected quasi-hereditary complex
   algebra `Lambda` and a basic pretilting module `L` with
   `|L|=n(Lambda)-1` which is not a summand of any tilting module (Theorem
   1.3, lines 306--313).

## Dependency-level proof audit

### 1. Complexes as modules and the Ext comparison

Let `R_N` be the radical-square-zero line algebra used in the paper and put
`B=A tensor_k R_N`.  The idempotents and arrows identify left `B`-modules
with complexes of left `A`-modules supported in degrees `[0,N]`; the arrow
orientation and left-module convention agree (lines 391--422).

For such a complex `X`, the paper constructs a natural exact sequence

```text
0 -> rho X -> Q(X) -> X -> 0,
```

where `Q(X)` is projective when the terms of `X` are projective over `A`.
The component formulas, including the minus sign in the differential on
`rho X`, give a chain map and the stated kernel.  Iteration ends in the final
stalk `rho^N X=S_N(X^0)`, so `pd_B X<=N` (lines 453--501).

The critical comparison

```text
Ext_B^r(X,Y) = Hom_{K^b(A-mod)}(X,Y[r])       (r>=1)
```

is correct when every term of `X` is projective over `A` (lines 509--570).
For `r=1`, every module extension is degreewise split; its off-diagonal
differential is exactly a chain map `X -> Y[1]`, and changing splittings
changes it by a null-homotopy.  For `1<=r<=N`, dimension shifting through
the canonical sequence gives `rho^{r-1}X`; the terms deleted by its brutal
truncation cannot map, or contribute a homotopy, into `Y[1]`.  For `r>N`,
both sides vanish by the projective-dimension bound and disjoint supports.
Naturality and Baer addition are respected.

### 2. Transfer from a full-rank non-generating presilting complex

Suppose `A` is basic over an algebraically closed field and `P^bullet` is a
basic presilting complex with `|P^bullet|=n(A)` but
`thick(P^bullet) != K^b(proj A)`.  After shifting it into its smallest support
interval `[0,N]`, the construction takes `B=A tensor R_N` and

```text
M = P direct-sum Q,
Q = direct-sum_{0<=i<N,1<=j<=n(A)} D_i(Ae_j).
```

The transfer theorem (lines 576--722) is valid in every asserted component:

- the radical computation gives `n(B)=(N+1)n(A)` and shows `B` is basic;
- a minimal indecomposable projective complex remains an indecomposable
  `B`-module, distinct minimal summands remain distinct, and none is a
  contractible disk, so `M` is basic of full rank;
- the Ext comparison and contractibility of the disk summands prove finite
  projective dimension and all positive self-Ext vanishings;
- writing `epsilon=epsilon_0+...+epsilon_{N-1}`, the module
  `Q=B(1 tensor epsilon)` is faithful.  In particular, an element annihilating
  `R_N epsilon` is first forced to be a scalar multiple of the last vertex
  idempotent, then the last arrow forces that scalar to vanish.  Tensoring the
  two faithful finite-dimensional representations is injective;
- if `M` were tilting, applying the exact underlying-complex functor to its
  coresolution would put `U(B)=A[-N]` in `thick(P^bullet)`, contradicting the
  non-generation hypothesis;
- if `M` merely occurred as a summand of a tilting module, Miyashita's rank
  theorem gives the same `n(B)` indecomposable summands on both sides.  Their
  additive closures would coincide, making `M` tilting and yielding the same
  contradiction.

Chan's tensor-product theorem applies to the quasi-hereditary algebra `A` and
the directed algebra `R_N`, so `B` is quasi-hereditary when `A` is (lines
727--740).

### 3. The geometric input

Krah's rational surface supplies the explicit object

```text
O direct-sum (direct-sum_i O(D_i)[2]) direct-sum O(F)[4]
  direct-sum O(2F)[6],
```

with thirteen indecomposable summands.  It is presilting but does not generate.
Hille--Perling supply a tilting bundle on the surface whose endomorphism
algebra is quasi-hereditary, and Kalck records both the finite-dimensional
finite-global-dimension realization and the `K_0` rank `13`.  Under the
derived equivalence, shifts and opposites preserve the required presilting,
rank, non-generation, basicness, and Morita properties.  The derived category
cannot decompose because the surface is connected; hence the basic algebra is
connected.  The transfer theorem then proves the full-rank counterexample
(lines 742--826).

### 4. Wakamatsu and Enomoto consequences

For a finite-dimensional algebra of finite global dimension, every Wakamatsu
tilting module is tilting: finite global dimension gives finite projective
dimension and finite finitistic dimension, exactly the hypotheses of
Mantese--Reiten Proposition 4.4(i) (lines 854--865).  Since a
quasi-hereditary algebra has finite global dimension, the constructed `M`
cannot be Wakamatsu tilting.

Enomoto's results then apply with the correct direction after passing to the
opposite algebra: `M` has no Bongartz completion in his sense;
`M^perp` has no finite cover; and it is not covariantly finite (lines
867--908).  These statements do **not** refute the ordinary Wakamatsu Tilting
Conjecture, whose premise already assumes Wakamatsu tilting.  The paper's
separate observation that `M` is not tau-rigid is also correct: full-rank
tau-rigidity would make `M` tau-tilting, and Zhang's exact finite-projective-
dimension self-orthogonal criterion would then make it tilting (lines
924--931).

### 5. One-point reduction to a nonfaithful full-rank module

For a self-orthogonal full-rank module `M` which is not Wakamatsu tilting, the
successive-minimal-approximation argument must encounter a nonmonomorphic
minimal left `add(M)`-approximation `g:U->M^0` with `U in {}^perp M`.
Otherwise the monomorphic approximations splice to the infinite exact
coresolution in the definition of a Wakamatsu tilting module (lines
961--1006).

For the one-point extension

```text
Gamma = ( B  U )
        ( 0  k )
```

the paper's triple-module convention, the new simple's projective
presentation, and every displayed Ext formula were checked directly.  The
degree-one connecting homomorphism is `a |-> a g`, with the variables and
module sides as stated (lines 1016--1153).

Set `C_g=(M^0,k,g)` and `T=iota(M) direct-sum C_g`.  The four Ext blocks
between `iota(M)` and `C_g` vanish: in degree one by the approximation
property, and in higher degrees by `U in {}^perp M` and the one-point Ext
formulas.  Left minimality of `g` makes every idempotent endomorphism of
`C_g` either zero or one, so `C_g` is indecomposable.  Consequently `T` is
basic and `|T|=n(Gamma)`.  A nonzero `u in ker(g)` gives the nonzero matrix
element with upper-right entry `u`, which annihilates both summands of `T`.
The radical, central-idempotent, and heredity-ideal calculations correctly
preserve basicness, connectedness, and quasi-heredity (lines 1166--1363).

Applied to the complex example, finite global dimension also gives
`pd_Gamma T<infinity`.  Nonfaithfulness rules out tilting, and Miyashita's
rank theorem again rules out a larger tilting completion (lines 1379--1406).
Together with the fixed implication “Wakamatsu tilting implies faithful,” the
one-point reduction proves the universal finite-dimensional equivalence by
contraposition (lines 1414--1438).

### 6. The rank-`n-1` construction

For a pretilting module `T`, the condition `A in thick(T)` is equivalent to
the generalized tilting coresolution axiom.  The reverse direction passes to
a projective resolution of `T`, which is a tilting complex, and uses Wei's
module/complex characterization (lines 1459--1492).

For the regular one-point extension

```text
Lambda = ( B  B )
         ( 0  C ),
```

restriction `X |-> eX` is exact and preserves projectives.  The cited
one-point-extension theorem gives an Ext-surjection in degree one and
Ext-isomorphisms in higher degrees; hence it sends pretilting modules to
pretilting modules.  Restricting a tilting coresolution gives
`eLambda = B direct-sum B` in `thick(eT)`, so restriction also sends a
generalized tilting module to a tilting `B`-module (lines 1502--1592).

Now take `L=iota(M)`.  The radical and heredity-ideal computations show that
`Lambda` is basic, connected, and quasi-hereditary.  Exact full faithfulness
and projective preservation give
`pd_Lambda L=pd_B M` and identify all self-Ext groups.  Thus `L` is basic
pretilting with `|L|=n(B)=n(Lambda)-1`.  Any tilting completion over `Lambda`
would restrict to a tilting completion of `M` over `B`, which is impossible
(lines 1602--1708).  The final annihilator, product, and stabilization
remarks (lines 1710--1742) follow by direct matrix and componentwise
calculations.

## Load-bearing source audit

| Source | Exact checked locator | Role and result |
|---|---|---|
| Krah, *A phantom on a rational surface* | arXiv:2304.01269v2, `phantom_on_rat_surface.tex`, lines 313--342 | The surface, the maximal non-full exceptional collection, and the explicit shifted 13-summand presilting non-generator match exactly. |
| Kalck, *A remark on phantom categories and motives* | arXiv:2304.08417v1, `arxiv-source.tex`, lines 263--296 and 329--362 | `K_0=Z^13`, finite-dimensional finite-global-dimension realization, quasi-heredity, and the full-rank non-partial-silting interpretation match. |
| Hille--Perling, *Tilting bundles on rational surfaces and quasi-hereditary algebras* | arXiv:1110.5843v1, `arxiv-source.tex`, lines 487--534 | Supplies the required tilting bundle and one with quasi-hereditary endomorphism algebra. |
| Chan, *Some homological properties of tensor and wreath products of quasi-hereditary algebras* | arXiv:1212.2842v1, `arxiv-source.tex`, lines 216--224 | Tensor products are quasi-hereditary for the product order. |
| Miyashita, *Tilting Modules of Finite Projective Dimension* | `miyashita-tilting-finite-pd.txt`, lines 450--485, printed p. 124 | Theorem 1.19 and its corollary give the exact rank equality.  The scanned source page was also visually checked. |
| Mantese--Reiten, *Wakamatsu tilting modules* | `mantese-reiten-wakamatsu-tilting-2004.txt`, lines 778--823, printed pp. 546--547 | Proposition 4.4(i) gives precisely the finite-pd plus finite-finitistic-dimension criterion.  The scanned source page was also visually checked. |
| Enomoto, *Maximal self-orthogonal modules and a new generalization of tilting modules* | arXiv:2301.13498v2, `arxiv-source.tex`, lines 437--474, 575--630, and 1106--1110 | Definitions and Propositions 2.12(2), 3.9, 3.10, 3.12, and Conjecture 5.9 have the required directions and right-module conventions. |
| Chen--Li--Zhang--Zhao, *Comparing tau-tilting modules and 1-tilting modules* | arXiv:2501.02466v1, `arxiv-source.tex`, lines 390--425 | Exact SWC, SFC, S-tau-C definitions and the fixed-algebra implication chain. |
| Zhang, *Self-orthogonal tau-tilting modules and tilting modules* | arXiv:1911.07667v4, `arxiv-source.tex`, lines 267--284 | The exact finite-pd self-orthogonal tau-tilting characterization used in the remark. |
| Asadollahi--Padashnik--Sadeghi--Treffinger, *Extending (tau-)tilting subcategories and (co)silting modules* | arXiv:2208.12703v1, `arxiv-source.tex`, lines 347--403 | The left-module convention and Proposition 2.3(3),(4) match the restriction argument. |
| Wei, *Semi-tilting complexes* | *Israel J. Math.* 194 (2013), 867--893, DOI [10.1007/s11856-012-0093-1](https://doi.org/10.1007/s11856-012-0093-1), pp. 881--884 | Remark 3.3, Theorem 3.5, and Corollary 3.7 give the exact module/tilting-complex characterization. |

Happel's split-extension description is reproved in the paper, so it is not a
black-box dependency.  The remaining citations are definitions, historical
attributions, or independent comparisons and carry no step in a principal
proof.  Their roles were classified; none creates an unexamined logical edge.

## Exact consequences for this repository

### Resolved negatively

- **`FDA23-054` is refuted/literature.**  Its frozen assertion says that a
  self-orthogonal module of finite projective dimension with `n(A)`
  indecomposable summands is tilting.  Theorem 1.1 supplies a faithful example
  with exactly those hypotheses which is not even a summand of a tilting
  module.  This is an exact match after the routine left/right opposite
  transport.
- **The all-Artin universal rank-Wakamatsu node is refuted.**  The example is
  a finite-dimensional complex algebra, hence an Artin algebra, and `M` is
  self-orthogonal, full rank, and not Wakamatsu tilting.
- **The all-Artin universal SFC node is refuted.**  The one-point example is a
  finite-dimensional complex algebra and supplies a nonfaithful
  self-orthogonal full-rank module, even with finite projective dimension.

### New equivalent-strength statement

If `RankWT_fd-all` and `SFC_fd-all` denote universal validity over all
finite-dimensional algebras over fields, then

```text
RankWT_fd-all <=> SFC_fd-all.
```

The implication from rank-Wakamatsu to faithfulness is fixed-algebra.  The
reverse is universal-only: a counterexample over `B` is sent to a
counterexample over a one-point extension `Gamma`.  No fixed-algebra reverse
implication is asserted.

### Questions not settled

- `FDA23-056` is not refuted.  The Atlas question starts with an
  almost-complete **tilting** (hence partial-tilting) module and asks whether
  it has finitely many complements.  Chang--Tang's rank-`n-1` module is only
  pretilting and has zero complements; zero is finite.
- `FDA23-048` and `FDA23-049` are summand upper bounds and are compatible with
  the examples, which have equality rather than too many summands.
- `FDA23-057` concerns the dual regular module and is not decided by these
  examples.  Its previously recorded implication from `FDA23-054` is now only
  a failed sufficient route, not evidence against `FDA23-057`.
- The Self-orthogonal tau-tilting Conjecture remains open: `M` is not
  tau-rigid, hence not tau-tilting.
- The ordinary Wakamatsu Tilting Conjecture remains open because `M` is not a
  Wakamatsu tilting module.
- Gorenstein symmetry is unaffected.  The constructed quasi-hereditary
  algebras have finite global dimension.

## Mechanical regression

The exact v1 TeX compiled successfully to 21 pages in three passes after
disabling microtype font expansion to accommodate the local bitmap-font
environment.  The final log has no undefined citation or cross-reference
warning.  Its only warning is a small overfull box in the historical
introduction; this has no mathematical content.

## Canonical implications

- Record P1--P4 in the review thread as `proved/literature` for exact v1.
- Record the complex counterexamples as refutations of the all-Artin
  `RankWT_all` and `SFC_all` nodes.
- Record `RankWT_fd-all <=> SFC_fd-all` separately, with the reverse arrow
  marked universal-only and algebra-changing.
- Change frozen `FDA23-054` from partial/open to `refuted/literature` and keep
  the scope guards for `FDA23-056`, `FDA23-057`, S-tau-C, ordinary WTC, and
  Gorenstein symmetry.
