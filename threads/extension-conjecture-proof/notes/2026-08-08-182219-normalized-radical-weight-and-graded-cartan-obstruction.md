# Normalized radical weight and the graded Cartan obstruction

Date: 2026-08-08T18:22:19+09:00
Agent: codex
Type: proof and filtered-boundary checkpoint

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be primitive,
put `f=1-p`, `Gamma=fAf`, and let `K_f` be the vertex-semisimple subalgebra
of `Gamma`. Write `J=rad(A)`, `R=fJf`, `U=pAf`, and `V=fAp`. The strict
corner model in claim 27 has a normalized relative-bar model

```text
C_rel^0=pAp,
C_rel^(-n)=U tensor_(K_f) R^(tensor_(K_f)(n-1)) tensor_(K_f) V
                                                               (n>=1).
```

If `J^ell=0`, this model has a multiplicative descending radical-weight
filtration `F` such that

```text
F^w C_rel^(-n)=0                         for w>(n+1)(ell-1),
C_rel^(-n)=F^(n+1) C_rel^(-n)            for n>=1.              (1)
```

The differential preserves or raises weight. Hence every fixed-weight
slice is supported in finitely many cohomological degrees, and
`C_rel/F^w C_rel` is a finite-dimensional total dg algebra for every `w`.
If the residue `k` is perfect over `C_rel`, a finite minimal semifree
resolution carries a compatible shifted weight filtration whose spectral
sequence is strongly convergent to `k`. This makes the unresolved
phenomenon exact: the nonperfect bottom classes over the finite quotients
require cancellations arbitrarily far out in radical weight. Degreewise
nilpotence by itself supplies no uniform bound on the pages which can carry
those cancellations.

There is a concrete positive consequence when the radical filtration is
already a grading. Assume in addition that `A` is radical graded and that
`char(k)=0`. Let `S` be the simple at `p`, suppose

```text
dim_k Ext_A^1(S,S)=1,
dim_k Ext_A^*(S,S)<infinity,
```

and let `C_Gamma` be the ordinary Cartan matrix of `Gamma=fAf`. Then

```text
det(C_Gamma)=0.                                             (2)
```

Consequently the one-loop Extension Conjecture holds for every
radical-graded split basic characteristic-zero algebra whose complementary
corner has nonsingular Cartan matrix. In particular, it holds for every
such algebra with exactly two simple modules.

This is a class theorem and does not resolve the campaign's universal
Extension target.

## The normalized strict model

The absolute model of claim 27 is the marked corner of

```text
A<h>/(hf=fh=h),                  |h|=-1, d(h)=f.
```

Normalize its internal `fAf` bar factors relative to the split separable
subalgebra `K_f`. The usual degeneracy quotient replaces every internal
factor by `Gamma/K_f=R=fJf` and replaces tensor products over `k` by tensor
products over `K_f`. The relative normalized bar is a projective relative
resolution, and the normalization projection is a multiplicative homotopy
equivalence. Thus the displayed `C_rel` is a strict augmented dg model of
the same idempotent derived quotient as claim 27.

The differential merges two adjacent coefficient factors. Multiplication
concatenates two bar words and uses the middle product

```text
V tensor U -> fApAf subseteq fJ^2f.
```

This is why normalization is compatible with the dg-algebra product: the
new middle factor has no `K_f` component.

## Radical-weight filtration

Give a coefficient in `J^a` weight at least `a`. On a normalized word

```text
u | r_1 | ... | r_(n-1) | v
```

define `F^w` to be the sum of tensors for which the radical orders of all
`n+1` coefficient slots have total at least `w`. For degree zero use the
ordinary filtration `pJ^w p`, together with the unit in weight zero.

Multiplication in `A` sends `J^a J^b` into `J^(a+b)`. Both the bar
differential and concatenation therefore preserve or raise total weight.
The two endpoints `U,V` have radical order at least one, as does every
normalized internal factor `R`. This gives the lower bound in (1). No
nonzero coefficient has radical order at least `ell`, which gives the upper
bound.

For fixed weight `w`, a nonzero degree `-n` word satisfies

```text
n+1<=w<=(n+1)(ell-1).
```

