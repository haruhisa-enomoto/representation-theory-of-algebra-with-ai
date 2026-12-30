# Completing the balanced source and image quotients gives a singular Cartan matrix

Date: 2026-10-24T19:07:33+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
The Hom spaces below are derived from actual module maps. Only exact
integer matrix arithmetic is used to assemble their totals.

The parent completed the inflated source constituents Y,Axy,Z0 and then
the terminal image simple S2. This note adds, simultaneously, all remaining
indecomposable constituents of X1,X2,X: namely S0,J,X. It constructs
their Hom borders and proves that the resulting basic sixteen-object
algebra has dimension 9097 and Cartan determinant zero. Thus this specified
completion cannot have finite global dimension.

The reduced balanced modules and their exact Hom formula are the input
in [2026-10-24-190733-reduced-balanced-evaluation-the-actual-operator-category-and-basicness.md](2026-10-24-190733-reduced-balanced-evaluation-the-actual-operator-category-and-basicness.md). The
parent's corrected thirteen-object Hom matrix is proved in
[2026-10-24-190733-the-balanced-source-and-its-source-constituent-completions-have-nonunit-determinants.md](2026-10-24-190733-the-balanced-source-and-its-source-constituent-completions-have-nonunit-determinants.md) and assembled in
[balanced_source_cartan_arithmetic.py](../../../experiments/cartan-determinant-counterexample/balanced_source_cartan_arithmetic.py), from the parent's actual
presentation Hom and rank tables. Those previous tables are used as
constructing inputs, not independently audited. The compatibility
correction forced by the new X1 decomposition is stated in Section 6.

## 1. Actual image-quotient constituents

Use the ordinary right-R modules of the exterior source, with
T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T, and z=xy. The inflated modules
considered here are

```text
S0,                         dimension vector (1,0,0),
J=(I/I^2,T/I^2,T/I^2),       dimension vector (2,3,3),
X=(I,T,T),                  dimension vector (3,4,4).
```

For J and X, a is the indicated inclusion, a' is the identity, b is
zero, and c,d are right multiplication by x,y. The coefficient ideal
of R acts by zero. These are actual inflated balanced-B modules.

The actual decompositions of the image quotients are

```text
X1 isomorphic to S0^2 direct_sum Z,
X2 isomorphic to S0 direct_sum J,
X3=X4=X5=X.                                      (1)
```

The first statement follows because the a map of X1 is zero and the
remaining two one-dimensional spaces form Z. In X2, the z direction
at vertex 0 is an S0 summand: it is killed by a, and the complementary
x,y directions give the displayed J. All maps preserve the remaining
arrows since the coefficient ideal acts by zero.

An endomorphism of J is determined at vertices 1,2 by multiplication
by an element of T/I^2. The a equation uniquely determines its
vertex-0 action; there is no additional map since a is injective
on J. Consequently

```text
End_R(J)=T/I^2,
End_R(X)=T,
End_R(S0)=Q.                                     (2)
```

All three rings are local with residue Q. The three modules are split
indecomposable and pairwise nonisomorphic. They are distinct from the
previous inflated modules by dimension or simple support, and from
the reduced balanced modules because the latter have nonzero evaluation
action. Thus adding all three to the parent's basic thirteen-object
list gives a basic sixteen-object list.

## 2. Ordinary Hom spaces involving the new modules

Let Y=P0/aP1, Z0=P0/(ac,ad), and

```text
Axy=(P0_x direct_sum P0_y)/span{xac,yac+xad,yad}.
```

The old-to-new ordinary Hom dimensions are

| Source | S0 | J | X |
|---|---:|---:|---:|
| P0 | 1 | 2 | 3 |
| P1 | 0 | 3 | 4 |
| P2 | 0 | 3 | 4 |
| Z | 0 | 2 | 1 |
| Y | 1 | 0 | 0 |
| Axy | 2 | 4 | 3 |
| Z0 | 1 | 2 | 1 |
| S2 | 0 | 3 | 4 |

