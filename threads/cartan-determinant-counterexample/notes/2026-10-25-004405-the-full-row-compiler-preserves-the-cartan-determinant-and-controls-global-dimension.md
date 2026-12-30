# The ordinary full-row compiler preserves the Cartan determinant

Date: 2026-10-25T00:44:05+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Constructing attribution: `/root/geometric_orientation`.
Status: `proved/agent`, arbitrary field; not independently audited or
owner-checked. No computation or literature search is used.

The parent proposed extending the actual triangular full completion to
arbitrary augmented coefficient algebras. The ordinary cocycle source,
strict cover, and active terminal kernel are constructing inputs of
`/root/field_reductions` and `/root/graded_realization`, preserved in the source and kernel notes cited below.
The immediate proof inputs are the actual covers developed in
`2026-10-25-001427-full-row-completion-gives-an-augmentation-defect-and-an-actual-finite-resolution.md`
and `2026-10-25-001427-active-terminal-actions-still-force-a-singular-full-image-completion.md` there. The determinant
elimination, the exact induction functor, and all new general simple
resolutions in this note are constructed here.

## 1. Source and statement

Let T be a finite-dimensional augmented k-algebra with augmentation
epsilon:T->k. Put I=ker epsilon and assume x,y in I generate T as a
unital algebra. Choose u,v in T with xu=xv=0. The ordinary source R
has directed arrows a,b:0->1 and a',c,d:1->2 and square-zero coefficient
ideal J_c with all positions T except position (2,0), which is I.
The coefficient actions are

```text
left a,a': identity,    left b=L_x, left c=L_u, left d=L_v;
right a,a': identity,   right b=0,  right c=R_x, right d=R_y.
```

The cocycle values are bc=z02(1), bd=z02(y). The identities xu=xv=0
make the directed base relations act by zero on the bimodule, so this
is the actual associative source construction. Its dimension is
9 dim(T)+11, and its three projectives P0,P1,P2 are split
indecomposable. Its source-Hom matrix is

```text
A = [[d+1,d,d-1],
     [d+2,d+1,d],
     [d+4,d+3,d+1]],       d=dim T.                         (1)
```

Use right R-modules

```text
X=rad P2=(I,T,T),       J1=(T,T,T),       R0=rad P0,
G=R direct_sum X direct_sum J1,       Gamma=End_R(G).
```

The coefficients give actual left T actions on X,J1. Their endomorphism
rings are T, Hom_R(X,J1)=T, and Hom_R(J1,X)=I, with composition given
by multiplication of the parameters. No evaluation bimodule or E_Z is
present in this compiler.

**Theorem.** If T has q isomorphism classes of simple modules, a basic
algebra Morita equivalent to Gamma has q+4 simples. With the ordinary
composition-multiplicity convention for Cartan matrices,

```text
det C(Gamma)=det C(T),
gldim Gamma=max{4,gldim T},                                  (2)
```

where infinity is allowed. The statements do not require T to be basic
or split, or I to be nilpotent or projective. The augmentation simple
itself has residue field k.

## 2. The actual basic generator and its Hom matrix

Choose one primitive idempotent e_i for each simple type of T, with f
the augmentation idempotent. Thus epsilon(f)=1 and epsilon(e_i)=0
for i different from f. Write

```text
T_T isomorphic to direct_sum_i (e_iT)^{n_i},     n_f=1,
J_i=(e_iT,e_iT,e_iT),
X_f=(fI,fT,fT).
```

For every nonaugmentation e_i, e_iI=e_iT, so its X summand is exactly
J_i. Thus a basic generator is

```text
P0 + P1 + P2 + (direct_sum_i J_i) + X_f.                     (3)
```

