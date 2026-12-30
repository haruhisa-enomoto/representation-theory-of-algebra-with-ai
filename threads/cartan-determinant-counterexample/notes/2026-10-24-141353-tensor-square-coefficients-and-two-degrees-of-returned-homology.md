# The tensor square of the connected balanced coefficient pair

Date: 2026-10-24T14:13:53+09:00
Agent: /root/graded_realization (constructing agent); /root (recording)

Status: proved/agent over every field, not independently audited or
owner-checked. No computation or source-algebra search is used.

The input is the explicit coefficient pair constructed by
`/root/geometric_orientation` in
[The connected duplicated-Kronecker coefficient pair](2026-10-24-141353-connected-duplicated-kronecker-coefficients-and-their-return.md).
The present note constructs its tensor-square maps and identifies their
actual common-channel returns. It does not assert finite global dimension
of any new source endomorphism algebra or a general obstruction theorem
for dual fibers of projective dimension two.

## 1. The fixed input and tensor pair

Write T0 for the 12-dimensional algebra with quiver

```text
0 --a,b→1 --c,d→bar0 --a',b'→bar1
```

and relations ad=bc=0, ac=bd, cb'=da'=0, ca'=db'. Put
W_i=e_iT0 for i=0,1 and W=W_0⊕W_1. Both W_i have dimension four.
The coefficient algebra C0=End_T0(W) is the two-Kronecker algebra, with
source-row Hom matrix C0_Hom=[[1,0],[2,1]]. Let Q=DT0.

The input supplies an actual exact sequence of right T0-modules

```text
0→Kc --i→ A=W_1^5 --g→ N=W_0^4⊕W_1 --phi→ Q→0.       (1)
```

Here dim A=dim N=20 and dim Kc=dim Q=12. In the four W_0 slots of N,
labelled 0,a,b,z, the columns of g are

```text
E_0a, E_0b, E_ab, E_ba, E_aa−E_bb.
```

The fifth, W_1, slot is zero. The map phi uses the four coordinate
functionals dual to e0,a,b,z=ac=bd, and the functional dual to
s=ca'=db' on W_1: a functional lambda on e_iT0 gives
phi_lambda(x)(t)=lambda(xt).

The inclusion i is also explicit. Writing c_j,d_j,s_j in the j-th
copy of W_1, its bar0 basis has images

```text
d_1, c_2, c_1−d_2, c_3, d_4, d_3−c_5, c_4+d_5,
```

and its bar1 basis has images s_1,...,s_5. The induced a',b' maps,
in this order, are

```text
(0,s_1), (s_2,0), (s_1,−s_2), (s_3,0),
(0,s_4), (−s_5,s_3), (s_4,s_5).
```

Thus Kc is supported on the omitted vertices bar0,bar1, and
Hom_T0(W,Kc)=0. We use (1) and its maps as the inherited construction.

Now set

```text
T2=T0 tensor_k T0,      W2=W tensor_k W,
C2=End_T2(W2)=C0 tensor_k C0.
```

The four right T2-projective summands W_i tensor W_j, indexed in the
order 00,01,10,11, are split indecomposable and each has dimension 16.
Indeed each diagonal endomorphism ring is k, and the four tensor
idempotents are distinct. The natural Hom tensor isomorphism gives the
displayed endomorphism-algebra identification and the matrix

```text
C2_Hom=C0_Hom tensor C0_Hom
       =[[1,0,0,0],[2,1,0,0],[2,0,1,0],[4,2,2,1]].
```

Hence det C2_Hom=1, and w2=(16,16,16,16)^tr satisfies

```text
C2_Hom^(-1)w2=(16,−16,−16,16)^tr,
w2^tr C2_Hom^(-1)w2=0.
```

These are exact coefficient data. In particular dim T2=144,
dim C2=16, and dim W2=64.

## 2. The actual minimal coefficient resolution

Let F0=DW as a right C0-module. The input gives its minimal resolution