The projective rows are the target dimension vectors. A map Z->J or
Z->X is specified by a vertex-1 vector killed by x,y, giving dimensions
2 and 1. A map Y into J or X would have a vertex-0 image killed by a;
that map is injective in both targets, so there are no such maps.

The Axy presentation requires a pair p,q of target vertex-0 vectors
with

```text
px=0,  qx+py=0,  qy=0.                           (3)
```

In J all products of its vertex-0 radical vectors with x,y are zero,
so there are four independent choices. In X, writing
p=ax+by+cz and q=dx+ey+fz, equations (3) say b=d=0 and e=a.
This gives dimension three. The Z0 presentation requires px=py=0,
giving dimensions two for J and one for X. Finally maps from S2 are
arbitrary vertex-2 vectors, giving dimensions three and four.

All maps from S0 to old projectives, Y,Axy,Z0,Z,S2,J,X are zero.
For the projectives and the two terminal quotients, a is injective
at vertex 0; in Y the b map excludes a vertex-0 socle. There is no
vertex-0 space in Z or S2. The same injectivity holds in J and X.

The new-to-old ordinary Hom dimensions are

| Source | P0 | P1 | P2 | Z | Y | Axy | Z0 | S2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| J | 3 | 3 | 3 | 1 | 1 | 6 | 3 | 0 |
| X | 4 | 4 | 4 | 1 | 1 | 8 | 4 | 0 |

The projective and terminal-quotient targets receive coefficient-row
maps. For J the coefficient parameter belongs to ann_T(I^2)=I, of
dimension three; for X it is arbitrary in T, of dimension four.
The two copies in Axy give two such parameter spaces. Directed S2
target components do not contribute because a' is the identity on
the source. The maps to Z or Y are the unique augmentation maps,
with image in Z=rad Y; maps to S2 vanish for the same a' reason.

The mutual new block, in order S0,J,X, is

```text
[[1,0,0],
 [2,3,3],
 [3,3,4]].                                       (4)
```

The first column counts vertex-0 top functionals. The two off-diagonal
J,X spaces both have dimension three: X->J has arbitrary parameter
in T/I^2, while J->X has parameter in ann_T(I^2)=I. The diagonals
are (2).

## 3. Actual borders with the reduced balanced modules

Write F_i=U_i(first) direct_sum O_i(second), where the visible
second-buffer projectives have been removed. The ordinary modules are

```text
O1=P1 direct_sum Y^2,
O2=P1 direct_sum Axy direct_sum Y,
O3=P1 direct_sum P0^2 direct_sum Z0,
O4=P1 direct_sum P0^3,
O5=P1 direct_sum Axy direct_sum Z0.
```

Let K_i^o=ker(O_i->X_i), and b=(1,3,3,3,3). The actual balanced Hom
formula for an inflated target D is

```text
Hom_B(F_i,D)=Hom_R(O_i direct_sum X_i direct_sum S2^(b_i),D),
Hom_B(D,F_i)=Hom_R(D,U_i direct_sum K_i^o).         (5)
```

In particular the three incoming columns follow from the ordinary
maps in Section 2. The needed constituent counts are

```text
Hom_R(O_i,J)=(3,7,9,9,9),
Hom_R(X_i,J)=(2,3,3,3,3),
Hom_R(S2,J)=3,

Hom_R(O_i,X)=(4,7,11,13,8),
Hom_R(X_i,X)=(1,3,4,4,4),
Hom_R(S2,X)=4.
```

The vertex-0 top dimensions of both O_i and X_i are (2,3,3,3,3).
Thus the actual F_i rows to the new targets are

```text
to S0: (4,6,6,6,6)^tr,
to J:  (8,19,21,21,21)^tr,
to X:  (9,22,27,29,24)^tr.                        (6)
```

