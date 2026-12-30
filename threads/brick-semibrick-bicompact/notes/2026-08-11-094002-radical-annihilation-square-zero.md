# Two-sided boundary annihilation makes the mediator radical square zero

Date: 2026-08-11T09:40:02+09:00
Agent: codex

## Result

Retain the minimum-outside-rank factorization and first-extension classes of
claims 51--52:

```text
K --p->> M --j>-> Q,
alpha=p_*[0->K->D->C->0] in Ext^1_A(C,M),
beta=j^*[0->B->U->Q->0] in Ext^1_A(M,B).                 (1)
```

Thus `M` is indecomposable, `beta alpha!=0`, and for every
`h in rad End_A(M)` one has

```text
beta(h alpha)=(beta h)alpha=0.                           (2)
```

If the radical acts trivially on both boundary classes,

```text
h alpha=0=beta h             for every h in rad End_A(M),       (3)
```

then

```text
(rad End_A(M))^2=0.                                      (4)
```

Consequently every nonbrick minimum-rank mediator in a stable corner
satisfies the following alternative.

1. Some radical direction acts nontrivially on `alpha` or `beta`, producing
   the two independent first-extension directions of claim 52.
2. Its local endomorphism algebra has radical square zero, and `alpha,beta`
   are nonzero residue-division-algebra socle vectors with nonzero Yoneda
   product.

Over an algebraically closed field the second branch has
`End_A(M)/rad End_A(M)=k`.  Thus the irreducible rank-floor residue is a
local radical-square-zero mediator with a nonzero degree-two socle sandwich,
not an arbitrary nonbrick image.

## Proof

Write `R=rad End_A(M)` and take arbitrary `h,g in R`.  The first equality in
(3) says that the connecting image of `hp:K->M` under

```text
Hom_A(K,M) -> Ext^1_A(C,M)
```

is zero.  Exactness for the lower row therefore supplies a map

```text
a_h:D->M,                         a_h i=hp.               (5)
```

The second equality in (3) says that the connecting image of
`jg:M->Q` under

```text
Hom_A(M,Q) -> Ext^1_A(M,B)
```

is zero.  Exactness for the upper row supplies

```text
b_g:M->U,                         q b_g=jg.               (6)
```

Because `D` belongs to `T` and `U` belongs to `F=T^perp`, one has

```text
Hom_A(D,U)=0.
```

Hence `b_g a_h=0`.  Composing this equality on the right with `i` and on the
left with `q`, then using (5)--(6), gives

```text
0=q b_g a_h i=j g h p.                                      (7)
```

The map `p` is epic and `j` is monic, so (7) implies `gh=0`.  Since `g,h`
were arbitrary, (4) follows.

## Interpretation and next obstruction

The proof uses both canonical label rows essentially.  One-sided radical
annihilation only extends a map across `D` or lifts it through `U`; the
opposite annihilation and `Hom_A(D,U)=0` are what kill the product of two
radical directions.

If `dim_k R>=2`, the projective family of nonzero radical maps is a natural
next target.  Minimum-rank radical images are bricks by claim 40.  Either
their isomorphism types vary infinitely, immediately giving an infinite
semibrick, or a positive-dimensional constant-image stratum survives.  The
latter must be analyzed through the kernels and cokernels of square-zero
endomorphisms together with the two lifted factorizations (5)--(6).  If
`dim_k R=1`, the residue is a single dual-number direction and the two label
rows give a rigid four-step local configuration.  These are the two exact
remaining local models.

## Canonical implications

- Simultaneous radical annihilation on the two corner factors forces
  `rad^2 End_A(M)=0`.
- Every nonbrick corner mediator therefore exposes either two independent
  first-extension directions or a local radical-square-zero endomorphism
  algebra.
- The next split is one radical direction versus a projective family of
  square-zero radical directions; no higher radical Loewy length remains.
