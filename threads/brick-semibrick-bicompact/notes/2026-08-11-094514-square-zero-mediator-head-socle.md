# A square-zero mediator descends to its endomorphism head and socle

Date: 2026-08-11T09:45:14+09:00
Agent: codex

## Result

Let `M` be the nonbrick indecomposable mediator in the simultaneous-
annihilation branch of claim 53, and put

```text
R=rad End_A(M),
E=R M=sum_(h in R) im(h),
Z=ann_M(R)=intersection_(h in R) ker(h).                    (1)
```

Since `R^2=0`, one has `E subset Z`, and composition with the quotient and
inclusion induces a natural vector-space isomorphism

```text
R isomorphic to Hom_A(M/Z,E),
h |-> (M/Z -> E induced by h).                              (2)
```

Both `E` and `M/Z` are nonzero modules of strictly smaller dimension than
`M`.  Thus a mediator with `dim_k R>=2` supplies a multidimensional Hom
space between two smaller canonical subquotients.  Minimum-rank nonzero maps
in this Hom space have brick images, and their distinct image types form a
semibrick by claim 40.

If `dim_k R=1`, choose `0!=h in R`.  Then

```text
E=im(h),                   Z=ker(h),
M/Z isomorphic to E,       End_A(E)=k.                       (3)
```

In particular `E` is a brick, `dim_k E<=dim_k M/2`, and `M` has the
three-layer form

```text
E subset Z subset M,       M/Z isomorphic to E.              (4)
```

If `Z=E`, this is a nonsplit self-extension

```text
0 -> E -> M -> E -> 0.                                     (5)
```

If `Z!=E`, the sole remaining branch is the nonzero intervening module
`Z/E` between two copies of the same brick.  Thus the one-radical-direction
case is exactly a repeated-brick stationary layer, rather than an arbitrary
dual-number endomorphism.

## Proof

For `h,g in R`, claim 53 gives `hg=0`.  Hence every `h` kills every image
of `g`, proving `E subset Z`.  Each radical endomorphism therefore factors
uniquely as

```text
M ->> M/Z -> E >-> M,                                      (6)
```

which gives an injective map from `R` to the Hom space in (2).

Conversely, take any `f:M/Z->E`.  Sandwiching it between the quotient and
inclusion in (6) gives an endomorphism `tilde(f)` of `M`.  It satisfies
`tilde(f)^2=0` because `E subset Z`.  If it is nonzero it is a nonunit of the
local algebra `End_A(M)`, hence belongs to `R`; the zero map does as well.
This proves the surjectivity and (2).

Assume now that `R=kh`.  The definitions in (1) become
`E=im(h)` and `Z=ker(h)`.  The first isomorphism theorem gives the first
isomorphism in (3).  Substituting `M/Z isomorphic to E` into (2) gives

```text
End_A(E) isomorphic to Hom_A(M/Z,E) isomorphic to R
```

as vector spaces.  Its dimension is one, so `End_A(E)=k` and `E` is a
brick.  The remaining assertions follow immediately.  Sequence (5) cannot
split because `M` is indecomposable.

## Consequences for the campaign

The local-radical residue now has two explicit continuations.

- If `dim_k R>=2`, work entirely with the smaller map space
  `Hom_A(M/Z,E)`.  Infinite minimum-image type gives an infinite semibrick;
  finite minimum-image type forces a constant-image or rank-jump stratum in
  a square-zero Hom pencil between smaller modules.
- If `dim_k R=1`, analyze the repeated brick `E` in (4).  The case `Z=E`
  is a single self-extension direction.  The case `Z/E!=0` is precisely the
  longer/misaligned repeated-endpoint branch to which the two-class and
  stationary-shift arguments of claims 42--49 can be reapplied after
  locating the torsion side of `E` and the factors of `Z/E`.

## Canonical implications

- A radical-square-zero corner mediator has
  `rad End_A(M)=Hom_A(M/Z,RM)` on strictly smaller modules.
- A multidimensional mediator radical is therefore a smaller Hom-pencil
  problem with brick minimum images.
- A one-dimensional mediator radical has a brick endomorphism socle `E` and
  repeats that same brick as `M/Z`; only the intermediate layer `Z/E` can
  obstruct the length-two stationary case.