For the reverse directions, Hom_R(S0,U_i)=0, hence Hom_B(S0,F_i)=0.
The actual target calculations give

```text
Hom_R(J,O_i)=(5,10,12,12,12),
Hom_R(X,O_i)=(6,13,16,16,16).
```

Every such map is killed by rho_i. For X this is the fixed source
identity rho_i Hom_R(X,U_i)=0. For J it follows by extending a map
by zero along the actual summand decomposition X2=S0 direct_sum J.
As U_i=O_i direct_sum P2^(b_i), equation (5) therefore gives

```text
Hom_B(J,F_i)=(13,29,33,33,33),
Hom_B(X,F_i)=(16,38,44,44,44).                    (7)
```

Equations (6),(7) use actual kernels and the zero ranks of rho; no
right exactness of a Hom functor is assumed.

## 4. Exact Cartan border and dimension

Let H13 be the parent's corrected source-row Hom matrix in order

```text
P0,P1,P2,F1,F2,F3,F4,F5,Z,Y,Axy,Z0,S2.
```

The new incoming border A and outgoing border D, in order S0,J,X,
are exactly

```text
A=[[1,2,3],
   [0,3,4],
   [0,3,4],
   [4,8,9],
   [6,19,22],
   [6,21,27],
   [6,21,29],
   [6,21,24],
   [0,2,1],
   [1,0,0],
   [2,4,3],
   [1,2,1],
   [0,3,4]],

D=[[0,0,0,0,0,0,0,0,0,0,0,0,0],
   [3,3,3,13,29,33,33,33,1,1,6,3,0],
   [4,4,4,16,38,44,44,44,1,1,8,4,0]].
```

Together with (4), the exact sixteen-object matrix is

```text
H16=[[H13,A],
     [D,  H_new]].
```

This specifies every entry using the corrected previous input and the
actual new maps. The corrected H13 has total entry sum 8432. The two
borders sum to 273 and 373, and the new block sums to 19. Hence

```text
dim End_B(G_completed)=8432+273+373+19=9097.
```

## 5. A short exact determinant certificate

The full actual matrix has the integral column identity

```text
col(P0)-2 col(P1)+2 col(S2)+col(X)=0.             (8)
```

It follows directly by substitution of the displayed borders and the
previous exact Hom rows. In the full order above followed by S0,J,X,
a primitive right nullvector is

```text
(1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1)^tr.
```

Equivalently, after eliminating the old R block, the new X column is
minus twice the S2 column. Thus the basic sixteen-object algebra has
Cartan determinant zero and cannot have finite global dimension.

Identity (8) is an equality of these actual Hom columns. It is not
asserted to arise from a short exact sequence of ordinary modules.
The integer arithmetic in balanced_source_cartan_arithmetic.py merely assembles the
proved Hom entries; (8) provides an explicit certificate without a
large determinant expansion.

## 6. Necessary correction to the previous input

The new decomposition X1=S0^2 direct_sum Z forces compatibility with
all previous target Hom counts. In particular Hom_R(S0,Z0)=0 and
Hom_R(X1,Z0)=1, so

```text
Hom_R(Z,Z0)=1.
```

The direct reason is that a in Z0 cannot be the image of the generator
of Z: although ac and ad vanish in Z0, a still has nonzero action by
the coefficient ideal. The surviving map is the coefficient-socle map.
Likewise all rho_j Hom_R(Z,O_j) ranks are zero. The parent corrected
these entries in its unpromoted arithmetic input. This note uses the
corrected row Hom_B(Z,F_i)=(7,11,11,11,11) and Hom_R(Z,Z0)=1.

With that correction the preceding dimensions/determinants are:
eight objects 7337/-254; nine objects 7417/142; twelve objects
8159/-8; thirteen objects 8432/0. Those prefix results are the
parent's constructing arithmetic, not a separate review in this note.
The new sixteen-object conclusion uses their corrected entries and
the newly proved borders above.
