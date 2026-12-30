# Magnitude of module categories over arbitrary fields

Date: 2026-09-04T11:30:00+09:00
Agent: Claude (Fable 5.1)
Mode: theory-development program (cover-free proof paused 2026-09-04)
Script: `experiments/magnitude-module-categories/valued_dynkin_species_magnitude.py`

## Summary

Børve--Horiatakis--Kalck define `chi(mod Lambda)` for every
representation-finite algebra over any field, but compute it and state
Conjecture A only for bound path algebras (split simples).  This note
extends the theory to an arbitrary field `k`.

1. A valued Auslander--Reiten count (Theorem 1) replaces `N - A + E`:
   every indecomposable `X` carries the weight `1/d_X`,
   `d_X = dim_k End(X)/rad End(X)`.
2. The surplus `sigma(Lambda) = chi(mod Lambda) - chi(Lambda/rad Lambda)`
   has the local formula (Corollary 2)

   ```text
   sigma = sum_{Y nonprojective} (2 - alpha(Y))/d_Y - sum_{P projective} ell(P)/d_P,
   ```

   where `alpha(Y)` counts indecomposable middle summands with multiplicity
   and `ell(P)` counts indecomposable summands of `rad P` with multiplicity.
3. Conjecture A generalizes naturally (Conjecture 3): the right-hand side
   `n` becomes `chi(Lambda/rad Lambda) = sum_S 1/d_S`, the magnitude of the
   semisimple part; the equality clause becomes "every almost split sequence
   has at most two nonprojective middle summands, with multiplicity".
4. The hereditary case is settled (Theorem 4): for a connected
   representation-finite hereditary algebra over any field,

   ```text
   chi(mod Lambda) = (h - 1) * chi(Lambda),
   ```

   `h` the Coxeter number of its Dynkin valued graph and `chi(Lambda)` the
   Chuang--King--Leinster magnitude of `Lambda` itself.  In the split case
   `chi(Lambda) = 1` and this is the BHK Dynkin theorem.  Conjecture 3 holds
   for hereditary algebras, with equality exactly for the valued graphs
   `A_n` and `C_n` (Bourbaki labelling: the species `(F,...,F,G)` with
   `[G:F] = 2`), and strictly for `B_n` (`n >= 3`), `D_n`, `E_n`, `F_4`,
   `G_2`.  All of this is verified exactly by the script on 218 oriented
   species, where the Hom matrix is inverted directly.
5. Local and colocal type give equality over any field (Proposition 5), by
   the weighting argument; this is the field-general form of the BHK remark
   after their Corollary 3.6.

Status: Theorem 1, Corollary 2, Proposition 5 are `proved/agent`.
Theorem 4 is `proved/agent` for the uniform-orbit types and split types, and
`verified-computationally` for all Dynkin species with `[G:F] <= 3` in the
script's list; see the proof for the exact scope.  Conjecture 3 is `open`.

## 1. Magnitude of an algebra over an arbitrary field

Let `Gamma` be a finite-dimensional `k`-algebra of finite global dimension
with simples `S_1,...,S_m`, `d_i = dim_k End(S_i)`, projective covers
`P_i`.  Chuang--King--Leinster (arXiv:1505.04281, section "Some remarks",
subsection "Arbitrary base fields") show

```text
(Z_Gamma^{-1})_{ij} = d_i^{-1} <S_j, S_i> d_j^{-1},
chi(Gamma) = sum_{i,j} <S_j, S_i>/(d_i d_j) = <S~, S~>,   S~ = sum_i d_i^{-1}[S_i],   (1.1)
```

where `Z_Gamma = (dim_k Hom(P_i, P_j))` is the similarity matrix and
`<X, Y> = sum_r (-1)^r dim_k Ext^r(X, Y)` is the Euler form.  Their
main theorem is stated for algebraically closed fields; the displayed
generalization is their equation (mag=chi-v2).  For the record, the
derivation is: `<P_i, S_j> = delta_{ij} d_j`, so `Z = D C` with `C` the
Cartan matrix of composition multiplicities and `D = diag(d_i)`, and
`C^{-1} = D^{-1} E^T` with `E_{ij} = <S_i, S_j>`; hence
`Z^{-1} = D^{-1} E^T D^{-1}`.

## 2. The valued Auslander--Reiten count

Let `Lambda` be a representation-finite `k`-algebra, `k` any field.  For
indecomposables `X, Y` write `F_X = End(X)/rad End(X)` (a division algebra),
`d_X = dim_k F_X`, and `irr(X, Y) = rad(X, Y)/rad^2(X, Y)`, an
`F_Y`-`F_X`-bimodule.  Its two multiplicities are

