# A marked-Jordan model for the entangled branch over Omega_1

Date: 2026-08-13T09:37:17+09:00
Agent: claude (Fable 5)

## The model

`Omega_1 = k(1 -b-> 2, loop a)/(a^4)`, right modules, notation of
claims 77 and the one-sided-wall note.  Write `R := k[a]/(a^4)`; every
vertex-2 part of a module is a finite `R`-module, i.e. a direct sum of
Jordan blocks `J_1, ..., J_4`.

Since vertex `1` admits no incoming arrows, `top(X)_1 = X_1` for every
module `X`.  For a hypothetical bicompact non-functorially-finite pair
`(T, F) = (T(M), F(N))` (necessarily entangled by claim 77):

- **T-side objects are marked-generator modules.**  `S_1 in T` and
  `S_2 in F` force every `X in T` to have top in `add S_1`, so
  `X = P(1)^m / K` with `K` contained in `rad P(1)^m ~ R^m`.
  Equivalently `X` is a pair `(W; w_1, ..., w_m)` of a finite
  `R`-module `W = X_2` with a marked generating tuple (the images of
  the `P(1)`-generators); `X_1 = k^m`.
- **F-side objects are subspace-marked modules.**  Every `Y in F` has
  `soc(Y)_1 = 0`, so `b` embeds `Y_1` into `Y_2`: `Y` is a pair
  `(Z, V)` of a finite `R`-module `Z = Y_2` and a linear subspace
  `V = b(Y_1) <= Z` (not necessarily `a`-stable).

- **Hom formula.**  For `X = (W; w_i)` on the T side and `Y = (Z, V)`
  on the F side,

  ```text
  Hom_A(X, Y) = { psi in Hom_R(W, Z) : psi(w_i) in V for all i }.
  ```

  Proof: a map `P(1) -> Y` is determined by the image `y in Y_1 = V`
  of `e_1`, sending `b a^j` to `a^j(b y)`; a tuple factors through
  `P(1)^m/K` exactly when the induced `R`-map `R^m -> Z` kills `K`,
  i.e. factors through `W`, and the generator images lie in `V`.

Hence the two halves of the pair are governed by one linear-algebra
condition over the self-injective Nakayama algebra `R`:

- `X in T = ^perp N` iff there is no nonzero `R`-map `X_2 -> N_2`
  taking the marked generators of `X_2` into the marked subspace of
  `N`;
- `Y in F = M^perp` iff for each indecomposable summand
  `(W; w_i)` of `M` there is no nonzero `R`-map `W -> Y_2` taking the
  `w_i` into `b(Y_1)`.

## Restated entangled problem

By claim 77 and the one-sided-wall note, a counterexample over
`Omega_1` needs modules `X in T`, `Y in F` with
`slope(X) > slope(Y) >= 1`, slopes in `(1,4)` (slope = `d_2/d_1`).
In the model: `X = (W; w_1..w_m)` with `dim W > slope(Y) * m`, and
`Y = (Z, V)` with `dim V >= dim Z / slope(X)`; steep T-objects are
few-generator large `R`-modules, flat F-objects are large-subspace
pairs.  The bicompactness conditions `T(M) = ^perp N` and
`F(N) = M^perp` become closure statements about which marked-generator
modules are filtered by factor modules of `M` and dually.

This turns the last open branch over `Omega_1` into an explicit
finite-linear-algebra search-and-obstruction problem over
`k[a]/(a^4)`, suitable both for a bounded computational screen
(respecting the claim 57 closed-point caution) and for a direct proof
attempt that slope separation is forced.

## Two structural observations recorded for the next stratum

1. Along the claim 9 epimorphism coray `... ->> X_{i+1} ->> X_i` in
   `T` with kernels submodules of `N`, the spaces `Hom(M, X_i)` embed
   into each other (apply `Hom(M,-)` to
   `0 -> K_i -> X_{i+1} -> X_i -> 0` and use `Hom(M, K_i) = 0`), so
   their dimension stabilizes and maps from `M` lift uniquely far up
   the coray; dually `Hom(Y_i, N)` stabilizes along the
   Reiten--Ringel monomorphism ray, so the direct-limit phantom
   `Y_infty` retains a nonzero finite-dimensional-image map to `N`
   while `Hom(M, Y_infty) = 0`.
2. The class directions of both rays converge into the crossing region
   `cone T intersect cone F` (each step adds a bounded class from the
   fixed finite factor/submodule class sets), so the entangled overlap
   is not incidental: any counterexample's rays accumulate exactly
   there.

## Canonical implications

- The entangled branch over `Omega_1` is equivalent to a
  marked-Jordan-pair problem over `k[a]/(a^4)` with the displayed Hom
  formula; this is the recorded starting point for the next stratum
  (bounded search for entangled bicompact certificates, or proof that
  slope separation is forced).
