# The canonical Kronecker completion repairs orientation uniformly

Date: 2026-08-10T04:07:24+09:00

Agent: codex

## Status

The finite-global-dimension statement is proved/literature.  The uniform
Cartan matrix, its determinant, and the brick Schur complement are
proved/agent by direct Hom and matrix calculations.  The result rules out the
standard relative-Auslander completion of every `r`-arrow Kronecker trivial
extension as a counterexample compiler.  It does not rule out nonstandard
Auslander generators of the same singular host.

## 1. The literature supplies an actual finite-global-dimension completion

Let `H_r` be the path algebra of the `r`-arrow Kronecker quiver and let
`T_r=T(H_r)` be its trivial extension.  Coelho--Platzeck associate to every
hereditary module `Y` a first-type `T_r`-module `Y` and a second-type module
`hat(Y)`.  Their Theorem 3.3 proves that

```text
G_r = T_r direct_sum H_r direct_sum D(H_r) direct_sum hat(H_r)
```

is a generator-cogenerator with the two-resolution property.  Their general
criterion therefore gives

```text
gldim End_(T_r)(G_r) <= 3.                           (1)
```

For `r>=2`, the inflated `H_r`-modules already make `T_r`
representation-infinite, so (1) is in fact equality.  Opposite-ring passage
gives the same statement for the right-module convention used below.

Source: F. U. Coelho and M. I. Platzeck, *On the representation dimension of
some classes of algebras*, J. Algebra 275 (2004), 615--628,
DOI `10.1016/j.jalgebra.2003.09.022`: the resolution criterion in Sections
1.2--1.6, especially pp. 617--618, and the construction and proof of Theorem
3.3 on pp. 621--626.  A page-delimited derivative of the owner's published
copy is locally available at
`references/derived/text/coelho-platzeck-representation-dimension-2004.txt`.

## 2. Its Cartan determinant is identically one

Use right modules and order the basic summands as

```text
(T_1,T_2,P_1,P_2,I_1,I_2,hat(P_1),hat(P_2)).        (2)
```

Here `P_i` and `I_i` are the inflated hereditary projectives and injectives.
In the doubled-quiver model, `hat(P_i)` is the first cosyzygy of `P_i`.
Put `s=r^2-1`.  Directly solving the block-map equations between the modules
in (2) gives the Hom matrix

```text
C_r=
[2 r 1 0 1 r s   r  ]
[r 2 r 1 0 1 r   1  ]
[1 r 1 0 1 r s   r  ]
[0 1 r 1 0 1 0   0  ]
[1 0 0 0 1 0 s   r  ]
[r 1 0 0 r 1 r*s r^2]
[s r r^2 r 0 r 1 0  ]
[r 1 r 1 0 1 r   1  ].                              (3)
```

The calculation is field-independent: the map equations only identify or
annihilate coordinate entries.  An explicit inverse over `Z[r]` is

```text
C_r^(-1)=
[1       0  -1       0            0    0  0  0 ]
[0       1   0       0            0    0  0 -1 ]
[0       0   1       0            s   -r  0  0 ]
[0       0  -r       1      -r^3+2r    s  0  0 ]
[0       0   0       0            1    0  1 -r ]
[0      -1   0       0           -r    1  0  1 ]
[-s      0   s      -r            0    0  1  0 ]
[r^3-2r 0  -r^3+2r  s            0    0 -r  1 ].    (4)
```

Multiplication verifies (4), and fraction-free expansion of (3) gives

```text
det C_r=1                                             (5)
```

identically in `r`.  Thus the canonical finite-global-dimension completion
repairs the negative host orientation for every `r`, including the
three-arrow host of Claim 72.

## 3. The first-type brick is determinant-neutral after completion

Let `X` be the inflated `(1,1)` brick supported on one Kronecker arrow.  In
the order (2), its added Cartan column and row are

```text
b=(1,1,1,1,0,0,r,1)^T,
a=(1,1,0,0,1,1,s,r).
```

Formula (4) gives

```text
a C_r^(-1) b=0.
```

Consequently the Schur complement of the lower-right entry
`dim End(X)=1` is `1`, and

```text
det C(End_(T_r)(G_r direct_sum X))=1.                (6)
```

Equation (6) is only a determinant statement; adjoining an arbitrary module
to an Auslander generator does not automatically preserve finite global
dimension.

## 4. Strategic consequence

The singular-host route is still logically different from one-periodic
folding: the host carries negative orientation and is known to admit
finite-global-dimension generator endomorphism algebras.  However, the
canonical generator lies in determinant orientation `+1`.  Standard
Auslander-generator mutations whose endomorphism rings are derived
equivalent also preserve the Cartan determinant, so they cannot move this
generator to determinant `-1`.

The remaining target is therefore a nonstandard generator-cogenerator of
`T_3` which simultaneously:

- retains the Claim-72 orientation atom, equivalently has Hom determinant
  `-1`;
- absorbs its certified two-step syzygy-doubling core; and
- is not obtained from `G_3` solely by determinant-preserving tilting
  mutations.

This is a construction problem in relative approximation theory, not a call
for another unconstrained quiver search.

## Canonical implications

- The standard Coelho--Platzeck completion has finite global dimension `3`
  and Cartan determinant `1` for every `r>=2`.
- The determinant repair is uniform and symbolic, not a bounded census.
- The three-Kronecker singular-host compiler now requires a genuinely
  nonstandard Auslander generator; ordinary mutation of the canonical one
  cannot produce the required sign.
