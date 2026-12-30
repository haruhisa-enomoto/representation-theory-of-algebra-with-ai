# A proper coefficient-row coupling in P1 squared

Date: 2026-10-24T18:06:50+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module-family search is used.

The parent specified an actual coupled submodule K of the two coefficient
rows in P1 squared. Its embedding and source quotient are the separate
construction of `/root/field_reductions`. This note derives its actual Hom
spaces, extends the quotient-source compiler to P1^m, and constructs a
basic nine-object endomorphism algebra of dimension 11550 and Cartan
determinant -1. The subsequent approximation and recurrence proof belongs
to `/root/graded_realization`; no finite-global-dimension inference is
made here.

The fixed exterior R,S,U',K' and the five coefficient objects are the
constructing inputs in the three notes
[2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md](2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md),
[2026-10-24-172237-exterior-coefficient-quotients-and-faithful-evaluation-images.md](2026-10-24-172237-exterior-coefficient-quotients-and-faithful-evaluation-images.md),
and [2026-10-24-172237-the-exterior-hom-matrix-and-a-regular-quotient-cartan-divisor.md](2026-10-24-172237-the-exterior-hom-matrix-and-a-regular-quotient-cartan-divisor.md).
The original image-Z border is from
[2026-10-24-172237-the-exterior-image-adjunction-restores-negative-unimodularity.md](2026-10-24-172237-the-exterior-image-adjunction-restores-negative-unimodularity.md).
The single-projective quotient-source theorem is
[2026-10-24-180650-evaluation-through-an-actual-quotient-of-p1.md](2026-10-24-180650-evaluation-through-an-actual-quotient-of-p1.md).
These inputs are used with provenance, without independent audit.

## 1. The actual coupled kernel

Work with right modules over R=R_(T,y), where

```text
k=Q,  T=k<x,y>/(x^2,y^2,xy+yx),  z=xy.
```

Write J1=(T,T,T) for the coefficient row in P1. Regard K as a submodule
of J1 direct_sum J1 inside P1 squared. At vertices 0 and 1 put

```text
L=span{xi,v},    xi=(z,0),   v=(x,y),
```

and at vertex 2 put span{xi,eta,v}, where eta=(0,z). The arrows a,a'
act respectively as the identity L->L and the inclusion into the
three-dimensional vertex-2 space. The other nonzero arrow actions are

```text
c(v)=-eta,   d(v)=xi.
```

Both c,d kill xi, b is zero, and the coefficient ideal of R acts by
zero. These are exactly the restrictions of the coefficient-row action:
right multiplication by x takes (x,y) to (0,-z), while right multiplication
by y takes it to (z,0). Thus this is an actual submodule, with

```text
dimvec K=(2,2,3),   dim K=7.
```

The largest right-T submodule contained in L is kxi. Indeed v x=-eta
does not belong to L, so any vector of L whose right-T span remains in L
has zero v coefficient. Conversely xi is annihilated by rad T.

There is no S2 direct summand of K. Its entire vertex-2 space is generated
by images of arrows: a' supplies xi,v and c supplies eta. A projection
onto a direct S2 summand would kill these images and hence vanish at
vertex 2. This observation concerns direct summands only and does not
exclude an S2 summand in a subsequent kernel.

## 2. Exact Hom maps from X_i and Z

Retain the five coefficient quotients Z_i=S/J^i for 1<=i<=4, together
with Z_5=T. Their dimensions are n=(1,3,7,9,4), and the fixed source
quotients are X_i=Z_i tensor_S X, X=rad P2. At vertices 1 and 2 the
module X_i has the same cyclic T-quotient, and a' is the identity.

For a map X_i->K, the vertex-2 map is therefore the inclusion of its
vertex-1 map. Its image must remain inside L under right multiplication
by x,y, so it lies in the core kxi just identified. The map from the
cyclic T-quotient to kxi is a scalar multiple of augmentation. The
vertex-0 map must be zero: a is injective on K and the augmentation
vanishes on the image of the vertex-0 radical space of X_i. Consequently

```text
Hom_R(X_i,K)=k(j_xi delta_i),   dimension 1 for every i.          (1)
```

Here delta_i:X_i->Z is augmentation at vertices 1,2 and zero at vertex 0,
where Z=rad(P0/aP1). The map j_xi:Z->K sends its vertex-1 and vertex-2
basis vectors to xi in those components.

A map Z->K is determined by a vector of L killed by c,d, and that
space is exactly kxi. Hence

```text
Hom_R(Z,K)=k j_xi,   dimension 1.                  (2)
```

Equations (1),(2) describe all actual maps, not just their dimensions.
They also show that every X_i->K map factors through the already chosen
inflated image Z.

## 3. Quotient evaluation for P1^m

We first state the slight generalization used for this K. Let m>=1 and
let K be any actual right-R submodule of rad(P1^m). Put

```text
V0=P1^m,   D0=V0/K,
D=S tensor_k D0,   V=S tensor_k V0,
M_K=Hom_S(D,K'),   B_K=R semidirect M_K,
E_i=Z_i tensor_S(U' direct_sum V).
```

All coefficient source directions are evaluated into the same K'.
The faithful vector w in K' from the source-quotient note remains
injective in all five tensor images. The full rank-one functionals on
D0, evaluated into w and then into sw for s in S, therefore force one
common right-S-linear coefficient intertwiner. This is exactly the
proof in Section 2 of the single-projective quotient-source note; it
uses neither m=1 nor semisimplicity of D0.

The actual formulas are