The J_i are pairwise nonisomorphic indecomposables with endomorphism
rings e_iTe_i. The X_f endomorphism ring is fTf, whose residue is k.
It differs from J_f at vertex zero by one dimension. It is not isomorphic
to any other J_i: a hypothetical inverse through the full row would make
the identity augmentation factor through I. None of these coefficient
modules is isomorphic to a P_j, because they are annihilated by J_c and
the P_j are not. This proves the count q+4 and handles actual summands
before taking a determinant.

Set

```text
H_ij=dim_k e_j T e_i,
n=(n_i),       p^tr=n^tr H,       q=H n,       d=n^tr H n.
```

Here p_i=dim e_iT and q_i=dim T e_i. These letters p,q denote
dimension vectors in this section only. Let e_f be the augmentation
coordinate vector. The source-Hom matrix of (3) is

```text
        [ A                    1_3 p^tr       (p_f-1,p_f,p_f)^tr ]
H_G =   [ q 1_3^tr-e_f e_3^tr   H              H e_f-e_f        ]
        [ q_f 1_3^tr           e_f^tr H        H_ff              ]. (4)
```

These blocks come from actual maps. Evaluation at the old vertices gives
the first three rows into J_i and X_f. A map from J_i to P0 or P1 is a
coefficient-row map with parameter in T e_i. Into P2 its parameter must
lie in I e_i, losing one dimension exactly when i=f. A map from X_f
to any old P_j has parameter in T f: its vertex-zero restriction already
lands in I, so there is no further loss for P2. Between row modules,
right multiplication by x,y imposes precisely T-linearity, giving H.
Landing from J_i into X_f imposes fI e_i and loses the augmentation
dimension; maps X_f->J_i impose no extra condition.

For completeness, coefficient-valuedness into the old projectives does
not depend on u,v. The source has a' onto and is J_c-annihilated. A
directed vertex-one combination lambda a+mu b would have coefficient
action (lambda 1+mu x)t; augmentation first forces lambda=0, and then
mu=0 if x is nonzero. If x=0, the equation for c instead forces mu=0
because bc=z02(1). Surjectivity of a' excludes terminal directed
images. This also proves all coefficient-image assertions used below.

## 3. Determinant elimination with no inverse

Replace the final row in (4) by row(X_f)-row(J_f), and the final
column by col(X_f)-col(J_f). The new final row is

```text
(0,0,1 | 0,...,0 | 1),
```

and the remaining entries of the final column are -1 at P0 and J_f,
and zero elsewhere. Add that row to the P0 and J_f rows, then eliminate
its old-P2 entry by a column operation. The last diagonal pivot is 1.
The remaining matrix is

```text
[ A'       1_3 p^tr ]
[ q 1_3^tr H        ],
A'=A+E_(1,3).
```

Subtract the weighted sum sum_i n_i row(J_i) from each of the three
old rows. The upper-right block becomes zero and the upper-left block is

```text
A'-d 1_3 1_3^tr = [[1,0,0],[2,1,0],[4,3,1]].                (5)
```

Every operation has determinant one. Hence det H_G=det H, without
assuming either matrix invertible.

If delta_i is the k-dimension of the residue division ring of e_iTe_i,
the dimension-Hom matrix H is obtained from the ordinary Cartan matrix
of a basic algebra Morita equivalent to T by multiplying row i by
delta_i. The same factors occur for the J_i rows in H_G; the three
old rows and X_f have residue field k. Cancelling their identical
product gives the first equality in (2), including the nonsplit case.

## 4. An exact induction functor preserving projective dimensions

For a right T-module L, define the ordinary coefficient-row module

```text
J_L=(L,L,L),       a=a'=identity, c=right x, d=right y,
b=J_c=0.
```

Temporarily use the original possibly nonbasic G=R+X+J1, and let e
be its idempotent projecting onto J1. Its corner is eGamma e=T, and

```text
eGamma=Hom_R(G,J1) isomorphic to T^5 as a left T-module.     (6)
```

There is one T summand for each old P_i, one for X, and one for J1.
The canonical composition map gives a natural isomorphism

