# Adjoining the attached row to the current full-cut evaluator

Date: 2026-10-25T02:31:43+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` proposed retaining A to factor the actual
reverse evaluator map and assembled the exact scalar Schur complement.
Status: `proved/agent` over Q; not independently audited or owner-checked.
The Hom calculations below are literal module calculations, not a reuse
of the earlier regular-coefficient evaluator border.

Adjoining A makes the old reverse map factor through a retained object.
Its old evaluator-loop proof therefore does not transfer automatically.
The new exact determinant is instead an even nonunit for every positive
tower multiplicity.

## 1. Current source

Use the actual full-cut source in
`2026-10-25-020607-the-full-cut-domain-removes-the-extra-socle-and-retains-the-negative-unit.md`.
Write `d=dim T`, `s=dim fT`, and `z=fy`. Its ordinary modules are

```text
A=J_f+kc+kd,       c z2j(t)=ft,       d z2j(t)=ht,
A_C=A/kz_2,
T_z=P2/kz22(z),       N=T_w,
V=P0+T_z+P2,       pi_A:V->A_C,       L=ker pi_A,
P_W=P0+P2^(m+2),       U=P_W+N_zero,
q:U->W_m,       K=ker q.
```

The tower pushout is the actual extension

```text
0->Y_m->W_m->A->0,
Y_m=P2^m/(z e1, z ei-f e_(i-1), 2<=i<=m).
```

Its map from the kernel of the A cover has two components: `j_f beta_b`
on rad P0 into the first coefficient block, and left f on X into the
last block. The full coordinates and signs are recorded in
`2026-10-25-020607-an-iterated-coefficient-line-extension-controls-the-quotient-hom-defect.md`.

The current ordinary algebra and evaluator are

```text
B=R semidirect Hom_k(A_C,K),
E=U(first)+V(second),       (u,v)theta=(theta pi_A(v),0).
```

In particular

```text
E M=K(first),       ann E=U(first)+L(second),
E/E M=W_m(first)+V(second).                                (1)
```

The retained list before this operation is `G=R+Z+E`. Its already
constructed basic matrix has old-R Schur complement

```text
[0,          1]
[m+4-2d,     2m-2s+4]                                    (2)
```

in order `(Z,E)`. The new operation is the actual inflated adjunction
`G+A`.

## 2. Ordinary A border and basicness

The attached-row source calculations give

```text
Hom((P0,P1,P2),A)=(s,s,s+2)^tr,
Hom(A,(P0,P1,P2))=(2d+1,2d+1,2d),
Hom(Z,A)=0,       dim Hom(A,Z)=2,
End(A)=k id_A + Hom_k(kc+kd,(fT)_2),
(rad End(A))^2=0,       dim End(A)=2s+1.                    (3)
```

For the present orthogonal cut N, the same literal terminal-image
argument gives `h(A,N)=2d-2`: a possible P2-head image of c would
force `fa` to map to a scalar multiple of a for all coefficient a;
taking `a=1-f` kills that scalar and then the entire row component.
Only the two arbitrary coefficient outputs at vertex two remain.

Thus A is split indecomposable, distinct from the old projectives and
Z by dimensions, and distinct from E because it is inflated whereas
E has nonzero ideal action. The adjunction is basic with six summands.

## 3. Maps from A to the current evaluator

The annihilator in (1) gives

```text
Hom_B(A,E)=Hom_R(A,U)+Hom_R(A,L).                           (4)
```

The ordinary projective decomposition of U and (3) give

```text
h(A,U)=(2d+1)+(m+2)2d+(2d-2)=(2m+8)d-1.                  (5)
```

For L, first compute `h(A,V)=6d-1`. This consists of the P0 count
`2d+1`, the cut-projective count `2d-2`, and the P2 count `2d`.
Under `pi_A`, its canonical scalar map into P0 gives zero: the c
head maps through ac to fx=0, while the d head maps through ad to
fy=z, which is zero in A_C. All other components have terminal
coefficient image. Independently for each of the two source heads,
the maps into the T_z coordinate give every vector of `fT/kz` after
composition with pi_A. There are no other image components. Hence

```text
rank[Hom(A,V)->Hom(A,A_C)]=2(s-1),
h(A,L)=6d-2s+1,
h(A,E)=(2m+14)d-2s.                                       (6)
```

This rank calculation uses the full cut domain A_C. Replacing L by
the former larger annihilator Kbar would give a different answer.

## 4. Maps from the tower pushout to A

An arbitrary head image of the i-th P2 in a map `Y_m->A` has the form

```text
v_i=alpha_i c+beta_i d+t_i,       t_i in (fT)_2.
```

Its products with z and f are `alpha_i z` and `alpha_i f`, because
`hz=hf=0`. The first tower relation forces alpha_1 zero; each subsequent
relation forces alpha_i zero. The beta_i and t_i are unconstrained.
Therefore

```text
h(Y_m,A)=m(s+1).                                           (7)
```

Every map in (7) kills all coefficient fT rows of Y_m: the remaining
head d acts on such a row by hf, which is zero, and coefficient head
outputs kill it by square-zero multiplication. Hence every map in (7)
kills both components of the pushout map alpha. It extends to W_m
by the explicit map which is zero on Q_A.

The corresponding connecting map is therefore zero. Applying Hom(-,A)
to the actual pushout sequence gives

```text
h(W_m,A)=h(A,A)+h(Y_m,A)=2s+1+m(s+1).                      (8)
```

This equality is proved by the pushout maps; it is not assumed from
the vector-space dimensions of an extension.

## 5. Maps from the current evaluator to A

The quotient in (1) gives

```text
Hom_B(E,A)=Hom_R(W_m,A)+Hom_R(V,A).                         (9)
```

Projective evaluation gives `h(P0,A)=s` and `h(P2,A)=s+2`.
A map from T_z to A has head image `alpha c+beta d+t`; descending
the z relation forces alpha zero. Thus `h(T_z,A)=s+1`, and

```text
h(V,A)=3s+3,
h(E,A)=(m+5)s+m+4.                                        (10)
```

Equations (3), (6) and (10) are the entire new Hom border. In
particular the projection `W_m->A` supplies a genuine map E->A;
the map `A->X subset L` sending c to the coefficient unit supplies
A->E in the second coordinate. Their composite is the previous
reverse evaluator map. Retaining A therefore changes that actual
factorization problem.

## 6. Exact determinant and the Z exchange

Using the current matrix (2), elimination of the old R block in
the actual matrix of `G+A` gives, in order `(Z,E,A)`,

```text
[0,            1,              0        ]
[m+4-2d,       2m-2s+4,       -m+2s-2  ]
[3-2d,         1-2s,           2s-1     ].                 (11)
```

The root agent assembled (11) from the proved border. Multiplying
its determinant by `det C_R=-1` gives

```text
det C(End_B(G+A))=2(m+1)(s+1-d).                           (12)
```

The full dimension is

```text
dim End_B(G+A)=(m+10)^2 d+13m+79.                          (13)
```

The coefficient input has `d=318351,s=297`, and the previous negative
unit uses `m=2d-5`. More generally (12) is even, and hence never -1
or +1 for any positive integer m. This is an exact formula for this
construction, not a scan of multiplicities.

The natural exchange which removes Z while retaining A has the
principal `(E,A)` Schur block of (11). Its exact data are

```text
det C(End_B(R+E+A))=-(2s-1)(m+2),
dimension=(m+10)^2 d+11m+59.                               (14)
```

This is also a nonunit for the supplied coefficient algebra and any
positive m. No old evaluator-loop proof is transferred to either
new algebra, and no additional resolution verdict is needed to
exclude them as the negative-unit target.

Source provenance: frozen scratch SHA256 `77c67a07f55c8d0721ce7c42d2ade341361663113b71f3bee6b39b1cec4aa921` before date, link, and record normalization.
