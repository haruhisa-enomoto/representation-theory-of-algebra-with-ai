# The CM-Auslander determinant is an exact-boundary orientation

Date: 2026-08-10T05:28:20+09:00

Agent: codex

## Status

The determinant factorization below is proved/agent.  The finite-global-
dimension compiler for CM-finite Gorenstein algebras and the description of
stable Gorenstein-projectives over monomial algebras are proved/literature.
No Cartan counterexample is obtained.  The interpretation in the original
version of Section 3 was corrected at 2026-08-10T05:43:00+09:00: the stable
mesh determines `det(U)` because the projective correction block is strictly
off the determinant diagonal.  See
[`2026-08-10-054300-stable-mesh-not-projective-corrections-controls-the-ar-relation-sign.md`](2026-08-10-054300-stable-mesh-not-projective-corrections-controls-the-ar-relation-sign.md).

## 1. Determinant localization

Let `E` be a `k`-linear Hom-finite Krull--Schmidt exact category with only
finitely many indecomposable objects, enough projectives, and
Auslander--Reiten conflations ending at every indecomposable nonprojective.
Assume that every indecomposable has residue division algebra `k`.
Write

```text
G = direct_sum_i G_i,
H_ij = dim_k Hom_E(G_i,G_j).
```

Order the indecomposables with the nonprojectives `N` first and the
projectives `P` last.  For each `X` in `N`, write its Auslander--Reiten
conflation as

```text
0 -> tau X -> E_X -> X -> 0
```

and define its relation vector in the split Grothendieck lattice by

```text
r_X = [tau X] - [E_X] + [X].                         (1)
```

Let `U` be the square integer matrix whose `N`-columns are the vectors
`r_X` and whose `P`-columns are the standard basis vectors `[P]`.  Then

```text
det(H) det(U) = det(H_PP),                            (2)
```

where `H_PP` is the projective-projective principal block.

Let `M` be the matrix whose columns are

```text
[tau X] - [nonprojective part of E_X] + [X]
```

in the free lattice on the nonprojectives.  If `B` records the projective
parts of the middle terms, then

```text
U = [ M  0 ]
    [ B  I ],
```

so `det(U)=det(M)`.  In particular, this determinant is determined by the
stable AR mesh.

Indeed, the defining property of an Auslander--Reiten conflation gives an
exact sequence of functors

```text
0 -> Hom_E(-,tau X) -> Hom_E(-,E_X) -> Hom_E(-,X)
  -> S_X -> 0.
```

The split residue-field assumption gives `dim S_X(G_i)=delta_(i,X)`.
Evaluating at all summands of `G` therefore gives

```text
H r_X = e_X.                                         (3)
```

Consequently, in the order `N,P`,

```text
H U = [ I_N  H_NP ]
      [  0   H_PP ],                                 (4)
```

and taking determinants proves (2).

## 2. The CM-Auslander compiler

Let `R` be a split basic CM-finite finite-dimensional Gorenstein algebra and
let `G` be the sum of all indecomposable Gorenstein-projective `R`-modules.
For

```text
Gamma = End_R(G)^op,
```

the Cartan matrix of `Gamma` is `H` up to transpose.  The projective objects
of `Gproj R` are the indecomposable projective `R`-modules, so `H_PP` is the
Cartan matrix of `R`, again up to the harmless convention transpose.  Formula
(2) becomes

```text
det C(Gamma) det(M) = det C(R).                       (5)
```

Beligiannis proves that, for a CM-finite Artin algebra, the CM-Auslander
algebra has finite global dimension exactly when the host is Gorenstein.
Thus this is a genuine theory-first counterexample compiler:

```text
CM-finite Gorenstein R
    + opposite orientations of C(R) and its stable mesh M
    => Gamma has finite global dimension and det C(Gamma)=-1.   (6)
```

The quiver and relations of `Gamma` need only be produced after (6) has
selected a successful exact category.