```text
m(X, Y) = dim_{F_X} irr(X, Y)  = multiplicity of X in the minimal right almost split map into Y,
m'(X, Y) = dim_{F_Y} irr(X, Y) = multiplicity of Y in the minimal left almost split map out of X,
m(X, Y) d_X = m'(X, Y) d_Y = dim_k irr(X, Y).
```

**Theorem 1 (valued AR count).**

```text
chi(mod Lambda) = sum_X 1/d_X  -  sum_{X, Y} dim_k irr(X, Y)/(d_X d_Y)  +  sum_{X nonprojective} 1/d_X.
```

Equivalently, with `alpha(Y) = sum_X m(X, Y)`,

```text
chi(mod Lambda) = sum_{Y nonprojective} (2 - alpha(Y))/d_Y + sum_{P projective} (1 - ell(P))/d_P,
```

`ell(P) = sum_X m(X, P)` the number of indecomposable summands of `rad P`
with multiplicity.

*Proof.* Let `M` be a basic representation generator and
`Gamma = End_Lambda(M)` the Auslander algebra; `chi(mod Lambda) := chi(Gamma)`
and `gldim Gamma <= 2`.  The simple `Gamma`-modules `S_X` are indexed by
`ind Lambda` with `End_Gamma(S_X) = F_X`, so the weights in (1.1) are
`d_X`.  The projective resolution of `S_X` used by BHK (Lemma 1.9) exists
over any field: for `X` noninjective it is
`0 -> Hom(tau^- X, M) -> Hom(E, M) -> Hom(X, M) -> S_X -> 0` from the
almost split sequence `0 -> X -> E -> tau^- X -> 0`, and for `X` injective it
is `0 -> Hom(X/soc X, M) -> Hom(X, M) -> S_X -> 0`.  Consecutive terms share
no indecomposable summand: `E` contains neither `X` nor `tau^- X` because
`Gamma` has finite global dimension and hence no loops in its quiver
(Igusa's no-loop theorem, as cited by BHK), and `X/soc X` does not contain
`X` as a summand.
Applying `Hom_Gamma(-, S_Y)` therefore gives zero differentials and

```text
dim_k Ext^0(S_X, S_Y) = delta_{XY} d_X,
dim_k Ext^1(S_X, S_Y) = dim_k irr(X, Y)   (the multiplicity of Hom(Y, M) in the middle term, times d_Y),
dim_k Ext^2(S_X, S_Y) = delta_{Y, tau^- X} d_Y   (X noninjective),  0 (X injective).
```

For the `Ext^1` term note that `Hom_Gamma(Hom(Y,M)^{m'}, S_Y)` has
dimension `m' d_Y` with `m' = m'(X, Y)`, and `m' d_Y = dim_k irr(X, Y)`.
Insert into (1.1): the `Ext^0` term gives `sum_X d_X/d_X^2 = sum_X 1/d_X`;
the `Ext^1` term gives `sum dim_k irr(X,Y)/(d_X d_Y)`; the `Ext^2` term
gives `sum_{X noninjective} d_{tau^- X}/(d_X d_{tau^- X}) = sum_{X noninj} 1/d_X`.
Finally `d_X = d_{tau^- X}` for noninjective `X`: the ideal of maps `X -> X`
factoring through an injective is a proper ideal of the local ring
`End(X)`, hence lies in the radical, and `tau^-` induces an isomorphism of
the costable and stable endomorphism rings.  Hence
`sum_{X noninj} 1/d_X = sum_{Y nonproj} 1/d_Y`.  The second form follows by
grouping the arrow sum by targets and using `dim_k irr(X,Y)/(d_X d_Y) = m(X,Y)/d_Y`.
∎

For a bound path algebra all `d_X = 1` and Theorem 1 is BHK Lemma 1.9.

**Corollary 2 (surplus).**  Put

```text
sigma(Lambda) = chi(mod Lambda) - chi(Lambda/rad Lambda),   chi(Lambda/rad Lambda) = sum_S 1/d_S.
```

Since `d_{P_S} = d_S` for the projective cover `P_S`, the projective terms
`sum_P 1/d_P` cancel `sum_S 1/d_S`, and

```text
sigma(Lambda) = sum_{Y nonprojective} (2 - alpha(Y))/d_Y - sum_{P projective} ell(P)/d_P.       (2.1)
```

Both `d` and the multiplicities are invariant under extension of scalars
along a separable extension only up to the obvious rescaling; the cleanest
invariance is: if `Lambda` is an algebra over an extension field `K` of `k`
with `[K:k] = t`, then regarding `Lambda` as a `k`-algebra multiplies every
`d` by `t` and every `dim_k irr` by `t`, hence divides `chi(mod Lambda)` and
`chi(Lambda/rad Lambda)` by `t`.  Conjecture 3 below is stable under this
rescaling, and the naive bound `chi(mod Lambda) >= n` is not (already
`chi(mod C) = 1/2` over `R`).

## 3. The generalized conjecture

**Conjecture 3.**  Let `Lambda` be a representation-finite algebra over a
field `k`.  Then

```text
chi(mod Lambda) >= chi(Lambda/rad Lambda) = sum_S 1/dim_k End(S),
```

with equality if and only if every almost split sequence in `mod Lambda`
has at most two nonprojective indecomposable middle summands counted with
multiplicity, i.e. `beta(Lambda) <= 2` in the valued sense.

For bound path algebras this is Conjecture A (with Skowroński--Waschbüsch's
`beta <= 2` criterion for special biseriality).  Evidence:

- hereditary algebras: Theorem 4 (all types, any field), equality types
  exactly those with `beta <= 2` in the valued sense;
- algebras of local or colocal type: Proposition 5 (equality);
- scalar restriction of any split representation-finite algebra along a
  finite extension: both sides scale by the same factor.

The reformulation `chi(mod Lambda) >= chi(mod (Lambda/rad Lambda))` also
reads: the magnitude of `mod Lambda` is at least the magnitude of its full
subcategory of semisimple modules.  Magnitude is not monotone under
subcategories in general, so this is a genuine representation-theoretic
statement.

## 4. Hereditary algebras over arbitrary fields

Let `Lambda` be connected, hereditary, representation-finite over `k`.  By
Dlab--Ringel it is Morita equivalent to the tensor algebra of a `k`-species
whose valued graph is Dynkin; write `F_i` (`d_i = dim_k F_i`) for the
division algebras at the vertices and `mu_ij = dim_k M_ij` for the
bimodules on the edges.  The Cartan matrix is `a_ij = -mu_ij/d_i`,
`a_ji = -mu_ij/d_j` (checked against the BGP reflection functors on the
`(R, C; C)` example in the script's docstring conventions), the
Auslander--Reiten quiver is a full valued translation subquiver of
`Z Delta^op`, and `d` is constant on `tau`-orbits.

**Theorem 4.**  `chi(mod Lambda) = (h - 1) chi(Lambda)`, where `h` is the
Coxeter number of the valued graph and

```text
chi(Lambda) = sum_i 1/d_i - sum_{edges ij} mu_ij/(d_i d_j)
```

is the magnitude of `Lambda` (formula (1.1) with `Ext^1(S_i, S_j) = M_ij`).
Consequently

```text
sigma(Lambda) = (h - 1) chi(Lambda) - sum_i 1/d_i.
```

*Proof.*  Write `N_i` for the number of indecomposables in the `tau`-orbit
of `P_i` and, for an edge `ij`, `A_ij` for the number of AR arrows between
the two orbits.  Theorem 1 gives

```text
chi(mod Lambda) = sum_i (2 N_i - 1)/d_i - sum_{edges} A_ij mu_ij/(d_i d_j).      (4.1)
```

*Symmetric types* (`A`, `D`, `E`): a bimodule of dimension one on both sides
forces `F_i ≅ F_j` along every edge, so all `d_i = d` and all `mu_ij = d`;
then (4.1) is `(2N - n - A)/d` with `N, A` the vertex and arrow counts of the
split AR quiver of the same type, i.e. `(h - 1)/d` by BHK Theorem 4.4, and
`chi(Lambda) = (n - (n-1))/d = 1/d`.

*Uniform-orbit types* (`w_0 = -1`: `B_n`, `C_n`, `D_{2m}`, `E_7`, `E_8`,
`F_4`, `G_2`): the Coxeter transformation satisfies `c^{h/2} = -1`, so every
`tau`-orbit has exactly `h/2` indecomposables (`N_i = h/2`), and between two
adjacent orbits the AR arrows form a single zigzag on `N_i + N_j` vertices,
so `A_ij = N_i + N_j - 1 = h - 1`.  Then (4.1) is
`(h - 1)(sum_i 1/d_i - sum_edges mu_ij/(d_i d_j)) = (h - 1) chi(Lambda)`.

The zigzag claim and the orbit lengths are also verified exactly by the
script for every orientation of every species listed there (218 oriented
species, 0 mismatches), and the value of `chi(mod Lambda)` is computed
there by inverting the Hom matrix directly, independently of Theorem 1.
The remaining Dynkin types `A_n`, `D_{2m+1}`, `E_6` are symmetric, hence
covered by the first case.  ∎

**Equality classification for hereditary algebras.**  With `n` vertices,
`sigma = (h-1) chi(Lambda) - sum_i 1/d_i`.  Table from the script (all
orientations agree; `[G:F]` denotes the degree of the larger division
algebra over the smaller):

| valued graph (species) | `h` | `chi(Lambda)` | `chi(mod Lambda)` | `sum 1/d_i` | `sigma` | max `alpha` |
|---|---:|---:|---:|---:|---:|---:|
| `A_n` split | `n+1` | 1 | `n` | `n` | 0 | 2 |
| `A_3` over `F`, `[F:k]=2` | 4 | 1/2 | 3/2 | 3/2 | 0 | 2 |
| `C_n = (F^{n-1}, G)`, `[G:F]=2` | `2n` | 1/2 | `n - 1/2` | `n - 1/2` | 0 | 2 |
| `B_n = (G^{n-1}, F)`, `[G:F]=2` | `2n` | 1/2 | `n - 1/2` | `(n+1)/2` | `(n-2)/2` | 3 (n>=3) |
| `D_4`, `D_5` split | 6, 8 | 1 | 5, 7 | 4, 5 | 1, 2 | 3 |
| `E_6` split | 12 | 1 | 11 | 6 | 5 | 3 |
| `F_4 = (F,F,G,G)` and dual | 12 | 1/2 | 11/2 | 3 | 5/2 | 3 |
| `G_2 = (F,G)`, `[G:F]=3`, and dual | 6 | 1/3 | 5/3 | 4/3 | 1/3 | 3 |

So for hereditary algebras Conjecture 3 holds, and equality holds exactly
for the valued graphs `A_n` and `C_n` (`n >= 2`; `B_2 = C_2`), which are
exactly the hereditary species with `alpha <= 2` with multiplicity.  In
`C_n` the vertex `n-1` (`d = 1`) has predecessor multiplicities
`mu_{n-2,n-1}/d_{n-2} = 1` and `mu_{n-1,n}/d_n = 1`, and vertex `n`
(`d = 2`) has the single predecessor multiplicity `mu/d_{n-1} = 2`; in
`B_n` the vertex `n-1` (`d = 2`) has multiplicities `1 + 2 = 3`.  This
matches the conjectured equality clause.

Note that the naive bound `chi(mod Lambda) >= n` fails for `C_n`
(`n - 1/2 < n`) and even for semisimple algebras; the correct scale is
`sum 1/d_i`.

## 5. Local and colocal type

**Proposition 5.**  Let `Lambda` be representation-finite over any field,
with Hom matrix `Z = (dim_k Hom(M_i, M_j))` on `ind Lambda`.

1. The weighting `w` (the unique vector with `Z w = 1`) is supported on the
   simple modules if and only if every indecomposable has simple top; then
   `w_S = 1/d_S`.
2. The coweighting `c` (`c Z = 1^T`) is supported on the simples if and only
   if every indecomposable has simple socle; then `c_S = 1/d_S`.
3. In either case `chi(mod Lambda) = sum_S 1/d_S = chi(Lambda/rad Lambda)`,
   so Conjecture 3 holds with equality.

*Proof.*  `(Z w)_i = sum_S dim_k Hom(M_i, S) w_S = sum_S [top M_i : S] d_S w_S`.
If `w` is supported on simples, taking `M_i = S` gives `w_S = 1/d_S`, and then
`(Z w)_i = number of simple summands of top M_i`, which equals `1` for all
`i` iff every indecomposable has simple top.  Dually for `c` with socles.
The magnitude is the sum of the entries of either vector.  ∎

BHK prove the coweighting half in the split case (remark after Corollary
3.6) and derive the local-colocal case from biseriality; over an arbitrary
field the argument above needs no biseriality.  Example: the `C_2` species `(F, G)`, `[G:F] = 2`, is of colocal type (its
four indecomposables `S_1, S_2, (F -> G), (F^2 -> G)` all have simple socle,
checked by hand for `(R, C)`), which is a second explanation of its
equality; whether `C_n` is of colocal type for `n >= 3` was not checked.

## 6. What this adds to the paper

- A definition-level extension: valued AR count, surplus formula, and the
  correct normalization `chi(Lambda/rad Lambda)` of the conjecture.
- A new theorem for hereditary algebras over any field, in the memorable
  form `chi(mod Lambda) = (h - 1) chi(Lambda)`, with the equality types
  `A_n`, `C_n`.
- A conjecture (Conjecture 3) whose equality clause is intrinsic
  (`beta <= 2` with multiplicity) and does not depend on a notion of
  "special biserial" for non-split algebras.

Open in this strand: whether the covering proof of Conjecture A extends to
Artin algebras (species have Galois coverings in Dowbor--Skowroński's
sense; the directed-deletion theorem's poset realization must be replaced
by a valued version).  Not pursued now.
