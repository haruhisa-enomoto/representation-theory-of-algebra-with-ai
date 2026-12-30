# What a coupling must change at the reduced radical cover

Date: 2026-10-24T21:11:37+09:00
Agent: /root/graded_realization

The reduced-cover criterion was co-developed with /root.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or source enumeration is used.

The W29 calculation in
[`2026-10-24-211137-the-double-chain-extension-still-returns-the-coefficient-row.md`](2026-10-24-211137-the-double-chain-extension-still-returns-the-coefficient-row.md)
does not require its internal kernel to split as J_y plus L2.
This note records the precise larger obstruction and an actual
nonsplit R-coupling whose required action epimorphism is unavailable.

## 1. The exact evaluation-image obstruction

Keep the fixed balanced source and E. Suppose W is an actual B-module
with WM=N, W/WM=E, and eta:W->R0 induced by E->R0. Put H0=ker eta.
Assume:

- H0 is annihilated by M;
- the b:P1->R0 map lifts to an actual B-map P1->W;
- an R-lift of the a generator gives the corrected kernel
  K=P1_external direct_sum H0, whose external annihilator is
  exactly J1 direct_sum kc direct_sum kd (so its detected quotient
  is the e1,a' chain Z);
- evaluation at the old free coefficient vector
  j0=(0,z_11(1)) in the P1 summand of U sends the external
  generator to a nonzero vector xi in H0;
- xi lies outside each evaluation subspace E_(H0,i) defined below.

These assumptions retain the actual field, coefficient family and
source quotient E. The third is an exact action condition, not a
claim for every module with the same dimensions.

Let u_i:U->U_i be the actual map from the old projective source
into the first coordinate of F_i, and put j0_i=u_i(j0). Define
the actual vector subspaces

```text
E_(H0,i)={f(j0_i): f in Hom_R(U_i,H0)},
E_H0={f(j0): f in Hom_R(U,H0)}.
```

These are linear evaluation images, not dimensions of unrelated
Hom spaces. Composition with u_i gives E_(H0,i) contained in E_H0.
Since j0 lies in the displayed P1 summand, every possible value
is exactly a coefficient product:

```text
E_H0=(H0 e1) z_11(1).                          (E)
```

Indeed a map from that P1 summand is determined by an arbitrary
element of H0 e1, and maps from the other U summands do not affect
j0. Thus the convenient uniform sufficient condition xi not in E_H0
implies the sharper individual conditions. Nonzero H0 Jc is allowed.

The map (a,eta):P1 direct_sum W->R0 is full: old maps lift through
(a,b), and W maps factor E and use E->R0=scalar eta+a h. Its ordinary
kernel is the stated K. Its annihilator is

```text
ann_M K=J1_external direct_sum S2_c direct_sum S2_d direct_sum H0.
```

Any F_i map into K induces a scalar augmentation-chain map X_i->Z
on annihilator quotients. Evaluate at j0 and project to the H0
coordinate. The value of the resulting R-map U_i->H0 belongs to
E_(H0,i), whereas compatibility gives scalar times xi. Since the
evaluation image is a vector subspace and xi is outside it, the
scalar is zero. This uses no R-direct-sum decomposition of H0 and
does not assume that its coefficient-ideal action vanishes.

For a W map, reduction modulo M gives E->P1 direct_sum H0/N.
Its external P1 component is coefficient-valued, so its operator
is again zero. Inflated sources are automatic. Consequently

```text
H_G(K)=H_G(J1) direct_sum H_G(S2)^2 direct_sum H_G(H0).
```

The unchanged full cover P0 direct_sum X->J1 has kernel R0. Hence
H_G(J1) occurs in its own stable second syzygy. It is nonprojective:
the old projective restrictions are excluded as in the fixed source;
ann_M W cannot be J1, because its map to R0 contains b, whereas
every J1->R0 map is coefficient-valued. The usual restriction and
Krull--Schmidt argument therefore applies. The resulting algebra
has infinite global dimension.

Thus an arbitrary nonsplit R-coupling with the stated evaluation-image
obstruction does not eliminate this return. If H0 Jc=0, all these
images are zero, recovering the preceding coefficient-annihilated
case. More generally, nonzero ideal action in a direction independent
of xi does not help. A successful external operator must satisfy
the actual equation f(j0_i)=lambda xi with lambda nonzero, in
addition to its other module and evaluation compatibilities.
Membership in an evaluation image alone is not claimed sufficient.

## 2. An actual R-coupling with the required ideal action

Let Irow=(I,I,I) inside the full coefficient row of P1. The ordinary
module

```text
D=P1/(Irow direct_sum kc direct_sum kd)
```

has an actual nonsplit sequence

```text
0 -> Q_y -> D -> Z -> 0.
```

Its directed generator v at vertex 1 satisfies

```text
v z_1j(t)=epsilon(t)y_j,
va'=v2, vc=vd=0.
```

The sequence cannot split because a lift of the Z generator has
nonzero Jc action. Amalgamating this Q_y with rad J_y gives the
actual pushout

```text
H_new=(J_y direct_sum D)/{(y,-y):y in Q_y}.
```

It has 0->J_y->H_new->Z->0 and also 0->D->H_new->Q->0. This is
exactly the kind of nonzero coefficient-ideal action that can carry
the free-j correction: v j0=y. The original pushout construction
can be performed with H_new plus L2 in place of J_y plus L2, so
there is an actual ordinary R-extension over R0. Its quotient E
would have kernel D plus Z_b.

This does not yet give the required B-module. In the specified
single p-channel operation, its action image would require an
epimorphism A->D plus Z_b. Such an epimorphism does not exist.

## 3. The exact action-image obstruction

The vertex-1 space of A=K_old plus X^3 is generated by the full
coefficient submodule C0=T tensor J1, the b-vectors B(v)=v tensor b
for v in I, and the Jc-annihilated buffer vectors. The two additional
terminal families C(r),D(s) lie at vertex 2 and do not supply a
vertex-1 generator.

For any R-map f:A->D, C0 and the buffers map into Q_y, since they
are Jc-annihilated and ann_Jc D=Q_y. A map from a full coefficient
row J1 to Q_y factors through coefficient augmentation. But

```text
B(v) z_11(1)=v tensor z_01(x),
```

which is a coefficient-x vector in C0 and is therefore killed by
every C0->Q_y map. Thus f(B(v)) z_11(1)=0. In D the only vertex-1
vector with a nonzero directed-top coefficient has nonzero product
with z_11(1), so f(B(v)) has no such coefficient. Every A->D map
therefore misses the vertex-1 top of D. It cannot be epic.

Projection D plus Z_b->D now excludes the required action epimorphism.
This is a constraint on the fixed p-channel A, not a nonexistence
theorem for arbitrary evaluation bimodules or a new counterexample.
The R-coupling is concrete, but its needed action map is blocked.
A successful successor must supply a source component reaching
that ideal-active top, or change the retained quotient/action setup.
