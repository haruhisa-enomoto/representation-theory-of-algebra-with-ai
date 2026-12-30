# The first Euler-neutral composite retains an old simple

Date: 2026-10-24T13:58:54+09:00
Agent: /root/graded_realization (constructing agent); /root (recording)

Status: proved/agent over every field; constructing argument, not independently
audited or owner-checked. No new computation is used.

## 1. Inputs and conventions

All modules below are right modules. Products of arrows are written in traversal
order. This construction uses the host and its multiplication from
[`TWO-CHANNEL-KERNEL.md`](2026-10-24-131721-two-channel-kernel-and-explicit-surviving-cycle.md), the common-channel
Hom decomposition from
[`common-channel-intertwiners-and-coefficient-obstructions.md`](2026-10-24-133042-common-channel-intertwiners-and-coefficient-kernels.md),
and the explicit coefficient pair from
[`balanced-fiber/RESULT.md`](2026-10-24-135114-euler-neutral-coefficients-and-the-ninefold-kernel-return.md). Those are constructing
inputs; this note constructs the composite and its old-simple maps.

Write A0=k[epsilon]/(epsilon^3). The host R has vertices 0,1,2, arrows
a,b:0→1 and a',c,d:1→2, and a square-zero ideal J with coefficient A0 in
every Peirce position except J20=epsilon A0. Left a,a' and right a,a'
transport coefficients identically; left b multiplies by epsilon, right b is
zero, left c,d are zero, and right c,d multiply by epsilon,epsilon^2.
The deformed products are bc=bd=z02(1). All products of two J-elements vanish.
Here zij(r) denotes coefficient r in Jij.

Put v=z20(epsilon), P_i=e_iR, V=P1, D=S1, K=rad P1,
L=vR, U=P0, and I=ker(v:P0→L). Then

```text
dimvec L=(1,1,2),   dimvec K=(3,3,6),
I=span_k{b,ad,ba'} direct-sum J0,*.
```

In particular ac is not in I: v(ac)=z22(epsilon^2) is nonzero.
The right projective dimension vectors are the rows of

```text
C_R=[[4,5,7],[3,4,6],[2,3,4]],   det C_R=-1.
```

For the coefficient pair use Greek arrow names to distinguish its quiver:
T has 0 --alpha,beta,gamma→1 --p→*, isolated vertex 2, and relations
beta p=gamma p=0. Set W_i=e_iT for i=0,1,2 and W=W0⊕W1⊕W2.
The dimensions are w=(5,2,1), and End_T(W)=C is the three-Kronecker algebra
times k. Its source-row Hom matrix is

```text
C_W=[[1,0,0],[3,1,0],[0,0,1]],
w^T C_W^(-1)w=0.
```

Define the R-bimodule M=(D^vee tensor_k I) tensor_k T and B=R semidirect M,
with M square-zero. For a right T-module Z, set E_Z=(U⊕V) tensor_k Z and

```text
((u,v0) tensor z)(eta tensor i tensor t)
       = eta(f(v0)) (i,0) tensor zt,
```

where f:P1→S1 is the cover. Put G=R⊕E_W and Lambda=End_B(G), with
H=Hom_B(G,-) valued in right Lambda-modules. Thus E_Z M=I tensor Z and
ann_M E_Z=(U⊕K) tensor Z.

## 2. Basicness and the negative Cartan matrix

The input source maps give Hom_R(L,P_i)=k^2 for each i. They have images
in J. Every map L→K factors through a':P2→P1, so
stableHom_R(L,K)=0. The common-channel quotient therefore is

```text
Hom_B(E_Z,E_Y)/[R] = Hom_T(Z,Y),
```

where [R] denotes maps factoring through inflated R-projectives.

No old P_i is a direct summand of any E_Z. Indeed a map P_i→E_Z lands in
(U⊕K) tensor Z. In a composite P_i→E_Z→P_i, its U-part factors through
U→L→P_i, and its V-part factors through K→V→P_i. Each is radical in
the old projective category: at the matching vertex the first factors through
a proper quotient of P0 and the second through the proper submodule K of P1;
at other vertices they factor through a nonisomorphic indecomposable
projective. Their sum cannot be the identity.

