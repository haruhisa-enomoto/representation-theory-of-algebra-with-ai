Date: 2026-07-21T15:03:51+09:00
Agent: claude
Type: proof sketch (general r; certified computationally for r = 2, 3, 4)

# Proof sketch: the cover family attains `phi = 2r - 1` for every `r`

Setting as in the 14:54 note: `Lambda = k_q[x,y]/(x^{r+1}, y^2, yx - qxy)`
with the `Z_r`-grading `deg x = 1, deg y = 0`; `B_r` the cover; `M_r` the
lift of `N := x*Lambda` generated in degree `1`.

## Step 1: the base module and its graded syzygies

`ann(x) = (x^r)`, so `N ≅ Lambda/(x^r)`, and (twisted-)tensor
decomposition `Lambda = A_1 ⊗ A_2` with `A_1 = k[x]/(x^{r+1})`,
`A_2 = k[y]/(y^2)` gives `N = N_1 ⊗ A_2`, `N_1 = A_1/(x^r)`; the
`A_2`-direction is free, so minimal resolutions come from `A_1`.  Over
`A_1`:

```text
Omega^1 N_1 = (x^r) ≅ k<r>,       Omega^2 N_1 ≅ N_1<1>,
```

(`< >` = internal x-degree shift), hence for all `j >= 0`

```text
Omega^{2j} N = N<j>,     Omega^{2j+1} N = ktilde<r+j>,  ktilde = k ⊗ A_2.
```

This matches the certified syzygy dimensions `(2r, 2)` alternating.

## Step 2: stable graded Ext of `N` over `Lambda`

- Even degrees: `Ext^{2j}(N,N)` is the stable `Hom(N<j>, N)`.  Graded
  `Hom_{A_1}(N_1, N_1) = { x^t : t = 0..r-1 }`, and for `t >= 1` the map
  `x^t` factors through the projective `A_1` (lift `x^{t}` through
  `A_1 -> N_1` via `x^{t}`-multiplication into `A_1`, using `t >= 1` so
  that `x^t * x^r = 0`).  So the stable part is `k * id`, of x-degree
  exactly `j` after the shift; tensoring with `End_{A_2}(A_2) = A_2`
  contributes dimension 2.
- Odd degrees: `Hom(ktilde<r+j>, N)` is 1-dimensional (image in the
  x-socle `x^{r-1}`), does not factor through a projective (any lift
  lands in the socle `x^r` of `A_1`, which dies in `N_1`), and has
  x-degree `(r-1) - (r+j) = -1 - j`; again dimension 2 after the
  `A_2`-factor.

So the full base profile is nonzero in every degree (consistent with
`phi = 1` for `N` over `Lambda`), with x-degrees

```text
deg Ext^{2j} = j (mod r),        deg Ext^{2j+1} = -1 - j (mod r).
```

## Step 3: cover selection and Mueller

Modules over `B_r` are `Z_r`-graded `Lambda`-modules and
`Ext^i_{B_r}(M_r, M_r)` is the degree-`0 (mod r)` component of the graded
`Ext^i_Lambda(N, N)`.  By Step 2 this component is nonzero exactly when

```text
i = 2j    with j ≡ 0 (mod r)      (i ≡ 0 mod 2r), or
i = 2j+1  with j ≡ -1 (mod r)     (i ≡ 2r - 1 mod 2r),
```

giving the certified profile: zeros on `[1, 2r-2]`, first nonzero at
`2r - 1`; so `phi(M_r) = 2r - 1`.  `B_r` is Frobenius (cover of a
Frobenius algebra by a finite grading group), connected, with `r`
simples; `M_r` is indecomposable (stable graded End is 1-dimensional in
degree 0 plus radical).  Mueller's theorem then gives
`domdim End(B_r + M_r) = 2r`, i.e. `2n - 2` at `n = r + 1` simples.

## Status and gaps to a full proof

- The quantum twist (`q != 1`) needs the twisted-tensor bookkeeping; the
  certified computations show the answer is `q`-independent.
- The stable-Hom factorization arguments (Step 2) are elementary but
  need honest graded bookkeeping, including why `-⊗A_2` preserves
  "factors through a projective" in both directions.
- The claim `Ext_B = degree-0 part of graded Ext` is standard covering
  theory (Galois covering with group `Z_r`, smash-product equivalence);
  cite and match conventions.
- Frobenius property, connectedness, indecomposability: routine but to be
  written.

Certified anchor cases: `r = 2, 3, 4` (14:54 note and
`data/yamdom-counterexample/cover-family-optimal-domdim.json`), including
direct `domdim` certification on the End algebras.

## Canonical implications

- Upgrades the family pattern from `open` to `proof sketch with certified
  anchors`; a full write-up would make it `proved/agent` and (pending the
  novelty check in progress) a candidate theorem for owner publication.
- The same Step-2 arithmetic shows why no graded cover of this type can
  exceed `2n - 2`, sharpening the campaign's non-graded redirection.
