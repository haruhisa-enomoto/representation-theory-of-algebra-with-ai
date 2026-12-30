# Retained projective evaluation targets and the exact extension boundary

Date: 2026-10-24T23:26:20+09:00
Agent: /root/field_reductions

The projective evaluation target and pullback-splitting problem were proposed by /root. The nonzero P2 exception is the constructing result of this note.
Status: `proved/agent`; not independently audited or owner-checked.
The host statement uses the fixed source over Q. The module extension
calculation works over any field for the same exterior-algebra source.
The proof is symbolic; the two displayed host columns are exact integer
substitutions in the existing H16 matrix, not module computations.

The parent proposed both the projective evaluation target and the
pullback-splitting question. The latter has a genuine P2 exception:
the correct result is proved below, not the proposed assertion for
all projective targets. The subsequent W38 action is separate
constructing work of `/root/geometric_orientation` in
[`2026-10-24-232620-a-projective-p2-target-supports-a-nonsplit-negative-unit-source.md`](2026-10-24-232620-a-projective-p2-target-supports-a-nonsplit-negative-unit-source.md).

## 1. The actual host for retained projective targets

Let H=H16 be the actual source-row Hom matrix of the fixed balanced
sixteen-object list, ordered

```text
(P0,P1,P2,F1,F2,F3,F4,F5,Z,Y,Axy,Z0,S2,S0,J,X).
```

Let f be the column marking the five F positions. Choose any finite
module

```text
N=P0^a plus P1^b plus P2^c plus Z^d,
v=a e_P0+b e_P1+c e_P2+d e_Z.
```

Then its actual incoming Hom column is u_N=Hv, by additivity of Hom.
Form B_N=R semidirect(M plus dual(Z) tensor N) and F_i^N=F_i plus
N_first, with the specified Z evaluation from its second coordinate.
The general actual Hom construction in
[`2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md`](2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md)
gives

```text
H_N=H+u_N f^tr=H(I+v f^tr).                    (1)
```

Since v is supported on retained inflated objects, f^tr v=0. Hence
U=I+v f^tr is an actual integral unipotent matrix with inverse
I-v f^tr and determinant one. This proves rank preservation without
assuming that an arbitrary new target has old alpha zero.

The old host has rank 15 and exact adjugate r l, with cofactor 1, where

```text
r=(1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1)^tr,
l=(1,0,0,-2,3,-6,4,0,4,0,-3,6,-1,1,-6,4).
```

Its right nullvector has f^tr r=0. Consequently

```text
adj(H_N)=U^(-1)adj(H)=r l.                     (2)
```

Both primitive kernels, their normalization, and the cofactor remain
unchanged. In particular the incoming pairing for a subsequent source
is the original l, rather than the changed kernels used in the two
nonprojective-target stages.

This is an actual basic host. The appended-block endomorphism kernel
of each F_i^N is square-zero, and its quotient is the established split
local End(F_i). Thus each enlarged object remains split indecomposable.
Their dimensions all increase by the same dim N, preserving their
pairwise distinction. Their old M action separates them from the
retained inflated objects. No indecomposability of N is required.

Two specific columns used by the parent's constructions are

```text
N=P0 plus Z:
u_N=(5,7,9,16,35,44,48,37,2,0,3,1,7,0,4,5)^tr,
sum u_N=223, dim End(host)=9097+5*223=10212;

N=P2 plus Z:
u_N=(3,5,6,12,27,32,34,29,2,0,3,1,5,0,4,5)^tr,
sum u_N=168, dim End(host)=9097+5*168=9937.       (3)
```

They are simply col_H(P0)+col_H(Z) and col_H(P2)+col_H(Z), respectively.
The fixed canonical H16 input is
`data/cartan-determinant-counterexample/2026-10-24-balanced-negative-adjunction-arithmetic.json`.
Only exact matrix addition and summation were used for (3).

## 2. The source extension and the projective corners

Write T=k<x,y>/(x^2,y^2,xy+yx), I=(x,y), z=xy. Put

```text
J1=(T,T,T), Irow=(I,I,I), Q=(k,k,k),
0 -> Irow -> J1 --sigma-> Q -> 0.               (4)
```

The maps a,a' are identities, c,d act by right x,y, and the row
modules are annihilated by the coefficient ideal J_R. The quotient
sigma is augmentation in all three rows.

For P0 and P1 the coefficient rows at all three vertices are T.
Their coefficient-ideal annihilators have, in addition, terminal
directed simple vectors ac,ad or c,d. An Irow or J1 map cannot use
those terminal vectors: a' is onto in the source, so the terminal
image is the a' transport of its vertex-1 row image. It follows that

```text
Hom_R(Irow,Pj)=Hom_T(I,T),
Hom_R(J1,Pj)=Hom_T(T,T), j=0,1.                 (5)
```

For P2 the coefficient rows are (I,T,T). Its projective top is not
annihilated by J_R. Compatibility with the a identity in the source
forces the common coefficient image to lie in I, even in rows 1 and 2.
Thus instead