Literature locator: Beligiannis, *On algebras of finite Cohen--Macaulay
type*, arXiv:1305.2311v1, `arxiv-source.tex` lines 3280--3313, especially
Corollary 6.8(5).

There is also an immediate low-dimensional exclusion.  If `R` has
nonprojective Gorenstein-projectives and Gorenstein dimension at most `2`,
Beligiannis's Corollary 6.8(3) gives

```text
gldim Gamma = 2.
```

Zacharia's global-dimension-two theorem then gives `det C(Gamma)=1`.
Consequently a nontrivial successful host for this compiler must have
Gorenstein dimension at least `3`.  In particular, `1`-Gorenstein
cluster-tilted algebras cannot work, even when their presentations are
nonmonomial.

## 3. Stable mesh versus projective boundary

The stable category determines `det(M)`: projective direct summands deleted
from an AR middle term contribute only to `B` and do not change the block-
triangular determinant.  It does not determine `det C(R)`, which belongs to
the projective subcategory of the chosen Frobenius model.  Formula (5) is
therefore a comparison between a stable mesh orientation and a projective
Cartan orientation.

The relevant pathology can genuinely begin in a triangulated category: seek
a finite algebraic triangulated category with negative stable mesh
determinant.  It must then be realized by a higher-Gorenstein Frobenius model
whose projective Cartan determinant has the opposite sign.  Claims 72--74
concern incomplete relative generators and do not measure the full stable
mesh determinant in (5).

## 4. The monomial route has no pathological stable core

Honma--Usui prove for every monomial algebra `R` that

```text
stable Gproj^Z(R)
  ~= product of D^b(k A_m),

stable Gproj(R)
  ~= product of stable module categories of self-injective Nakayama algebras.
```

The factors and orbit actions are explicit.  Thus a monomial host cannot
import a nonstandard or exotic triangulated pathology: its stable singular
core is always standard type `A`/Nakayama.  This does **not** by itself prove
that every monomial CM-Auslander algebra has determinant one, because (5)
still depends on the erased projective terms.  It does show that any negative
example in that class would have to pair its standard stable mesh with an
oppositely oriented projective Cartan boundary.

Literature locator: Honma--Usui, *The stable category of
Gorenstein-projective modules over a monomial algebra*,
arXiv:2407.04912v3, `main_20250607.tex` lines 2338--2404 and 2949--3001.

The exploratory QPA families with a perfect-path core and arbitrarily long
Gorenstein tails all gave determinant `1`; this remains scratch discovery
evidence and is not promoted to a finite classification claim.

## 5. Strategic consequence

The next construction search should not be restricted by the number of
simples.  It should search for nonselfinjective, nonmonomial, CM-finite
Gorenstein hosts of Gorenstein dimension at least `3` whose exact
Gorenstein-projective category is structurally known.  For each such family
the first calculation is the small stable mesh matrix `M`, not the quiver of
`Gamma`.  The decisive test is the sign in (5).

Promising mechanisms are finite triangulated categories with negative mesh
orientation, inequivalent Frobenius realizations of the same stable category,
and orbit or descent constructions which change the projective Cartan
boundary.  A
blind continuation of the rank-two presentation census is only a regression
and verification lane; it does not target the newly isolated boundary datum.

## Canonical implications

- A Han-style theory-first compiler exists at arbitrary rank: take the
  CM-Auslander algebra of a CM-finite Gorenstein host.
- Its determinant compares the stable mesh orientation with the projective
  Cartan orientation as in (5); the stable category determines the former but
  not the latter.
- Nontrivial hosts of Gorenstein dimension at most `2`, including
  cluster-tilted algebras, are excluded because their CM-Auslander algebras
  have global dimension `2` and Cartan determinant `1`.
- Monomial hosts have only standard type-`A`/Nakayama stable singular cores,
  so a successful pathology-first construction should now move outside the
  monomial class unless it explicitly attacks the projective boundary.
