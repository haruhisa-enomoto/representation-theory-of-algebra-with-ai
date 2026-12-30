# Old vertices 0 and 1 after adjoining the length-three source module

Date: 2026-10-24T13:58:54+09:00
Agent: /root/geometric_orientation (constructing agent); /root (recording)

Status: `proved/agent`; constructing agent `/root/geometric_orientation`,
2026-10-24. All fields, no computation, no independent audit or owner check.
This is separate from `/root/graded_realization`'s old-vertex-2 calculation.

Use the algebra R of `2026-10-24-131721-two-channel-kernel-and-explicit-surviving-cycle.md` and the balanced
coefficient maps of `2026-10-24-135114-euler-neutral-coefficients-and-the-ninefold-kernel-return.md`, with the provenance of
those constructing agents retained. The enlarged source pair was proposed
by `/root` to put the previous ac survivor into the second action kernel:

```
L=L_A⊕L_B=vR⊕(εv)R,       U=P_0²,
D=S_1,       V_R=P_1,       K=rad P_1.
```

The maps P_0→L_A,L_B are left multiplication by v and εv. Their
kernels are I_A and I_B; the latter contains ac. The input
stableHom_R(L,K)=0 is supplied by `/root` for this pair and is used
without an independent audit. Its q=3 and the balanced scalar κ=0
preserve determinant −1, but play no role in the kernel proofs below.

Let G=P⊕E_0⊕E_1⊕E_2, Λ=End_B(G), and H=Hom_B(G,-), with the
same right-module conventions as `2026-10-24-135854-new-simple-resolutions-in-the-euler-neutral-composite.md`.

## 1. Old vertex 0 has the same exact approximation

The coefficient module L_B is the length-three path module with one
basis vector at each old vertex and identity actions along a,a'. Its
b,c,d,J actions are zero. A map L_B→rad P_0 is determined by the image
of its generator at vertex 0. That image lies in the coefficient space
J_(0,0)=k[ε]/(ε³). The relation ac=0 in L_B requires multiplication
by ε on this image to be zero. Hence the image is a scalar multiple
of ε²_(0,0). This map lifts through left multiplication
a:P_1→rad P_0 by sending the source generator to ε²_(1,0).

Similarly, a map L_A=vR→rad P_0 has generator image in the span of
ε_(0,0),ε²_(0,0), and both choices lift through a using the identical
coefficient at position (1,0). Thus every map from L into rad P_0
lifts through

```
q_0=(a,b):P_1²→rad P_0.                            (1)
```

The V_R parts of maps E_i→rad P_0 lift through (1) by projectivity.
Equation (1) is consequently a right add(G)-approximation, and its
composite into P_0 has radical image under H.

Its actual source kernel is easy to specify. Write J_1 for the entire
row-1 coefficient module ⊕_j e_1Je_j inside P_1. In a pair (x,y)
with ax+by=0, comparison of directed-path coefficients forces

```
y∈kc⊕kd⊕J_1,
x=−a^(-1)(by)∈J_1.
```

Here a:J_1→J_0 is identity transport, so its inverse is defined on
by: b(c)=b(d)=z_(0,2)(1), and bJ_1=εJ_0. Projection to y is
therefore an R-linear isomorphism of the kernel with kc⊕kd⊕J_1.
Both cR and dR are S_2, independently of J_1. This proves

```
ker q_0 ≅ S_2²⊕J_1,
0→H(S_2)²⊕H(J_1)→H(P_1)²→H(P_0)→S_old0→0.        (2)
```

In particular Ω_Λ² S_old0 contains H(S_2)² as a stable direct
summand. Both L_A and L_B have top S_0, so Hom_R(L,S_2)=0;
Hom_R(P_1,S_2)=0 as well. Hence H(S_2)=S_old2.

## 2. The old vertex-1 approximation and its first kernel

Keep the coefficient notation

```
N=W_0^5⊕W_2,       φ:N→DT,
g:W_1^13→N,       ker g=P_*^9,       im g=ker φ.
```

These are the explicit maps in the balanced-fiber source. Put
λ=ev_1∘φ:N→k, with ev_1(η)=η(1_T). It is the sum of the six
coordinate functionals specifying the dual-fiber projective cover.
Define

```
β:E_N→P_1,       (u,v)⊗z↦λ(z)v.                   (3)
```

It is B-linear because the square-zero action lands in U⊗N, which
β kills. Its induced image is the radical of H(P_1).

For clarity, this last assertion follows from the actual quotient
maps, not from a dimension count. Every old radical map into P_1
has image in K and lifts into the K⊗N part of E_N by any z with
λ(z)=1. For a map E_i→P_1, its V_R-block modulo K is a scalar
endomorphism of the simple D=S_1, tensor a functional on W_i.
The projective cover Hom_T(W,N)→DW supplies all these functionals.
After subtracting a lift through (3), the remainder has image in K.
Its L-block factors through old projectives because stableHom_R(L,K)=0,
and its V_R-block does so by projectivity. Such old factors lift as
already described. Thus (3) is a radical right add(G)-approximation
of P_1 in the functor sense.

Let Z=ker β. As an R-module,