```text
Hom_R(G,J_L) isomorphic to L tensor_T eGamma.                (7)
```

Indeed every component is L, and the identifications are given by
the actual coefficient maps. Thus this functor is exact and sends
T-projectives to Gamma-projectives. Restriction to e recovers L.
Adjunction on an induced projective resolution gives

```text
Ext_Gamma^n(H(J_L),H(J_L')) isomorphic to Ext_T^n(L,L')
for every n>=0,
pd_Gamma H(J_L)=pd_T L.                                    (8)
```

The equality of projective dimensions follows from the induced
resolution for the upper bound and the displayed Ext groups for the
lower bound. In particular gldim Gamma>=gldim T, including infinity.
This argument uses right modules throughout and needs no change of
global-dimension convention.

## 5. Uniform resolutions at the old vertices

Write H=Hom_R(G,-); the following statements pass unchanged to a
basicization. The cover P2->S2 is H-surjective because all retained
coefficient modules have a' onto. Its kernel is X, already retained,
so pd H(S2)=1. This is the old-P2 vertex simple.

Let K0=ker[(a,b):P1²->R0]. Its actual coefficient row is
j |-> (-xj,j); the two remaining terminal vectors are

```text
c0=(-z12(1),c),       d0=(-z12(y),d),
c0 z2j(t)=image_J1(ut),       d0 z2j(t)=image_J1(vt).
```

Thus 0->J1->K0->S2²->0 is exact, usually nonsplit. The actual map

```text
P2²+J1 -> K0
```

sends the P2 generators to c0,d0 and includes J1. Its kernel is
X², with the necessary J1 graph corrections determined by u,v.
It is full: maps from retained coefficient modules to S2 vanish,
so their maps into K0 factor through J1; old projective maps lift.
Consequently pd H(K0)<=1. The full map P1²->R0 then gives
pd H(R0)<=2, and pd of the old-P0 vertex simple is at most three.

For rad P1, use the actual cover

```text
P2_a' + P2_c + P2_d + J1 -> rad P1.                         (9)
```

Its kernel is X³. In a kernel vector all three P2 top coefficients
vanish because a',c,d are independent modulo the coefficient row;
the J1 coordinate is then uniquely the negative of their coefficient
images. This is an R-linear graph on X³, including the active u,v
maps. Every map from X or J1 into rad P1 is coefficient-valued by
Section2, so it factors through the J1 term. Thus (9) is full and
pd H(rad P1)<=1. The old-P1 vertex simple has pd at most two.

All modules supported only at the three old vertices therefore have
projective dimension at most three, by a composition series.

## 6. The X_f vertex and the nonaugmentation row vertices

Assume now gldim T=d_T<infinity. The actual submodule
J_(fI)=(fI,fI,fI) of X_f has quotient Z_epsilon=(0,k,k).
The map

```text
P1+J_(fI) -> X_f,
e1 |-> f,       J_(fI) included,                            (10)
```

is onto. Its image after H is exactly the radical of H(X_f).
Old projective maps lift because (10) is onto. Maps J_i->X_f have
parameters in fI e_i, and radical endomorphisms of X_f have parameters
in fIf, so they factor through J_(fI). Its scalar identity is the
one missing map. Hence its H-cokernel is the X_f vertex simple s_x.

The ordinary kernel of (10) is the graph on
K_Z=ker(P1->Z_epsilon)=J1+kc+kd. Its coefficient action on c,d
is u,v. Thus it is actually isomorphic to K0 above by sending its
coefficient row to the coefficient graph and c,d to c0,d0. We obtain

```text
0 -> H(K_Z) -> H(P1)+H(J_(fI)) -> H(X_f) -> s_x -> 0.
```

Here pd H(K_Z)<=1. Since fI is the kernel of fT->k_epsilon,
pd_T(fI)<=max(d_T-1,0); (8) now gives