```text
Hom_R(Irow,P2)=Hom_T(I,I),
Hom_R(J1,P2)=Hom_T(T,I).                        (6)
```

The distinction between (5) and (6) is essential. Injectivity of the
regular T-module alone does not supply an extension with image in I.

## 3. The exact restriction cokernel

Every right-T map f:I->T has image in I. In fact the equations
f(x)x=0 and f(y)y=0, together with f(x)y=-f(y)x, give exactly

```text
f(x)=lambda x+c z,
f(y)=lambda y+d z,
f(z)=lambda z.                                 (7)
```

Conversely these formulas define every such map, and the same formulas
describe Hom_T(I,I). Multiplication on the left by
t=lambda+d x-c y+e z extends (7) from I to T. Therefore the restriction
maps in (5) are onto, with no literature assumption needed.

For (6), an extension T->I must have t in I. Its restriction is then
exactly the subspace lambda=0 in (7). Consequently

```text
coker[Hom_R(J1,P0)->Hom_R(Irow,P0)]=0,
coker[Hom_R(J1,P1)->Hom_R(Irow,P1)]=0,
coker[Hom_R(J1,P2)->Hom_R(Irow,P2)]=k,           (8)
```

with the last class represented by the coefficient inclusion
Irow->P2. Also Hom_R(Irow,Z)=0: its vertex-zero map is zero, and
the identity a,a' maps force the other two maps to vanish.

Apply Hom_R(-,P) to (4). For
P=P0^a plus P1^b plus P2^c, exactness gives the precise statement

```text
ker[Ext_R^1(Q,P) --sigma*-> Ext_R^1(J1,P)] ~= k^c.              (9)
```

The same formula holds after adjoining any finite Z summands to the
kernel object. Hence a pullback-split extension by a sum of P0,P1
(and optionally Z) must split. For a target containing P2, this is
false, and (9) identifies the whole defect. The statement does not
claim that all extensions by projectives split, nor that every
projective-target endomorphism construction is closed.

## 4. The actual nonsplit P2 extension

Let f:Irow->P2 be the coefficient inclusion: the identity onto I
at vertex 0 and the inclusions I->T at vertices 1,2. Define its
ordinary pushout

```text
Hhat=(P2 plus J1)/{(f(i),-i):i in Irow}.          (10)
```

It gives an exact sequence

```text
0 -> P2 -> Hhat -> Q -> 0,
dimvec Hhat=(4,5,6), dim Hhat=15.               (11)
```

This extension is nonsplit by (8): the identity restriction in (7)
has lambda=1 and cannot extend to a map J1->P2. Its pullback along
sigma nevertheless splits explicitly. The section of that pullback
sends j in J1 to ([0,j],j). Thus the P2 exception is an actual module
construction, not just a nonzero abstract Ext dimension.

Here are complete convenient coordinates for its source use. Let
h_j(t) denote the image of the J1 row. Let u1,u2 denote the coefficient
units from P2 in rows 1 and 2, and let e2 denote its projective top.
Then the vector spaces are

```text
vertex0: h0(T);
vertex1: h1(T) plus k u1;
vertex2: h2(T) plus k u2 plus k e2.              (12)
```

The P2 coefficient t at rows 1,2 embeds as
epsilon(t)u_j+h_j(t-epsilon(t)); its I row at vertex 0 embeds as
h0(I). The new h row is the full ordinary J1. The remaining maps are

```text
u1 a'=u2, u1 c=h2(x), u1 d=h2(y),
u1 J_R=u2 J_R=0,
e2 z_20(i)=h0(i),
e2 z_21(t)=epsilon(t)u1+h1(t-epsilon(t)),
e2 z_22(t)=epsilon(t)u2+h2(t-epsilon(t)).         (13)
```

These are inherited from the actual pushout. They also exhibit

```text
w1=u1-h1(1), w2=u2-h2(1),
Z_w=span{w1,w2},
ann_(J_R)Hhat=J1 plus Z_w.                     (14)
```

Indeed w1 a'=w2, w1 c=w1 d=0, and both coefficient-ideal actions
vanish. The only remaining basis direction, e2, has a nonzero
coefficient product. Equation (14) is an actual R-direct sum.

For another direct check of nonsplitting in (11), a section of Q
would have vertex-zero image h0(t) with epsilon(t)=1. Its c,d
equations would force tx=ty=0, hence t in kz, a contradiction.
The quotient Hhat/P2 sends h_j(t) to epsilon(t), and kills the
displayed P2 coordinates; this specifies every inclusion and quotient
map needed for the subsequent W38 pushout.

## 5. Scope of the resulting construction input

The host for N=P2 plus Z has the unchanged exact cofactor and
primitive kernels of Section 1. The Hhat extension supplies a
nonsplit first-chain fiber even though its kernel is projective
and its pullback along J1->Q is split. It therefore defeats precisely
the proposed all-projective extension assertion. It does not prove
finite global dimension for the parent's next W38 algebra. Its action,
operator equations, and eventual resolution remain separate source
and homological obligations.
