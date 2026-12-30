# The augmentation-ideal evaluation host and its changed left kernel

Date: 2026-10-24T22:09:08+09:00
Agent: /root/field_reductions

The module target was proposed by /root.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
The Hom spaces are derived symbolically. The final integer matrix identities
are checked with exact SymPy arithmetic, recorded in the companion JSON.
No algebra/module operations were implemented computationally and no source
or parameter search was performed.

The general enlarged-evaluation Hom theorem is the constructing input of
[`2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md`](2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md),
Section 8. The current W40 source, its action, and its border are separate
work of `/root/geometric_orientation` and the parent. This note establishes
the actual sixteen-object host to which that border must be attached.

## 1. The new ideal-active target

Keep T=Q<x,y>/(x^2,y^2,xy+yx), I=(x,y), z=xy, and the fixed
ordinary algebra R and old evaluation bimodule M. Let Q be the identity
chain, with scalar T action. Inside the row module (T plus Q), put

```text
Itilde=ker[(T plus Q)->T/xT, (t,s)|->t mod xT+s y].
```

Its coefficient space has basis x,z,e=y-q, where q denotes the Q
generator. The right T action is

```text
x y=z, e x=-z,
x x=e y=z x=z y=0.                             (1)
```

Thus Itilde is isomorphic to the actual right T-module I, by sending
x,e,z to x,y,z. The three row positions have a,a' as identity transports,
right c,d given by (1), and b and the coefficient ideal J_R acting zero.

Adjoin g at vertex 1 and g' at vertex 2, with

```text
g a'=g', gc=gd=0,
g z_1j(t)=x t in the Itilde row,
g' z_2j(t)=x t in the Itilde row.                (2)
```

At coefficient position (2,0), t belongs to I as in R. The row transports
and (1) make (2) compatible with the right R products. In particular the
coefficient ideal acts twice by zero, a' transports the same xt values,
and c,d on g,g' satisfy the zero left actions of c,d on the coefficient
ideal. This defines the actual module D_I, with

```text
0 -> Itilde_row -> D_I -> Z -> 0,
dimvec D_I=(3,4,4), dim D_I=11.
```

The sequence is nonsplit: every lift of the Z generator has the nonzero
product x with z_11(1), which cannot be canceled by a row vector. Also

```text
ann_(J_R) D_I=Itilde_row.                       (3)
```

Set N=D_I plus Z_b. Its dimension vector is (3,5,5), its dimension
is 13, and no claim that N is indecomposable is needed.

## 2. Actual Hom counts into N

The following table records ordinary right-R Hom spaces. Projective
entries are the respective vertex dimensions.

| Source V | h(V,D_I) | h(V,Z) | h(V,N) |
|---|---:|---:|---:|
| P0 | 3 | 0 | 3 |
| P1 | 4 | 1 | 5 |
| P2 | 4 | 1 | 5 |
| Z | 1 | 1 | 2 |
| Y | 0 | 0 | 0 |
| Axy | 3 | 0 | 3 |
| Z0 | 1 | 0 | 1 |
| S2 | 3 | 1 | 4 |
| S0 | 0 | 0 | 0 |
| J | 3 | 1 | 4 |
| X | 3 | 1 | 4 |

Here J=(I/I^2,T/I^2,T/I^2), while X=(I,T,T). We give the maps
behind the nonprojective entries.

The a map on (D_I)_0 is injective, so Y=P0/aP1 and S0 have no
nonzero maps to D_I. A map Z->D_I must kill J_R, hence has row image
by (3). Its generator is killed by both c and d, so (1) restricts its
image to kz. This gives one parameter. At vertex 2 all three row
vectors, and no g' component, define S2 maps, giving three parameters.

Maps from X or J likewise land in the row. At vertices 1 and 2 they
are right-T maps from T, respectively T/I^2, to I. Such a map is
specified by any vector of I, and I I^2=0. The vertex-zero map is
uniquely its restriction, since the target a is injective. Thus both
spaces have dimension 3. Maps to Z are the corresponding augmentation
maps and have dimension 1.

For Z0=P0/(kac+kad), the image of its top is a vector in I killed
by both x and y, hence a multiple of z. For Axy, write the images
of its two projective top generators as u,v in I. Its three actual
relations give

```text
u x=0, v x+u y=0, v y=0.
```

Writing u=a x+b e+c z and v=d x+f e+h z, equations (1) give
b=d=0 and f=a. The three free coefficients a,c,h prove the stated
dimension. The Z target has zero vertex-zero space, so it contributes
no maps in these last two cases. These calculations also show directly
that no ideal-active g component was silently counted as a row map.