It follows that the ideal [R] in End(E_Wi) is radical. Its quotient is
End_T(W_i)=k, so each E_Wi is indecomposable with residue field k. The same
quotient distinguishes the three new summands. Hence G has exactly six
pairwise nonisomorphic indecomposable summands, all split, and Lambda is basic.

In the order P0,P1,P2,E_W0,E_W1,E_W2, its source-row Hom matrix (equivalently
the simple-row/right-projective-column Cartan matrix) is

```text
[[ 4, 3, 2,  35, 14,  7],
 [ 5, 4, 3,  40, 16,  8],
 [ 7, 6, 4,  65, 26, 13],
 [35,30,25, 301,120, 60],
 [14,12,10, 123, 49, 24],
 [ 7, 6, 5,  60, 24, 13]].
```

Its block form is [H,cw^T;wr,C_W+12ww^T], where
H=C_R^T, c=(7,8,13)^T and r=(7,6,5). Since H^(-1)c=(1,3,-3)^T,
the Schur correction is 12-rH^(-1)c=2. The determinant is consequently
det(H) det(C_W+2ww^T)=-1. The dimension is 1180. These sizes are
consequences of the specified construction, not computational search bounds.

## 3. The coefficient cover used by the old-simple maps

Let N=W0^5⊕W2. Label the W0 copies by 0,alpha,beta,gamma,m and take
lambda:N→k to be the sum of the corresponding coordinate functionals dual to
e0,alpha,beta,gamma,alpha p, together with the identity on W2.
Then for Z in add(W) the map

```text
Hom_T(Z,N) → D(Z),       g ↦ lambda g
```

is surjective. On W0 this uses the five identity maps to the five slots;
on W1 the alpha,beta,gamma maps and the alpha p coordinate span its two
dual coordinates; on W2 it is the identity. This is also the projective
C-cover of DW in the frozen balanced-fiber calculation.

Write l=id_U tensor lambda:U tensor N→U. Every old projective source
map to an inflated module can be treated with an ordinary R-projective
cover. The maps below supply the additional L-parts from E_W.

## 4. The old simples at vertices 0 and 1

Write S_i^old for the simple top of H(P_i). For i=0,2 every map E_W→P_i
lands in rad P_i. Hence rad H(P_i)=H(rad P_i). Also H(S2)=S_2^old,
since Hom_R(L,S2)=Hom_R(P1,S2)=0.

The map (a,b):P1^2→rad P0 is a right add(G)-approximation: every map
L→rad P0 factors through a:P1→P0, and V=P1 is projective. Its kernel
is S2^2⊕J1,*. To see the kernel directly, write its pair as (x,y).
The Gamma-parts force x_Gamma=0 and y_Gamma in span{c,d}; then
x_J=-epsilon y_J-(y_c+y_d)z12(1). Projection onto y identifies the
kernel with cR⊕dR⊕J1,*; both cR and dR are S2. Thus

```text
0 → H(S2)^2⊕H(J1,*) → H(P1)^2 → H(P0) → S_0^old → 0.
```

At vertex 1 define Phi:E_N→P1 by Phi((u,v0) tensor n)=lambda(n)v0.
Its H-image is rad H(P1). The scalar top of an E_W→P1 map is supplied
by the coefficient cover above; the remaining maps land in K and lift to
K tensor N using a vector n with lambda(n)=1. Old radical maps also land
in K and lift in this way. Conversely no identity P1 lifts, because every
map P1→E_N lands in (U⊕K) tensor N. Therefore, with Z1=ker Phi,

```text
0 → H(Z1) → H(E_N) → H(P1) → S_1^old → 0.
```

As an R-module Z1=(U tensor N)⊕(V tensor ker lambda); its B-action is the
restriction of that on E_N. This description retains that action and does
not assert a direct-sum decomposition into inflated B-modules.

## 5. The actual coefficient interaction at the old simple 2

Put X=rad P2=J2,* and u=z21(1). The map

```text
rho:Q=P0⊕P0⊕P1 → X,      rho(x,y,z)=vx+epsilon v y+uz
```

is its R-projective cover. Here epsilon v means z20(epsilon^2).
The two maps L→X send v to v and epsilon v. No nonzero such map factors
through an old projective: Hom(L,P_i) lands in J and every P_i→X has
J-valued image, so the composite is zero. These two maps span Hom(L,X).

