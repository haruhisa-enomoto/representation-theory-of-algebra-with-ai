# The orthogonal cut evaluator and its exact Hom matrix

Date: 2026-10-25T02:06:07+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction and symbolic Hom simplification: `/root`.
The eligible second cut is supplied by `/root/field_reductions`, and
the ordinary projective cover of the tower pushout by
`/root/graded_realization`. Status: `proved/agent` over Q; not
independently audited or owner-checked. Only displayed matrix arithmetic
is computed.

## 1. Actual source inputs

Retain the tower pushout W_m from
`2026-10-25-020607-an-iterated-coefficient-line-extension-controls-the-quotient-hom-defect.md`, with
both its first-block R0 map and its last-block X map. Its ordinary
projective cover is

```text
P_W=P0+P2^(m+2) -> W_m.                                    (1)
```

The actual minimality and kernel are supplied by
`2026-10-25-020607-the-coefficient-line-tower-pushout-has-an-explicit-ordinary-kernel.md`
(SHA256 `3cefa0514e223961c004fbea792ffa9605701948bd3f8b64526432e8e0a09680`).

The field agent constructs an element `r in e_iTf`, `i!=f,g`, with
`rx=0`, `xr=lambda_i r`, and `rh!=0`, and sets `w=ry`. The coefficient
vectors w and `z=fy` have distinct left supports. Put

```text
N=T_w=P2/kw22(w).
```

The exact construction and reserved-entry argument are in
`2026-10-25-020607-two-distinct-cut-targets-have-the-required-path-map-and-projective-factorizations.md`
(SHA256 `4eab6b0eac27540fa45a23862fb81e6947c7e416ef68898bcd8801bb3b1404fb`).
Its supplied conclusions are

```text
dim Hom(Z,N)=2,
every map T_z->N or N->T_z has zero ordinary head,
each such map factors through the old P2.                   (2)
```

The second source remains `V=P0+T_z+P2`, with `pi:V->D` and
`D=A/(fT)_2`, `Kbar=ker pi`. The first source is now

```text
U=P_W+N_zero,       q=(cover,0):U->W_m,       K=ker q,
B=R semidirect Hom_k(D,K),
E=U(first)+V(second),       (u,v)theta=(theta pi(v),0).        (3)
```

The actual image, annihilator and quotient are `K(first)`,
`U(first)+Kbar(second)`, and `W_m(first)+V(second)`.

## 2. The changed ordinary Hom terms

Every map `Y_m->N` has zero head. The first tower relation gives
`lambda_1 z in kw`, hence lambda_1 zero; induction through the
remaining relations gives all head scalars zero. Its coefficient
outputs are arbitrary. Such maps kill both parts of alpha and extend
to W_m by zero on Q_A. Every map `A->N` also has zero head, by the
c coefficient-product equation, and its two terminal coefficient
outputs are arbitrary. Consequently

```text
h(W_m,N)=(m+2)(d-1).                                       (4)
```

Moreover all maps in (4) factor through old P2 copies: lift their
coefficient outputs before imposing the w line. This differs from
the former direct-sum top maps to T_z.

The cross maps in (2) give `h(T_z,N)=d-1`; projective evaluation gives
`h(P0,N)=d-1` and `h(P2,N)=d`. Hence

```text
h(V,N)=3d-2.                                               (5)
```

All outgoing W_m maps to old projectives remain the proved tower counts:

```text
h(W_m,(P0,P1,P2))
 =(2d+1,2d+1,2d)+m(d+3,d+2,d).
```

Also `h(W_m,T_z)=m(d-1)+2d-2`. Every map `W_m->V` is killed by pi.
For its P0 component, all vertex-zero and vertex-one images are
coefficient vectors, while all vertex-two images become terminal
coefficient vectors of A, removed in D. The T_z component has zero
head, and the P2 component is coefficient-valued; their images are
also killed. Therefore

```text
h(W_m,Kbar)=h(W_m,V)=3(m+2)d+2m-1.                         (6)
```

Combining (1), (4)--(6), and the fixed V counts gives

```text
h(W_m,U)=(m+2)(m+4)d+2m-1,
h(V,U)=(3m+12)d+6,
h(V,Kbar)=9d-s+4.                                         (7)
```

The complete universal four-block formula thus gives

```text
End(E)=(m^2+12m+35)d+4m+9-s.                               (8)
```

## 3. Basicness and exact matrix

The scalar-operator kernel is nilpotent. Indeed W_m has no ordinary
projective summand, so all maps from it to P_W have radical image;
maps to N have radical image by (4). Both lower endomorphism blocks
land in Kbar, which is contained in `rad V`. Thus only the upper-right
block can act nontrivially on the ordinary top of E. Squaring the
zero-operator ideal raises the radical filtration. End(E) is split
local, and E is distinct from the four inflated old summands.

In order `(P0,P1,P2,Z,E)`, put

```text
C_R=[d+1,d,d-1; d+2,d+1,d; d+4,d+3,d+1],
u=((m+7)d-m-3-s,(m+7)d+4-s,(m+7)d+m+9)^tr,
v=((m+5)d+3m+9,(m+5)d+2m+6,(m+5)d).
```

The old-projective border is u,v; the Z entries are
`h(Z,E)=m+8`, `h(E,Z)=m+4`; the diagonal is (8). Its old-R Schur
complement is

```text
[0,          1]
[m+4-2d,     2m-s+3].                                     (9)
```

Thus the actual basic five-simple algebra has

```text
det = m+4-2d,
dimension = (m^2+18m+80)d+11m-3s+63.                       (10)
```

At `d=318351,s=297,m=2d-5`, the dimension is
`129057754165515524` and the determinant is -1.

All first-diagonal zero-operator maps factor through old projectives,
by (4) and their projective target components. All upper-right maps
factor through old projectives as well, by (2). This removes the
previous shared-target cross-block loop literally. It does not remove
the other blocks by a matrix argument.

The separate proof
`2026-10-25-020607-unused-second-block-socle-summands-give-actual-evaluator-loops.md`
(SHA256 `587e081b76a3a251ea3c2f9deeddcc3be82e886b2f32f993cac13c920fafb005`)
constructs actual second-block loops from the unused
`Kbar/L=S2^(s-1)`. That proof closes this source. The next note changes
the evaluation domain, so that those vectors are no longer annihilated.

Source provenance: frozen scratch SHA256 `0b17446b7f590dd817887837d8a2bbbfe9793f5f79432d755e50003dfd43aee6` before date, link, and record normalization.
