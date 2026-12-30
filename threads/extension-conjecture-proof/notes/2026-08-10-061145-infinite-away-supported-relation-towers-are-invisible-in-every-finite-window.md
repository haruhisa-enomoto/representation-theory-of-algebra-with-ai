# Infinite away-supported relation towers are invisible in every finite window

Date: 2026-08-10T06:11:45+09:00
Agent: codex
Type: infinite-tower finite-window propagation theorem

## Statement

Let `A` be a finite-dimensional split basic algebra over any field, let
`p` be primitive, and let `x in pJp \ pJ^2p` be a loop arrow. Suppose a
right `A`-submodule `U` of `pA` has a projective resolution, finite or
infinite,

```text
... -> Q_2 --R_2--> Q_1 --R_1--> Q_0 --q--> U -> 0,   (1)
```

in which every `Q_i` is a finite direct sum of indecomposable projectives at
vertices different from `p`. Suppose

```text
v:pA->Q_0,       W_0:Q_0->Q_0,
x^2=qv,          xq=qW_0.                              (2)
```

Then

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1. (3)
```

Thus claim 57 does not require finite projective dimension. An infinite
away-supported relation tower cannot absorb the marked loop-square strand:
arbitrarily deep defects are invisible in any fixed finite resolution
window.

## Finite stabilization without terminal strictness

Fix `L>=1`. Apply claim 57's stabilization successively through

```text
R_1,...,R_L.
```

This produces block data on

```text
Q^[L]=Q_0 direct-sum ... direct-sum Q_L
```

with a forward row, return column, and endomorphism

```text
q^[L]=(q,0,...,0),       v^[L],       W^[L]            (4)
```

satisfying the first two identities exactly:

```text
x^2=q^[L]v^[L],       xq^[L]=q^[L]W^[L].              (5)
```

If the resolution terminates at `Q_L`, claim 57 proves the two higher
identities as well. In the infinite case, the remaining defects

```text
F^[L]=W^[L]v^[L]-v^[L]x,
E^[L]=(W^[L])^2-v^[L]q^[L]                            (6)
```

need not vanish. The block calculation in claim 57 gives two precise
properties:

1. every nonzero row of `F^[L]` and `E^[L]` lies in the newest block
   `Q_L`;
2. every entry factors through the next relation map `R_(L+1)`.

Only the first property is needed below.

The matrix `W^[L]` is upper block-Hessenberg in the resolution index:

```text
(W^[L])_(ij)=0                         when j>i+1.      (7)
```

Indeed, each stabilization adjoins `R_(i+1)` only in the block from `Q_i`
to `Q_(i+1)`; its other new entries go from the newest block back to older
ones. Thus right multiplication by `W^[L]` can increase block support by at
most one.

## The marked recursion through a prescribed degree

Let `P_bullet -> S_p` be the minimal projective resolution. As in claim 56,
choose a marked `G_1` with `d_1(G_1)=x` and choose a block row `H_1` lifting
`q^[L]`. Because only the `Q_0` component of `q^[L]` is nonzero, choose

```text
supp(H_1) subset {Q_0}.                                (8)
```

Recursively set

```text
g_(n+1)=G_nx-H_nv^[L],
h_(n+1)=G_nq^[L]-H_nW^[L].                             (9)
```

Whenever these are syzygies, choose `G_(n+1)` above `g_(n+1)` and choose a
componentwise lift `H_(n+1)` of `h_(n+1)`. Equation (7) and (8) give

```text
supp(H_n) subset {Q_0,...,Q_(n-1)}.                   (10)
```

The differential calculation from claim 56 now reads

```text
d(g_(n+1))=H_(n-1)F^[L],
d(h_(n+1))=H_(n-1)E^[L].                              (11)
```

By (6), both defects have nonzero rows only in `Q_L`. Equations (10)--(11)
therefore vanish throughout every degree for which `H_(n-1)` has not
reached `Q_L`. In particular, taking `L>N` constructs the claim-56 marked
recursion through degree `N`.

At each step the marked coordinate of `g_(n+1)` is still `x` modulo `J^2`:
all blocks `Q_i` are supported away from `p`, so every correction through
`H_nv^[L]` uses two radical factors. Hence each constructed `g_(n+1)` is
nonzero in the syzygy top and forces a marked projective summand.

Since `N` was arbitrary, every positive degree contains a marked summand,
which proves (3). The constructions for different `N` need not be
compatible; finite-window existence is sufficient.

The left-module statement follows by passing to `A^op`.

## Boundary exposed

Neither finite nor infinite relation depth can terminate a matrix-square
strand while the entire correction resolution remains on complementary
vertices. Finite towers strictify globally; infinite towers strictify as
deeply as any prescribed marked degree requires.

The only remaining escape inside this setup is therefore a marked
projective appearing in the correction resolution itself. Such an
appearance should be favorable rather than obstructive, but transporting
it through the correction-to-simple comparison is a separate ancestry
problem. Outside this setup, the loop square may also fail to factor through
one `x`-stable correction submodule.

## Canonical implications

- Claim 57 applies to finite and infinite away-supported projective
  resolutions.
- The unresolved defect after `L` stabilizations is confined to `Q_L`,
  while the marked companion row reaches at most one new block per degree.
- Any bounded matrix-square packet must acquire a marked projective inside
  its correction resolution or fail the stable correction-module setup.
