# One relation layer can be stabilized into a faithful matrix square

Date: 2026-08-10T05:57:58+09:00
Agent: codex
Type: projective-dimension-one propagation theorem

## Statement

Let `A` be a finite-dimensional split basic algebra over any field, let
`p` be primitive, and write `J=rad(A)`. Let

```text
Q_1 --R--> Q_0 --q--> U -> 0                           (1)
```

be an exact sequence of right `A`-modules in which `Q_0,Q_1` are finite
direct sums of indecomposable projectives at vertices different from `p`
and `R` is injective. Regard `q` as a row of elements in `pJQ_0`, so its
image `U` is a correction submodule of the complementary bridge.

Suppose there are a loop arrow `x in pJp \ pJ^2p`, a column
`v:pA->Q_0`, and an endomorphism matrix `W:Q_0->Q_0` such that

```text
x^2=qv,       xq=qW.                                   (2)
```

Then

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1. (3)
```

Thus a matrix-square packet cannot support bounded marked self-Ext when
its correction module has projective dimension at most one. The theorem is
characteristic-free.

## First relation-level defects

Associativity gives

```text
q(Wv-vx)=0,       q(W^2-vq)=0,       qWR=0.            (4)
```

Exactness of (1) and projectivity of the sources supply matrices `a,S,T`
with

```text
Wv-vx=Ra,
W^2-vq=RS,
WR=RT.                                                 (5)
```

The entries have the forced block types

```text
a:pA->Q_1,       S:Q_0->Q_1,       T:Q_1->Q_1.
```

They need not be unique before `R` is fixed, but any choices satisfying
(5) will do.

## Associativity pushes every new defect into `ker R`

Three further expressions appear when one tries to strictify (5):

```text
Sv-Ta-ax,
SW-TS-aq,
T^2-SR.                                                (6)
```

Each is killed by `R`. For the first,

```text
R(Sv-Ta-ax)
 =(W^2-vq)v-WRa-(Wv-vx)x
 =W(Wv-vx)-WRa=0.                                     (7)
```

For the second,

```text
R(SW-TS-aq)
 =(W^2-vq)W-WRS-(Wv-vx)q
 =0,                                                   (8)
```

using `xq=qW`. Finally,

```text
R(T^2-SR)=WR T-(W^2-vq)R=0                            (9)
```

because `WR=RT` and `qR=0`. Since `R` is injective, (7)--(9) give

```text
Sv-Ta=ax,       SW-TS=aq,       T^2=SR.               (10)
```

## Block stabilization

Adjoin the relation projective `Q_1` as a row of zero forward generators
and put

```text
q'=(q,0),
v'=(v,-a)^T,

W' = [ W   R ]
     [-S  -T ].                                        (11)
```

Equations (2), (5), and (10) give the four strict block identities

```text
x^2=q'v',       xq'=q'W',
W'v'=v'x,       (W')^2=v'q'.                          (12)
```

For example, the upper blocks use
`Wv-Ra=vx`, `W^2-RS=vq`, and `WR-RT=0`; the lower blocks are exactly
(10). All newly adjoined source and return entries run through vertices
different from `p`, and zero forward entries are allowed in claim 56.
That claim applied to `(q',v',W')` proves (3).

The left-module statement follows by passing to `A^op`.

## Boundary exposed

The first relation module does not break the infinite marked strand. Its
defects can be absorbed by a finite block stabilization, and injectivity of
the relation matrix forces all second-level coherences exactly.

If `R` is not injective, the three expressions in (6) lie in `ker R` and
need not vanish. They are the next syzygy-level obstruction. Accordingly,
a bounded matrix-square packet must have a correction module of projective
dimension at least two; iterating the stabilization through a longer finite
projective resolution is the next question.

## Canonical implications

- Claim 56 extends from projective correction modules to correction modules
  of projective dimension at most one.
- The two first matrix defects and all three coherence defects have explicit
  formulas; the latter land one syzygy deeper.
- Any surviving bounded one-loop packet must use a correction module with a
  nonzero second syzygy, or fail the finite matrix-square setup earlier.