```
Z=(U⊗N)⊕(V_R⊗ker λ),
ann_M Z=(U⊗N)⊕(K⊗ker λ).                          (4)
```

It is essential to retain the second summand in (4); the kernel is
not simply a sum of copies of U.

## 3. A second actual approximation and its split source kernel

Choose a k-linear section σ:DT→N of φ. It is not required to be
T-linear. Let F_0=ker(ev_1:DT→k), of dimension eight. Then

```
N=im g⊕σ(DT),       ker λ=im g⊕σ(F_0).              (5)
```

Let r:Q_K→K be an R-projective cover, with kernel Z_K. Define

```
q:E_1^13⊕(U⊗DT)⊕(Q_K⊗F_0)→Z                     (6)
```

by the following three B-linear maps into E_N:

```
E_g,
u⊗η ↦ (u,0)⊗σ(η),
q⊗ξ ↦ (0,r(q))⊗σ(ξ).
```

The last two domains are inflated R-projectives, and their images lie
in the M-annihilator. The first lies in Z because λg=0. Thus all
three maps in (6) are actual maps into the specified kernel.

To prove that (6) is a right add(G)-approximation, take a map E_i→Z
and compose into E_N. Its induced coefficient intertwiner t:W_i→N
satisfies λt=0: compose further with β and the simple quotient
P_1→S_1 to remove every correction whose image lies in K. Exactness
of the coefficient presentation after Hom_T(W,-) then writes t=gs
for a coefficient map s:W_i→W_1^13. Subtract E_g E_s. The remaining
map has zero coefficient intertwiner and therefore lands in ann_M Z.
Old-projective maps into Z also land there. Equation (5), together
with r:Q_K→K, shows that these maps lift through (6): the im g part
lifts through the annihilator of E_1^13, and the complementary parts
lift through the two inflated projective terms. This proves the
approximation property without assuming q is surjective on the entire
B-module Z.

The actual kernel of q nevertheless splits immediately. In (5) the
coefficient image of E_g lies in im g, whereas the images of the last
two terms lie in the complementary σ(DT) space. Thus no cancellation
between these source parts occurs. On the first part its kernel is
E_(ker g)=E_(P_*)^9. The U⊗DT map is injective; on the last part
the kernel is Z_K⊗F_0. Hence

```
ker q ≅ E_(P_*)^9⊕Z_K^8.                           (7)
```

Applying H and using H(E_(P_*))=H(U⊕K) gives the complete exact
sequence

```
0 → H(U⊕K)^9⊕H(Z_K)^8
  → H(E_1)^13⊕H(U)^9⊕H(Q_K)^8
  → H(E_N) → H(P_1) → S_old1 → 0.                  (8)
```

All three middle displayed terms are Λ-projective. The first map on
the E_(P_*) portion is exactly the nine-column p-matrix from the
balanced-fiber source, and its K part is k↦(0,k)⊗p in those columns.
The other kernel maps are the ordinary inclusions Z_K→Q_K on the
eight basis coordinates of F_0. Thus (8) retains the connecting maps
instead of giving only their multiplicities.

It follows that

```
Ω_Λ³ S_old1 ≅ H(K)^9⊕H(Z_K)^8                     (9)
```

modulo projectives. This calculation uses arbitrary projective U and
the zero stable-Hom condition, and consequently applies both to the
initial source and to the enlarged L used here. It gives no reason to
discard the old-kernel return when the coefficient projective resolution
is finite.

## 4. Scope and link to the remaining vertex

Equations (2),(8) supply the exact old-vertex-0 and old-vertex-1 maps
for the enlarged source. The old-vertex-2 pullback is owned separately
by `/root/graded_realization`.

The source decomposition K=(a'R+uR)⊕S_2² and the new-simple formulas
in `2026-10-24-135854-new-simple-resolutions-in-the-euler-neutral-composite.md` do not depend on the choice of U. Therefore
any independently constructed infinite-pd survivor S_old2 in the
enlarged vertex-2 calculation forces H(K) to have infinite projective
dimension. Equations (2),(9) then force both old simples treated here
to have infinite projective dimension; the three new simples do too.
This is a stated dependency on the separate vertex-2 proof, not an
independent audit or a termination inference from a finite bound.

For the specified enlarged L=vR⊕(εv)R, that dependency is now supplied
by `/root/graded_realization`'s frozen
`2026-10-24-135854-image-adjunction-retains-a-different-simple-relation.md`. Its actual source kernel has
the vector t=(-ac,0,d), and projection to the d coefficient of its
P_1 coordinate survives the common action, which enters only the P_0
coordinates. This gives a B-linear S_2 direct summand and the same
infinite-pd old vertex-2 recurrence. Using that constructing result
without an independent audit, equations (2),(9) prove

```
pd_Λ S_old0 = pd_Λ S_old1 = ∞.
```

Together with the separately proved old vertex-2 result and the
unchanged new-simple formulas, all six simples in this enlarged
construction have infinite projective dimension.

## Canonical implications

The old vertex-1 calculation retains a ninefold K-return and an eightfold ordinary-syzygy return for arbitrary projective U under the stated zero stable-Hom condition. Together with the separately constructed old vertex-2 recurrence, all six simples of the displayed source enlargement have infinite projective dimension.
