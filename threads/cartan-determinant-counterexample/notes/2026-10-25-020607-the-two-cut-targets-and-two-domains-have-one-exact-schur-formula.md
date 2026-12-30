# The Schur theorem for either cut target and either second quotient

Date: 2026-10-25T02:06:07+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` requested the common exact scope after
the two quotient changes. The eligible orthogonal target T_w is supplied
by `/root/field_reductions`. Status: `proved/agent` over Q; not independently
audited or owner-checked. No computation is used.

This theorem concerns the actual universal evaluation construction and
its basic Cartan determinant. It asserts no finite-global-dimension
transfer.

## 1. Scope

Use the fixed repaired R, Z, `T_z=P2/kz22(fy)`, and the eligible
`T_w=P2/kw22(w)` from `2026-10-25-020607-the-distinct-cut-target-preserves-the-tower-negative-unit.md`. The ordinary
second source is always

```text
V=P0+T_z+P2.
```

Choose either of its actual quotients

```text
pi_0:V->D0=A/(fT)_2,       K0=ker pi_0=Kbar,
pi_1:V->D1=A/k(fy)_2,      K1=ker pi_1=L.                  (1)
```

For both choices, the following facts have already been constructed:

```text
Kj subset rad_R V,
h(Z,Kj)=3,
dim(Kj)_1-dim(Kj)_0=3.                                    (2)
```

Choose `N=T_z` or `N=T_w`. Both satisfy

```text
h(Z,N)=2,
dim N_1-dim N_0=1.                                        (3)
```

Let W be any nonzero finite-dimensional R-module with no ordinary
projective direct summand. Choose its ordinary projective cover
`p:P_W->W` and define

```text
U=P_W+N_zero,       q=(p,0):U->W,       K=ker q,
M_j=Hom_k(Dj,K),       B_j=R semidirect M_j,
E_j=U(first)+V(second),
(u,v)theta=(theta pi_j(v),0).                              (4)
```

No assumption on `Hom(W,N)`, its ordinary-head image, or its stable
factorizations is made in this theorem.

## 2. Exact image and localness

The full linear evaluation in (4) gives

```text
E_j M_j=K(first),
ann E_j=U(first)+Kj(second),
E_j/E_j M_j=W(first)+V(second).                            (5)
```

Every endomorphism has one scalar lambda and correction spaces

```text
F11-lambda id_U in Hom(W,U) q,
F12 in Hom(V,U),
F21 in Hom(W,Kj) q,
F22-lambda id_V in Hom(V,Kj).                              (6)
```

The lambda-zero ideal is nilpotent. Every map W->P_W has radical
image, because a nonzero projective-head image would split a projective
summand from W. The remaining first-diagonal top maps may run from
P_W to N, but they kill N because q is zero there. The two lower
blocks have radical image by (2). The only possible top order is

```text
V -> P_W -> N,
```

with a possible direct map V->N. A triple product of lambda-zero
endomorphisms therefore has radical image, and subsequent powers raise
the R-radical filtration. This proves split localness of End(E_j).

In particular the proof remains valid when maps W->N have nonzero
ordinary-head image. Such maps can create further radical or Gabriel
loops, but cannot create an idempotent splitting in (6). The four
inflated old summands and E_j form a basic five-object generator.

## 3. The exact determinant

For an ordinary module V0 define

```text
delta(V0)=h(Z,V0)-dim(V0)_1+dim(V0)_0,
beta(V0)=h(V0,Z)-Hom(V0,R) C_R^(-1)(0,1,1)^tr.              (7)
```

Each old projective has delta and beta zero. Equations (2)--(3) give
`delta(Kj)=0`, `delta(N)=1`. Thus (5) implies

```text
h(Z,E_j)-h(P1,E_j)+h(P0,E_j)=1.                            (8)
```

The quotient in (5) gives the outgoing Schur defect
`beta(W)+beta(V)`. The actual cut-projective Hom calculation gives
`beta(V)=1`, independently of j and N. Eliminating the old R block
therefore gives exactly

```text
[0,             1]
[beta(W)+1,     eta_j],                                   (9)
```

where eta_j is the remaining diagonal Schur entry. As `det C_R=-1`,

```text
det C(End_Bj(R+Z+E_j))=beta(W)+1.                          (10)
```

The conclusion is a statement about the basic Cartan matrix, by the
proved localness above. The exact negative-unit condition in all four
specified constructions is `beta(W)=-2`.

Changing N or changing the second quotient can materially alter
operators, kernels, and loop factorizations while leaving (10)
unchanged. Conversely (10) supplies no reason for any of those
homological obstructions to vanish. Those obligations remain separate
and must be proved using the actual action (4).

Source provenance: frozen scratch SHA256 `536ff1437e0e3b11220a01cf9102c7579ccf0b5ac730054da0723a911856a5f7` before date, link, and record normalization.
