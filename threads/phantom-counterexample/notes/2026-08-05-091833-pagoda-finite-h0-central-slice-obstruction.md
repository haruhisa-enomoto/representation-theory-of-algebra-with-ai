# The Pagoda finite-H0 gate and its central-slice obstruction

Date: 2026-08-05T09:18:33+09:00
Agent: codex

Status: Pagoda NCCR, simple resolution, derived quotient, and contraction
algebra `proved/literature`; the central-slice theorem `proved/agent`; three
finite QPA anchors `verified-computationally`.

## An ext-finite simple with a finite ordinary deformation hull

Let `char(k)!=2` and `n>=2`.  Booth's `n`-Pagoda base, rank-one MCM module,
and NCCR are

```text
R = k[u,v,x,y]/(uv-(x+y^n)(x-y^n)),
N = (u,x+y^n),
Lambda = End_R(R direct-sum N).
```

The bound quiver has loops `l` at vertex 1 and `m` at vertex 2, arrows
`a,b:1->2`, arrows `s,t:2->1`, and traversal-order relations

```text
la=am, lb=bm, sl=ms, tl=mt,
as=bt+2l^n, sa=tb+2m^n.                            (1)
```

For the vertex-two simple `S`, Booth gives a four-term minimal projective
resolution with one copy of `P_2` in each degree `0,1,2,3`.  Therefore

```text
dim Ext_Lambda^i(S,S) = 1 for i=0,1,2,3,
dim Ext_Lambda^i(S,S) = 0 for i>3.                  (2)
```

This is exactly the Extension-counterexample self-Ext pattern, except that
`Lambda` is module-finite over the three-dimensional ring `R`, rather than
finite-dimensional over `k`.

Let `e=e_1`.  Booth computes the derived quotient
`D=Lambda /^L Lambda e Lambda` as the free nonpositive dga

```text
|xi|=0, |zeta|=-1, |theta|=-2,
d(xi)=0, d(zeta)=xi^n, d(theta)=[xi,zeta].           (3)
```

It is Koszul dual to `RHom_Lambda(S,S)` and

```text
H^0(D)=k[xi]/(xi^n).                                (4)
```

Thus the ordinary deformation hull is genuinely finite.  The negative cells
in (3), not the size of `H^0`, are the remaining realization datum.

Exact literature locators are Matt Booth, *The Derived Contraction Algebra*,
arXiv:1911.09626, TeX lines 3263--3287 and 3355--3378, and Matt Booth,
*Noncommutative deformation theory, the derived quotient, and DG singularity
categories*, arXiv:1810.10060v3, TeX lines 924--930.

## Central Artinian slices restore an infinite tail

The central parameters act in (1) as

```text
u=bs+sb,      v=at+ta,      y^N=l^N+m^N.
```

For `N>=2`, define

```text
B_(n,N)=Lambda/(u,v,y^N)Lambda.                     (5)
```

Equivalently, append `bs=sb=at=ta=l^N=m^N=0` to (1).

The sequence `(u,v,y^N)` is regular in `R`.  After quotienting by `u,v`, the
remaining algebra is

```text
k[x,y]/(x^2-y^(2n)),
```

which is free over `k[y]` with basis `1,x`; hence `y^N` is a
nonzerodivisor.  Since the NCCR is MCM over `R`, the same sequence is regular
on `Lambda`, and (5) is finite-dimensional.

All three parameters lie in the square of the arrow radical.  The relative
Shamash construction applied to Booth's minimal resolution has terms

```text
Q_j = direct-sum_(alpha in N^3)
        (P_(j-2|alpha|) tensor_Lambda B_(n,N)),      (6)
```

where `P_i=0` outside degrees `0,...,3`.  Because the regular elements lie in
the radical square, the higher homotopies can be chosen radical and (6)
remains minimal.  Each original degree contributes one `P_2`, so the
vertex-two Betti series, equivalently the self-Ext series of `S`, is

```text
(1+t+t^2+t^3)/(1-t^2)^3.
```

Consequently, for every `r>=0`,

```text
dim Ext_B^(2r)(S,S) = dim Ext_B^(2r+1)(S,S) = (r+1)^2. (7)
```

Every central Artinian slice (5) therefore loses the bounded tail in (2) and
cannot refute the Extension Conjecture.

## QPA anchors

The maintained verifier checks (7) in three finite slices:

| Field and parameters | Dimension | Checked profile |
|---|---:|---|
| `GF(5), n=2, N=3` | 24 | `1,1,4,4,9,9,16,16,25,25,36,36,49` through degree 12 |
| `GF(3), n=2, N=3` | 24 | `1,1,4,4,9,9,16,16,25` through degree 8 |
| `GF(5), n=3, N=3` | 24 | `1,1,4,4,9,9,16,16,25` through degree 8 |

The first algebra is additionally certified symmetric and selfinjective.
The computation uses `qpa-rust 0.1.0` through its Python binding, Python
3.12.11, right modules, and traversal-order products.

Program and manifest:

- [`verify_pagoda_central_slices.py`](../../../experiments/phantom-counterexample/verify_pagoda_central_slices.py)
- [`pagoda-central-slices.json`](../../../results/phantom-counterexample/pagoda-central-slices.json)

Command:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/phantom-counterexample/verify_pagoda_central_slices.py
```

## Canonical implications

- The Pagoda simple proves that finite `H^0` of the derived deformation hull
  is attainable together with finite positive self-Ext amplitude before
  finite-dimensional simpleification.
- Killing a central parameter sequence cannot retain that amplitude: the
  relative Shamash variables force the exact quadratically growing tail (7).
- The remaining construction problem is sharply noncentral.  A successful
  finite-dimensional ordinary algebra must retain the negative cells `zeta`
  and `theta` through an idempotent, one-point, or coupled relation
  realization rather than replace the derived quotient by `H^0` or by a
  central Artinian slice.