```text
pd_Gamma s_x <= max(d_T,3).                                (11)
```

For any nonaugmentation simple right T-module L, consider H(J_L).
Its trace from the old R-projectives has precisely its old-vertex
components and zero row/X_f components. To verify the latter claim,
every map from a retained coefficient module into an old projective
is coefficient-valued, and every map from that projective into J_L
kills its coefficient row. At an old component, the identity of the
old projective shows that the trace fills the component. Call this
trace V. Thus pd V<=3 by Section5.

The quotient H(J_L)/V has the row components of the simple T-module
L. Its X_f component is Lf=0 because L is not the augmentation simple.
It is therefore the corresponding row-vertex simple s_L of Gamma.
By (8) and the exact sequence with kernel V,

```text
pd_Gamma s_L <= max(d_T,4).                                (12)
```

This argument treats all row vertices at once and does not enumerate
coefficient modules.

## 7. The augmentation row gives the sharp lower bound four

There remains the row vertex J_f. Its simple D is the cokernel of

```text
P0+X_f -> J_f,
e0 |-> f,       X_f included.                              (13)
```

All nonisomorphisms from the retained sources lift: row parameters of
zero augmentation land in X_f, maps from X_f factor through the
inclusion, and at old vertex zero the missing scalar f is supplied by
P0. The ordinary kernel of (13) is the graph on R0. This gives a
full projective prefix after H. Splicing the full covers in Section5
yields

```text
0 -> H(X)^2
  -> H(P2)^2+H(J1)
  -> H(P1)^2
  -> H(P0)+H(X_f)
  -> H(J_f)
  -> D -> 0.                                               (14)
```

It follows that pd D<=4. To see that the bound is exact even with
active u,v, apply Hom_Gamma(-,s_x). The projective term in degree
three, H(P2)^2+H(J1), has zero maps to s_x. The degree-four term
H(X)^2 has two copies of the augmentation summand X_f and gives k².
There is no degree-five term. Therefore

```text
Ext_Gamma^4(D,s_x)=k²,       pd_Gamma D=4.                   (15)
```

No minimality or splitting of the active terminal extension is
required for this calculation.

Combining the old-vertex bounds, (11),(12),(14), and the lower bounds
from (8),(15) proves

```text
gldim Gamma=max(4,gldim T).
```

The proof includes both directions of finiteness, rather than an
inference from the Cartan determinant.

## 8. Construction value and the sign boundary

This is a finite-resolution stage: it embeds the coefficient module
category by the exact projective-dimension-preserving functor (7),
adds four basic vertices, and fixes the ordinary global dimension
at max(4,gldim T). The terminal coefficient actions u,v can change
the source's extensions but do not change either identity (2).

Consequently this compiler alone is equivalent-strength for the
Cartan determinant counterexample problem. Its output has finite
global dimension and determinant -1 exactly when its input T has
finite global dimension and determinant -1. It cannot supply the
first sign change by varying the retained full rows, primitive
decomposition, or terminal u,v within the theorem.

A subsequent construction may use the finite-resolution output as
a new coefficient algebra. To change the sign, that subsequent
operation must have a genuinely nontrivial determinant multiplier
or Schur correction; it must also carry its own finite-resolution
argument. Merely omitting a row loses the covers proved above,
and merely changing u,v preserves the determinant. The theorem
does not assert that an arbitrary row deletion or auxiliary module
adjunction retains finite global dimension.

## Canonical implications

This supplies the stated stage or boundary in the encoded balanced
construction. The eleven-simple outputs have determinant minus one. The original
nilpotent-action version is now excluded by a new-vertex loop; the
idempotent-action repair has open global dimension. Finite global dimension of a coefficient
input is not finite global dimension of that output. Symbolic arguments
remain proved/agent, unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `89313ec057f34c66764f85abf1fb16b640ae240ba3115848be4986505f18fe71` before date, link, and
record normalization.