Thus each associated-graded weight slice has finite total dimension. Also
`C_rel/F^w` vanishes below degree `-(w-2)`, so it is a finite-dimensional
total dg algebra.

## Filtration on a hypothetical finite residue resolution

Suppose `k` has a finite minimal semifree right `C_rel`-resolution `P`.
Let a cell contributing to `Ext^j(k,k)` have cohomological degree `-j` and
assign it cell weight `j`. If a differential coefficient goes from a
`j`-cell to an `i`-cell, its cohomological degree is `i-j+1`.

Connectivity and minimality force `j>=i+1`. If `j=i+1`, the coefficient
lies in the degree-zero augmentation ideal and has radical weight at least
one. If `j-i>=2`, it lies in degree `-(j-i-1)` and (1) gives radical weight
at least `j-i`. In both cases

```text
i + weight(coefficient) >= j.
```

Hence the differential preserves the filtration obtained by adding cell
weight and radical weight. Every cohomological component has a finite
filtration, and every associated-graded weight slice has finite total
dimension. The resulting spectral sequence therefore converges strongly
to `H(P)=k`.

Base change to `C_rel/F^w` gives a finite perfect complex, but not a residue
resolution: the local amplitude obstruction forces new homology near the
moving lower boundary. Strong convergence says exactly that these bottom
errors can be killed by higher weight differentials as `w` increases. A
differential with only bounded filtration jumps can still induce
arbitrarily high spectral-sequence differentials through zigzags, so the
linear wedge (1) supplies no uniform collapse page. This is the filtered
form of the Pagoda telescope.

## The radical-graded Cartan obstruction

Now suppose

```text
A=direct_sum_(r>=0) A_r,          A_0=K,
J^q=direct_sum_(r>=q) A_r.
```

Let

```text
H_A(t)_(ij)=sum_r dim_k(e_i A_r e_j)t^r
```

be the matrix radical Hilbert series. A minimal graded projective
resolution of `S` has generators in strictly increasing internal degree, so
its graded Euler identity is well defined coefficient by coefficient. If
`beta_(n,m)` is the multiplicity of the marked projective generated in
internal degree `m` at homological degree `n`, put

```text
F_p(t)=sum_(n,m) (-1)^n beta_(n,m)t^m.
```

The marked coordinate of the graded Euler identity gives

```text
F_p(t)=(H_A(t)^(-1))_(pp)
      =det(H_Gamma(t))/det(H_A(t)),                         (3)
```

where `H_Gamma` is the principal matrix obtained by deleting the marked
row and column. Bounded marked self-Ext makes `F_p(t)` a polynomial.
Therefore (3) is the polynomial identity

```text
det(H_Gamma(t))=F_p(t) det(H_A(t)).                         (4)
```

At `t=1`, the two Hilbert matrices become the ordinary Cartan matrices.
Moreover

```text
F_p(1)=sum_n (-1)^n dim_k Ext_A^n(S,S).
```

The one-loop trace identity of claim 2 makes this integer zero in
characteristic zero. Evaluating (4) at `t=1` proves (2). If there is only
one complementary vertex, its Cartan matrix is the positive one-by-one
matrix `[dim_k(fAf)]`, so (2) is impossible.

## Exact remaining boundary

For a nonhomogeneous algebra, the associated graded complex of a minimal
resolution need not remain exact. Its higher radical-filtration
differentials are precisely the lower-relation cancellations that (3)
omits. Thus (2) cannot currently be asserted for an arbitrary filtered
algebra. The surviving universal task is to show that an Artinian
Morita-context realization cannot sustain the required higher
differentials forever, or to find a different invariant that survives
them.

## Canonical implications

- Claim 27 can be strengthened from degreewise nilpotence to a normalized
  radical-weight filtration with finite-dimensional total quotients and
  finite associated-graded weight slices.
- A finite residue resolution over this model produces a strongly
  convergent bottom-error telescope; the precise missing assertion is a
  uniform obstruction to its filtration cancellations.
- In the radical-graded characteristic-zero one-loop case, bounded
  self-Ext forces singularity of the complementary Cartan matrix. This
  proves Extension for the nonsingular-complement class, including all
  two-simple radical-graded algebras.
