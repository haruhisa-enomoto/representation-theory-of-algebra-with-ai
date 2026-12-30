# Finite relation towers stabilize into faithful matrix squares

Date: 2026-08-10T06:05:53+09:00
Agent: codex
Type: finite-projective-dimension propagation theorem

## Statement

Let `A` be a finite-dimensional split basic algebra over any field, let
`p` be primitive, and let `x in pJp \ pJ^2p` be a loop arrow. Suppose a
right `A`-submodule `U` of `pA` has a finite projective resolution

```text
0 -> Q_d --R_d--> Q_(d-1) -> ...
  -> Q_1 --R_1--> Q_0 --q--> U -> 0,                  (1)
```

where every `Q_i` is a finite direct sum of indecomposable projectives at
vertices different from `p`. Suppose there are maps

```text
v:pA->Q_0,       W_0:Q_0->Q_0
```

such that

```text
x^2=qv,       xq=qW_0.                                 (2)
```

Then

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1. (3)
```

Equivalently, a bounded matrix-square packet cannot have an
away-supported correction module of finite projective dimension. The
theorem is characteristic-free.

Claim 57 is the case `d<=1`. The point here is that its block stabilization
can be iterated: at every stage all new defects occur only in the newest
projective block and factor through the next resolution differential.

## The stabilization step

Use the following algebraic step. Suppose a block row `q_*`, column `v_*`,
endomorphism `W_*`, and relation column `rho` satisfy

```text
x^2=q_*v_*,       xq_*=q_*W_*,       q_*rho=0,
W_*v_*-v_*x=rho a,
W_*^2-v_*q_*=rho S,
W_*rho=rho T.                                          (4)
```

Put

```text
q_+=(q_*,0),       v_+=(v_*,-a)^T,

W_+ = [ W_*   rho ]
      [ -S     -T ].                                   (5)
```

The first two desired identities are exact:

```text
x^2=q_+v_+,       xq_+=q_+W_+.                         (6)
```

The remaining defects have zero old block and new-block entries

```text
W_+v_+-v_+x
 = (0, -Sv_*+Ta+ax)^T,

W_+^2-v_+q_+
 = [0, 0; -SW_*+TS+aq_*, -Srho+T^2].                  (7)
```

Exactly as in claim 57, multiplication by `rho` kills every nonzero entry
in (7):

```text
rho(Sv_*-Ta-ax)=0,
rho(SW_*-TS-aq_*)=0,
rho(T^2-Srho)=0.                                       (8)
```

Thus stabilization removes every old defect and pushes the new defects
one relation layer deeper.

## Induction down the finite resolution

At stage zero, exactness of (1) factors the associativity defects through
`R_1`:

```text
W_0v-vx=R_1a_1,
W_0^2-vq=R_1S_1,
W_0R_1=R_1T_1.                                        (9)
```

Apply (5) with `rho=R_1`. By (7)--(8), the new defects lie in
`ker(R_1)=im(R_2)` and only in the newly adjoined `Q_1` block. Hence they
factor through the column

```text
rho_2:Q_2->Q_0 direct-sum Q_1,       z |-> (0,R_2z).  (10)
```

The lifted action also preserves this relation column. Indeed,
`R_1T_1R_2=W_0R_1R_2=0`, so exactness gives a map `T_2` with

```text
W_1rho_2=rho_2T_2.                                    (11)
```

This is precisely the input (4) for the next stabilization.

The same argument repeats. After adjoining `Q_1,...,Q_i`, every higher
matrix defect has zero entries outside the newest `Q_i` block and is killed
by `R_i`; exactness makes it factor through `R_(i+1)`. The relation column
for the next step is `R_(i+1)` embedded into that newest block, and the
lifted action preserves it by `R_iR_(i+1)=0`.

At the last step, `R_d` is injective. Equations (8) then make all final
defects zero rather than merely one layer deeper. The resulting finite
block data on

```text
Q=Q_0 direct-sum ... direct-sum Q_d
```

satisfy the four strict identities

```text
x^2=q_fin v_fin,
xq_fin=q_fin W_fin,
W_fin v_fin=v_fin x,
W_fin^2=v_fin q_fin.                                  (12)
```

The forward row is `(q,0,...,0)`. Every block of `Q` is supported away
from `p`, so claim 56 applies to (12) and proves (3).

The left-module statement follows by passing to `A^op`.

## Boundary exposed

Finite relation towers are not a source of Pagoda-type absorption. The
ordinary projective resolution itself supplies every block needed to
strictify the square-zero matrix recursion, and finite length makes the
process terminate in exact identities.

Therefore a bounded packet at this boundary must have an infinite
away-supported projective resolution, acquire a marked projective somewhere
inside that resolution, or fail to package the loop square through one
`x`-stable correction module. The first alternative agrees with the
infinite bridge-tail obstruction already isolated by the final-tail claims;
the present theorem explains why infinite projective dimension is forced
at the explicit relation-matrix level.

## Canonical implications

- Claim 57 holds for every finite away-supported projective resolution, not
  only for one relation layer.
- Each block stabilization pushes all matrix-square defects exactly one
  syzygy deeper; no additional obstruction appears before an infinite tail.
- A surviving bounded matrix-square packet requires an infinite correction
  resolution or an earlier marked return.