```text
0→P_1(C0)^5→P_0(C0)^4⊕P_1(C0)→F0→0.
```

Tensor this resolution with itself over k. For F2=D(W2)=F0 tensor F0,
the resulting projective terms, in degrees 2,1,0, are

```text
degree 2: P_11^25,
degree 1: P_10^20⊕P_11^5⊕P_01^20⊕P_11^5,
degree 0: P_00^16⊕P_01^4⊕P_10^4⊕P_11,
```

where P_ij=P_i(C0) tensor P_j(C0). Tensoring exact complexes over the
field proves exactness, and every differential has radical entries.
The nonzero degree-2 term therefore proves pd_C2 F2=2 over every field.
In particular this input lies outside a theorem whose hypothesis is
pd_C DW at most one; no assertion about any extension of that theorem
is made here.

## 3. The signed lifted tensor complex

Tensor the coefficient resolution with the (C2,T2)-bimodule W2.
It becomes the actual right T2-module complex

```text
L_2=A tensor A
  --d_2→ L_1=(A tensor N)⊕(N tensor A)
  --d_1→ L_0=N tensor N,

d_2(a0 tensor a1)=(-a0 tensor g(a1), g(a0) tensor a1),
d_1(x,y)=(g tensor 1)(x)+(1 tensor g)(y).             (2)
```

This uses the usual homological total-complex sign. Thus d_1d_2=0
literally, including in characteristic two. The dimensions of L_2,L_1,L_0
are 400,800,400. All entries of these maps are the specified columns
of g, tensored with identities.

Its degree-2 homology is Kc tensor Kc, included by i tensor i. Its
degree-0 homology is Q tensor Q=D(T2), via phi tensor phi. The canonical
degree-1 homology identification is

```text
H_1(L)=(Kc tensor Q)⊕(Q tensor Kc).                 (3)
```

Explicitly, k tensor phi(n) in the first summand is represented by
(i(k) tensor n,0); phi(n) tensor k in the second is represented by
(0,n tensor i(k)). A different lift n changes the cycle by a boundary
using d_2, with the minus sign on its first component. Conversely the
map from cycles to (3) is obtained by applying 1 tensor phi to the
first component and phi tensor 1 to the second. The cycle equation
places the results in Kc tensor Q and Q tensor Kc, respectively. This
gives the exact Kunneth identification as T2-modules, not only a dimension
count.

Consequently

```text
H_2(L)=Kc tensor Kc,                         dimension 144,
H_1(L)=(Kc tensor Q)⊕(Q tensor Kc),          dimension 288,
H_0(L)=Q tensor Q,                          dimension 144.
```

The maps d_2,d_1 both have rank 256 and ker d_1 has dimension 544.
These ranks follow from the proved homology and the displayed term
dimensions; they are not results of a computational pilot.

## 4. Images under an arbitrary specified common-channel construction

Take any old source data for the common-channel operation: R,
0→Kold→V→D→0 and 0→I→U→Lold→0, with U,V projective. Use T2 as the
coefficient algebra and W2 as the selected projective family. Let
B=R semidirect ((D^vee tensor I) tensor T2),
E_Z=(U⊕V) tensor Z with the specified common action,
G=R⊕E_W2, Lambda=End_B(G), and H=Hom_B(G,-).
This paragraph defines the applicable operation; it selects no new R.
Write

```text
Jold=H(U⊕Kold),       mathcal F(Z)=H(E_Z).
```

Since W2 is T2-projective, the natural common-channel Hom decomposition
shows that mathcal F is exact. Whenever Hom_T2(W2,Z)=0, all maps from
G to E_Z have zero induced intertwiner and land in ann_M E_Z. There is
a natural identification

```text
mathcal F(Z)=H((U⊕Kold) tensor Z)=Jold tensor_k Z.    (4)
```

The last tensor refers to the underlying vector space; Lambda acts only
on Jold. Maps between such returned modules are id_Jold tensored with
their underlying coefficient linear maps.