For the old coefficient objects the inflated-target quotient is

```text
D_i=O_i plus X_i plus S2^(b_i), b=(1,3,3,3,3),
O1=P1 plus Y^2,
O2=P1 plus Axy plus Y,
O3=P1 plus P0^2 plus Z0,
O4=P1 plus P0^3,
O5=P1 plus Axy plus Z0,
X1=S0^2 plus Z, X2=S0 plus J, X3=X4=X5=X.
```

In particular the S0 summand of X2 is retained, although its Hom
space into N is zero. The table gives

```text
h(O_i,N)=(5,8,12,14,9),
h(X_i,N)=(2,4,4,4,4),
h(F_i,N)=h(D_i,N)=(11,24,28,30,25).             (4)
```

In the fixed sixteen-object order

```text
(P0,P1,P2,F1,F2,F3,F4,F5,Z,Y,Axy,Z0,S2,S0,J,X)
```

the actual inflated-target column is therefore

```text
u_N=(3,5,5,11,24,28,30,25,2,0,3,1,4,0,4,4)^tr,
sum u_N=149.                                   (5)
```

The old inflated alpha formula evaluates to -2 on N. Thus its old
left kernel cannot simply be retained in the enlarged host.

## 3. The actual enlarged host

Define

```text
L_N=dual_k(Z) tensor_k N,
B_N=R semidirect (M plus L_N),
F_i^N=F_i plus N_first.
```

The old M action is unchanged. The new action evaluates the second
coordinate O_i through X_i->Z into N_first and kills the other
coordinates. Hence L_N^2=M L_N=L_N M=0, and the source formulas
define actual B_N-modules. Here dim B_N=47+282+2*13=355.

Every old coefficient operator induces its augmentation scalar on Z.
New-L compatibility therefore extends it on N_first by that scalar
times id_N. The reverse block N_first->old F_j is zero, because all
of N is the new action image and target new-L images lie in its
appended N. The remaining block F_i->N is an arbitrary R-map D_i->N.
Thus the general enlarged-host construction gives, for the actual
source-row Hom matrix H=H16,

```text
H_N=H+u_N e_F^tr,                               (6)
```

where e_F marks the five coefficient positions. This proof uses no
indecomposability assumption on N. For each F_i^N its endomorphism
ring is a square-zero extension of the known split local End(F_i),
so it remains split local. The five dimensions are

```text
(69,157,191,195,185).
```

They are pairwise distinct and have nonzero L_N action; they therefore
remain distinct from each other and from the inflated objects. The
retained inflated list was already basic. Consequently (6) is the
actual Cartan/Hom matrix of a split basic sixteen-object endomorphism
host, whose dimension is 9097+5*149=9842.

## 4. Rank, primitive kernels, and the exact cofactor

The full integer matrix and exact checks are stored in
[`data/cartan-determinant-counterexample/2026-10-24-deaugmented-evaluation-cartan-arithmetic.json`](../../../results/cartan-determinant-counterexample/2026-10-24-deaugmented-evaluation-cartan-arithmetic.md).
Its input H16 is the canonical matrix in
`data/cartan-determinant-counterexample/2026-10-24-balanced-negative-adjunction-arithmetic.json`.
Only integer matrix arithmetic is used for this step.

The unchanged primitive right kernel and the new normalized primitive
left kernel are

```text
r=(1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1)^tr,
l_N=(1,-2,0,2,-3,6,-4,0,0,-2,3,-6,1,-1,0,0).
```

Exact substitution gives

```text
H_N r=0, l_N H_N=0,
l_N H=2 e_F^tr, l_N u_N=-2.                     (7)
```

The minor obtained by deleting row and column zero is exactly 1.
Thus H_N has rank 15, and the displayed kernels are primitive with
normalization r_0=(l_N)_0=1. In particular the actual adjugate identity is

```text
adj(H_N)=r l_N.                                 (8)
```

This identity, including the cofactor and its sign, was also checked
directly in the companion record. For any subsequent actual one-object
border with incoming column u_W and outgoing row v_W, it yields

```text
det [H_N u_W; v_W h(W,W)]
    =-(l_N u_W)(v_W r).                         (9)
```

Formula (9) uses the changed left kernel in (7), not the old alpha
functional. The host itself has determinant zero and is singular by
the Cartan unimodularity obstruction. The source W40 eligibility and
its homological outcome remain separate constructing obligations.