```text
ann_(M_K) E_i=U_i direct_sum K^(n_i),
E_i/E_iM_K=X_i direct_sum P1^(m n_i),
Hom_(B_K)(E_i,E_j)
 =Hom_S(Z_i,Z_j)
  direct_sum Hom_R(X_i direct_sum P1^(m n_i),
                   U_j direct_sum K^(n_j)).        (3)
```

The coefficient intertwiner has its canonical tensor lift. Subtracting
it gives precisely the maps from the displayed quotient into the
displayed annihilator.

The zero-intertwiner ideal has fourth power zero. Every map X_i->K
has coefficient-row image after inclusion in rad(P1^m), and every
map P1->K has coefficient-row image because (rad P1)e1=J_11. Such
a map kills the coefficient rows of its source projective. On
X_i direct_sum P1^(m n_i), induced corrections thus have form

```text
[[0,B],
 [C,D]],
```

where C,D have coefficient-row image and B,D kill those rows. The
upper-left entry is zero by rho_j Hom_R(X_i,U_j)=0. Products of three
induced corrections and hence four original corrections vanish.

The quotient is End_S(direct_sum_i Z_i), so the five E_i remain split
indecomposable and pairwise nonisomorphic. Every composite from an old
P_a through E_i back to P_a is radical, because the U part factors
through X_i and the projective-source part comes from K inside its
radical. Hence none of the E_i contains an old projective summand.
The inflated Z is split indecomposable and distinct from the E_i by
its zero evaluation action. This proves basicness of the nine-object
list R direct_sum E1 direct_sum ... direct_sum E5 direct_sum Z.

## 4. The projective multiplicity cancels in the Schur matrix

Let k_a=dim K e_a, d_i=dim Hom_R(X_i,K), and e=dim Hom_R(Z,K). Define

```text
q_i=d_i-r_i(k_1-k_0),
q_Z=e-(k_1-k_0),
r=(1,3,4,4,4).
```

Use source-row Hom matrices. The old R block is

```text
H_R=[[5,4,3],[6,5,4],[8,7,5]],   det H_R=-1.
```

Writing u_j=dimvec U_j, h_ij=dim Hom_S(Z_i,Z_j), and
v_ij=dim Hom_R(X_i,U_j), formula (3) gives the exact blocks

```text
A_j=u_j+n_j(k_0,k_1,k_2)^tr,
B_i=r_i(1,1,1)+m n_i(6,5,4),
D_ij=h_ij+v_ij+n_j d_i+m n_i u_(j,1)+m n_i n_j k_1.
```

Since B_i H_R^(-1)=(-r_i,m n_i+r_i,0), old-block elimination cancels
both terms containing m. The residual is

```text
C_K,ij=h_ij+v_ij+r_i(u_(j,0)-u_(j,1))+q_i n_j.
```

Relative to the original fixed Schur matrix C, this is C+(q-r)n^tr.
Likewise Hom(E_i,Z)=1+m n_i; the m n_i cancels in its residual column,
leaving the same b=1-r. The outgoing residual row is
c+(q_Z-1)n^tr. Thus the full rank-one formula of the single-projective
note holds unchanged for arbitrary m. This cancellation uses the actual
projective source P1^m and the actual quotient K; it is not a reduction
of K to a direct sum of one-copy kernels.

## 5. The specified two-copy kernel gives a column shear

For the actual K of Section 1, m=2 and

```text
k=(2,2,3),   d=(1,1,1,1,1),   e=1,
q=(1,1,1,1,1),   q_Z=1.
```

The fixed original residual is A0=[[C,b],[c,0]], where

```text
C=[[4, 6,11,12, 5],
   [6,13,27,33,15],
   [7,16,35,44,20],
   [7,16,35,45,20],
   [7,16,34,42,20]],
b=(0,-2,-3,-3,-3)^tr,
c=(3,4,7,9,4),
det A0=1.
```

Here q-r=b. Therefore the new actual residual matrix is

```text
A_K=[[C+b n^tr,b],
     [c,       0]].
```

It is obtained from A0 by adding n_j times its last column to its
j-th coefficient column, for j=1,...,5. Its determinant is therefore
one. The actual basic Cartan determinant is

```text
det Cartan End_(B_K)(R direct_sum E1 direct_sum ... direct_sum E5
                    direct_sum Z)=-1.             (4)
```

No determinant-one assumption is used: the column shear follows from
the actual Hom spaces (1),(2).

## 6. Exact dimension and homological scope

The original single-projective-source eight-object algebra has dimension
8027. We compute the change using the actual blocks above. The old-to-new
block changes by

```text
(sum n_i)(dim K-dim rad P1)=24*(7-15)=-192.
```

The new-to-old block gains one further P1 source copy, giving
24*(6+5+4)=360. The new/new block changes by

```text
(sum_i(1-r_i))(sum_j n_j)
 +(sum_i n_i)(sum_j u_(j,1))
=(-11)*24+24*146=3240.
```

The n_i n_j terms are unchanged because m k_1=2*2=4. Thus the
eight-object dimension is 8027-192+360+3240=11435.

The actual incoming image-Z column is

```text
(0,1,1,3,7,15,19,9)^tr,
```

whose sum is 55. Its outgoing row remains

```text
(1,1,1,5,10,14,16,11),
```

whose sum is 59; its diagonal is 1. The basic nine-object algebra
therefore has dimension 11435+55+59+1=11550.

This K is a proper coupled submodule of J1 squared, and it has no direct
S2 summand. Those facts do not by themselves remove an indirect return.
The actual right approximation of K and the subsequent occurrence of
S2 in its kernel are the separate constructing proof of
`/root/graded_realization`. Equation (4) supplies the determinant and
source-basicness input for that proof, not a finite-global-dimension claim.