Every module with a Kc tensor factor has zero Hom from W2. Therefore

```text
mathcal F(H_2(L))=Jold^144,
mathcal F(H_1(L))=Jold^288.                         (5)
```

Modulo projective summands these are H(Kold)^144 and H(Kold)^288.
There is no analogous zero-intertwiner assertion for H_0(L)=D(T2).

## 5. The cycle extension and its explicit splitting after H

Put B1=im d_2, Z1=ker d_1, and B0=im d_1. Applying the exact functor
mathcal F gives all four exact sequences

```text
0→Jold^144→mathcal F(L_2)→mathcal F(B1)→0,          (6)
0→mathcal F(B1)→mathcal F(Z1)→Jold^288→0,           (7)
0→mathcal F(Z1)→mathcal F(L_1)→mathcal F(B0)→0,    (8)
0→mathcal F(B0)→mathcal F(L_0)→mathcal F(DT2)→0.   (9)
```

The three mathcal F(L_i) are projective, with the multiplicities listed
in Section 2. Sequence (7) splits as a sequence of Lambda-modules by
the following actual maps. The coefficient cycle inclusions are

```text
j_left:Kc tensor N→Z1,       k tensor n↦(i(k) tensor n,0),
j_right:N tensor Kc→Z1,      n tensor k↦(0,n tensor i(k)).
```

Their composites to H_1(L) are respectively (1 tensor phi,0) and
(0,phi tensor 1). Both source modules have zero Hom from W2, so (4)
applies to them as well as to both homology summands. Choose any
k-linear section sigma:Q→N of phi. The Lambda-linear maps

```text
Jold tensor Kc tensor Q --1 tensor 1 tensor sigma→Jold tensor Kc tensor N
                         --mathcal F(j_left)→mathcal F(Z1),
Jold tensor Q tensor Kc --1 tensor sigma tensor 1→Jold tensor N tensor Kc
                         --mathcal F(j_right)→mathcal F(Z1)
```

combine to a section of (7). The linear section sigma need not be
T0-linear. It is used only after the natural identifications (4), where
the coefficient action has disappeared; the displayed maps are actual
Lambda-module maps. This does not assert that the original T2-module
cycle extension 0→B1→Z1→H_1(L)→0 splits.

Thus mathcal F(Z1) is isomorphic to
mathcal F(B1)⊕Jold^288. The remaining connecting sequence is precisely
(6): its left map is H applied to E_(i tensor i), with the explicitly
listed basis vectors of i from Section 1. It is not discarded or
claimed to split. Sequences (8),(9) attach this remaining term to the
coefficient cokernel.

Equivalently, the exact maps imply the stable syzygy identity

```text
Omega_Lambda^3 mathcal F(DT2)
  ≅ H(Kold)^144 ⊕ (Omega_Lambda H(Kold))^288
     modulo projectives.                           (10)
```

This is merely the consequence of (6)–(9): Omega mathcal F(B1) is
Jold^144 modulo projectives, while (7) splits. It gives no finite
projective-dimension assertion for H(Kold) or for a new Lambda.

## 6. Exact boundary supplied by this construction

The coefficient dual has actual projective dimension two, the fiber
Euler scalar is zero, and the lifted presentation has two nonzero
returned homology degrees. The maps and the surviving exact sequence
are now explicit. The central return extension happens to split after
the common-channel functor, for the precise reason in Section 5; an
argument about a general dual fiber of projective dimension two cannot
assume this without constructing the corresponding maps.

No further tensor powers, source examples, finite-global-dimension
claims, or generalized closure theorem are part of this note.

## Canonical implications

This is an actual coefficient input outside the projective-dimension-at-most-one hypothesis of the [general closure](2026-10-24-141353-euler-neutral-coefficient-resolutions-of-length-one-cannot-repair-singularity.md). The remaining connecting maps and old-kernel returns are explicit. No source algebra with finite resulting global dimension has been supplied; tensoring coefficients alone does not remove the source-specific functor-level recurrences already proved.