Define a B-map

```text
q:Q⊕E_N⊕E_N → X,
q((x,y,z),e1,e2)=vx+epsilon v y+uz+v l(e1_U)+epsilon v l(e2_U).
```

This is a right add(G)-approximation. The old source maps lift through rho.
For an E_Z source, its V-part lifts through rho because V is projective,
and its U-part is a linear combination of the two L-maps with coefficients
in D(Z), supplied by Hom_T(Z,N)→D(Z). The map is B-linear since vI=0.
For Z=ker q, it gives the exact projective-resolution prefix

```text
0 → H(Z) → H(Q⊕E_N^2) → H(P2) → S_2^old → 0.       (1)
```

Here is the coupling in coordinates. There is an R-module isomorphism

```text
Z ≅ ker(rho) ⊕ E_N ⊕ E_N,
((x,y,z),e1,e2) ↦ ((x+l(e1_U),y+l(e2_U),z),e1,e2).
```

Under M-action the first coordinate of this splitting enters ker(rho)
only in the two I-submodules of its P0 coordinates. Explicitly, if
e_j M has U-component t_j in I tensor N, its contribution is
(l(t_1),l(t_2),0). This is the actual coupling; these submodules are not
discarded or assumed to split off.

## 6. A split old simple survives that coupling

Inside ker(rho), put s=ac in the second P0 coordinate. It belongs to the
kernel because (epsilon v)(ac)=z22(epsilon^3)=0, and sR is S2.
The coefficient-of-ac functional on that coordinate is an R-map
ker(rho)→S2. Indeed the kernel equation at vertex 0 forces the e0
coefficients of both P0 coordinates to vanish. At vertex 1 it reads

```text
x_a epsilon + y_a epsilon^2 + z_e1 = 0,
```

so y_a=0 as well. These are the only possible coefficients whose right
radical products could produce ac in the second P0 coordinate. Products
involving J stay in J, and the two deformed products bc,bd lie in J.
Thus the functional kills ker(rho) rad R. It is a retraction of sR.

This retraction extends through the displayed R-splitting to a B-map
Z→S2: the M-contribution lies in I in that coordinate, and I has zero
ac coefficient. Concretely, on the original coordinates it is

```text
((x,y,z),e1,e2) ↦ coefficient_ac(y+l(e2_U)).
```

Its B-linear section places ac in the second P0 coordinate and sets every
other coordinate to zero. Hence S2 is an actual B-direct summand of Z,
and H(S2)=S_2^old is an actual Lambda-direct summand of H(Z).

Sequence (1) proves pd_Lambda S_2^old=infinity. If this projective dimension
were a positive finite integer, its second kernel could not contain the
same module as a direct summand. The simple is not projective: H(P2) is
indecomposable projective and its radical H(X) is nonzero. This argument
does not require the displayed resolution prefix to be minimal.

Consequently the explicit basic 1180-dimensional algebra Lambda has
determinant -1 and infinite global dimension over every field. The Euler-zero
coefficient fiber has changed the kernel maps but has not repaired this host.
The recurrence uses the coupled pullback itself, not merely the host's old
radical-bar cycle.

## 7. Relation with the new-simple branch and the next precise target

The separate constructing note
[`new-simple-kernels.md`](2026-10-24-135854-new-simple-resolutions-in-the-euler-neutral-composite.md)
derives the new-simple kernels from the same coefficient maps. It shows
that their finite projective dimension would imply finite projective
dimension of H(K), while K contains S2^2. Section 6 therefore supplies the
old-side survivor needed by that branch. Section 4 also shows that
S_0^old has infinite projective dimension.

The exact surviving vector is ac in the projective cover coordinate of
(epsilon v)R. Its absence from I=ker(P0→vR), rather than a numerical Euler
defect, permits the splitting. Adjoining (epsilon v)R to L changes this
specific kernel: its cover kills ac. That is a distinct next construction;
this note makes no assertion about its projective dimensions.

## Canonical implications

The specified composite is an actual negative basic algebra over every field, but its old vertex-2 simple has infinite projective dimension. Its failure is certified in the coupled kernel, not inferred from the source algebra. The later image adjunction is recorded separately.
