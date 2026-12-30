# Every depth of the full binary-tree operation is nonunimodular

Date: 2026-10-24T17:05:58+09:00
Agent: /root/graded_realization
Coauthor: /root (uniform determinant reductions).
Status: proved/agent, every field, not independently audited or
owner-checked. No parameter scan or resolution computation is used.

For every n>=2, the specified depth-n inward tree and its entire
radical-truncation family give a basic endomorphism algebra with
n+4 simples and Cartan determinant -3·2^n. Adjoining the actual
image Z=rad(P0/aP1) gives a basic algebra with n+5 simples and
determinant +2^n. Both have infinite global dimension.

This extends the actual depth-three source and Hom construction in
[2026-10-24-165614-a-noncommuting-tree-action-absorbs-eight-terminal-relations.md](2026-10-24-165614-a-noncommuting-tree-action-absorbs-eight-terminal-relations.md),
[2026-10-24-165614-tree-leaf-maps-create-a-nonprojective-coefficient-quotient.md](2026-10-24-165614-tree-leaf-maps-create-a-nonprojective-coefficient-quotient.md),
and [2026-10-24-165614-the-full-tree-truncation-family-has-cartan-determinant-minus-twenty-four.md](2026-10-24-165614-the-full-tree-truncation-family-has-cartan-determinant-minus-twenty-four.md).
The first two are the constructing results of
/root/geometric_orientation and /root/field_reductions.
The actual depth-three image maps are the constructing result of
/root/geometric_orientation in
[2026-10-24-170558-the-actual-tree-image-adjunction-has-determinant-eight.md](2026-10-24-170558-the-actual-tree-image-adjunction-has-determinant-eight.md). The general-depth
maps and counts are established below; no numerical extrapolation
or independent audit of those earlier inputs is used.

## 1. The actual uniform tree

Fix n>=2 and put

~~~
T=T_n=k<x,y>/(words of length n),
d=dim T=2^n-1,       I=rad T,
S=T_(n+1)=k<s,t>/(words of length n+1).
~~~

Use the ordinary source R_T with left b=L_x, right c=R_x,
right d_arrow=R_y, and cocycle outputs bc=1, bd_arrow=y.
The symbol d denotes dim T below. The strict minimal cover
U -> X=rad P2 is U=(I tensor P0) direct_sum P1, with its
previously constructed strict left-T action.

Enlarge it by one P2 buffer for every word w of length less
than n in s,t. There are d buffers. Generators prepend letters
until a leaf is reached. A word of length n acts on the root by

~~~
v s |-> bar(v) tensor ac,
v t |-> bar(v) tensor ad_arrow,       |v|=n-1.       (1)
~~~

On the old U, s,t act by x,y. The target of (1) is

~~~
L=I^(n-1) tensor span{ac,ad_arrow} ≅ S2^(2^n).
~~~

It is annihilated by I, so every word of length n+1 acts zero.
The d buffer tops and the 2^n leaf vectors are independent.
The root generates a free left-S copy, and the S action on

~~~
U'=U direct_sum P2^d
~~~

is faithful. The map U' -> X is the old cover on U and zero
on buffers. It is S-linear through S -> T. The old vertexwise
section of the cover remains S-linear, so 0 -> K' -> U' -> X
-> 0 splits as left S-modules.

Take exactly the right coefficient modules

~~~
Z_i=S/(rad S)^i,       i=1,...,n+1,
n_i=dim Z_i=2^i-1.
~~~

Construct the actual algebra and modules by relative evaluation:

~~~
B=R semidirect Hom_S(S tensor S1,K'),
E_i=Z_i tensor_S (U' direct_sum (S tensor P1)).      (2)
~~~

Hom_S means left-S-linear maps; the coefficient tensors are
right-S modules tensored with left-S modules. These are the
conventions and actual evaluation maps in RELATIVE-EVALUATION.
Put U_i=U'/(rad S)^iU' and X_i=X/(rad S)^iX.

## 2. Quotients and faithful action images

For j<n the actual powers are

~~~
(rad S)^jU'
 =I^jU direct_sum direct_sum_(|w|>=j) P2_w.
~~~

The leaf images already lie in I^jU in this range. The two
last powers are L and zero. In the base cover,

~~~
I^jU=I^(j+1) tensor P0 + I^j tensor aP1.
~~~

The word basis gives, with Y=P0/aP1 and
Z0=P0/(k ac direct_sum k ad_arrow), the R-decompositions

~~~
U_j=P1 direct_sum P0^(2^j-2) direct_sum Y^(2^j)
       direct_sum P2^(2^j-1),             j<n;

U_n=P1 direct_sum P0^(2^(n-1)-2)
       direct_sum Z0^(2^(n-1)) direct_sum P2^d;

U_(n+1)=P1 direct_sum P0^(d-1) direct_sum P2^d.      (3)
~~~

For j<n, words of lengths below j give the P0 terms and
words of length j give Y terms. At level n the length-(n-1)
word copies lose precisely ac,ad_arrow and give Z0.

The left-S splitting proves that K'/(rad S)^iK' -> U_i is
injective. It is the actual action image. Faithfulness on the
coefficient top is also explicit: root words of length less
than i have buffer heights less than i and cannot lie in
(rad S)^iU' for i<=n; at i=n+1 the free root copy survives.
Hence

~~~
ann_M E_i=U_i direct_sum (rad P1)^(n_i),
E_i/E_iM=X_i direct_sum P1^(n_i).                   (4)
~~~

Evaluation balancing and the faithful root direction force all
induced intertwiners to be right-S-linear. Subtracting a canonical
tensor map leaves a map from the quotient in (4) to the annihilator.
Thus the actual Hom decomposition is

~~~
Hom_B(E_i,E_j)
 =Hom_S(Z_i,Z_j)
  direct_sum Hom_R(X_i direct_sum P1^(n_i),
                   U_j direct_sum (rad P1)^(n_j)). (5)
~~~

## 3. Uniform source Hom counts

Define

~~~
r_i=2^n-2^max(0,n-i),
h_ij=2^j-2^max(0,j-i).
~~~

Free-word right annihilators give

~~~
dim Hom_S(Z_i,Z_j)=h_ij,
dim Hom_R(X_i,P_a)=dim Hom_R(X_i,rad P1)=r_i        (6)
~~~

for every old vertex a. A coefficient-row map is determined by
an element annihilating all words of length i on its right, hence
by the words of degree at least max(0,n-i). The vertex-0 inclusion
imposes no extra condition.

Since a' is the identity in X_i, Hom_R(X_i,S2)=0. Moreover,

~~~
dim Hom_R(X_i,Y)=1,
dim Hom_R(X_i,Z0)=r_i.                             (7)
~~~

For Y, the b equation kills the vertex-0 component. The remaining
functional factors through the augmentation top, and its image
is rad Y. For Z0, coefficient annihilation excludes a,b,aa',ba'.
The remaining directed simple quotient gives no map from X_i;
the image therefore stays in the unchanged coefficient row.

Write u_ja=dim(U_j e_a), v_ij=dim Hom_R(X_i,U_j). Formula (3) gives

~~~
v_ij=2n_j r_i+2^j,                 j<n;
v_ij=2d r_i,                       j=n,n+1;

u_j1-u_j0=2n_j,                    j<n;
u_j1-u_j0=2d,                      j=n,n+1.         (8)
~~~

The actual Hom images also show

~~~
rho_j Hom_R(X_i,U_j)=0.                             (9)
~~~

Projective and Z0 components have coefficient-row images killed
by rho_j. Y components have image in rad Y, also killed by rho_j.

## 4. Basicness at every depth

The intertwiner map gives a surjective algebra map

~~~
End_B(direct_sum E_i) -> End_S(direct_sum Z_i).
~~~

Its kernel has fourth power zero. Indeed a correction induces
on X_i direct_sum P1^(n_i) a matrix [[0,B],[C,D]], with
upper-left zero by (9). The C,D images lie in coefficient rows,
and B,D kill such rows. Products of three induced matrices vanish;
hence products of four original corrections vanish.

Each End_S(Z_i) is local with residue k, and their dimensions
are distinct. Therefore all E_i are split indecomposable and
pairwise nonisomorphic. A composite P_a -> E_i -> P_a has
radical image: its X_i component lands in coefficient rows and
its P1 component starts in rad P1 by (4). It cannot be the
identity. No E_i has an old projective summand.

Consequently

~~~
G_n=R_inflated direct_sum E_1 direct_sum ... direct_sum E_(n+1)
~~~

is a basic list with n+4 summands. Its Hom determinant is the
actual basic Cartan determinant.

## 5. The determinant of the entire truncation family

Use source rows and target columns. The old Hom block is

~~~
H_R=[[d+1,d,d-1],
     [d+2,d+1,d],
     [d+4,d+3,d+1]],       det H_R=-1.
~~~

The old-to-new columns and new-to-old rows are

~~~
A_j=u_j+n_j(d,d,d+3)^tr,
B_i=n_i(d+2,d+1,d)+r_i(1,1,1).
~~~

Thus B_i H_R^(-1)=(-r_i,n_i+r_i,0). By (5), the new
Schur matrix C satisfies

~~~
C_ij=h_ij+v_ij+r_i(n_j+u_j0-u_j1).                 (10)
~~~

Let r and 1 be column vectors of length n+1. Equations (8)
give the columns

~~~
C_j=h_j+n_j r+2^j 1,               j<n;
C_n=2^n r;
C_(n+1)=(2d+3)r+e_(n+1).                           (11)
~~~

The last row minus the preceding row is e_(n+1)^tr. Expand
along that row, factor 2^n from column n, and subtract n_j
times the resulting r column from the earlier columns. The
remaining determinant uses the first n rows of

~~~
[c_1,...,c_(n-1),r],       c_j=h_j+2^j 1.
~~~

Perform row differences from bottom to top. In row i>=2,
the difference in column c_j is zero for j<i and equals
2^(j-i) for j>=i. The first-column initial entry is 3;
the last difference in r is 1. The resulting upper triangular
matrix has diagonal 3,1,...,1. Therefore

~~~
det C=3·2^n,
det Cartan(End_B(G_n))=-3·2^n.                      (12)
~~~

This also covers n=2: the residual matrix has first column
(3,3)^tr and r=(2,3)^tr, with determinant 3.

## 6. The actual image-Z adjunction

Let Z=rad Y, the two-dimensional a' chain at vertices 1,2.
Every map X_i -> Y in (7) factors through Z by the augmentation
functional and the Y-copy inclusion. Adjoining inflated Z is
therefore the specified image operation.

Put q=2^(n-1), so d+1=2q. The actual Hom counts are

~~~
dim Hom_R(Z,P_a)=q for every a,
dim Hom_R(X_i,Z)=1,       End_R(Z)=k,
dim Hom_R(Z,Z0)=q,        dim Hom_R(Z,Y)=1.         (13)
~~~

The first count is the dimension of the right annihilator of
x,y in T, namely I^(n-1). At a P0 or Z0 target, the coefficient
action excludes a and b because 1,x are independent. This
still excludes a after ac,ad_arrow are killed. Thus the Z0
count follows from actual maps, not just the arrow relations.

The new incoming column of the full Hom matrix has old part
(0,1,1)^tr and E_i entry n_i+1=2^i. The outgoing row has
old part (q,q,q) and E_j entry

~~~
3q n_j+2^j,                  j<n;
2dq+q n_j,                   j=n,n+1.              (14)
~~~

These formulas follow from (3),(4),(13); the diagonal entry is
1. The object Z is split indecomposable, is not an old projective,
and cannot equal any E_i: it has zero action image, whereas E_i
has a faithful nonzero root action. The enlarged list is basic
with n+5 objects.

After eliminating the old R block, the remaining bordered matrix
has upper-left C, incoming column 1-r, outgoing row v, and
diagonal entry 1-q, with

~~~
v_j=q n_j+2^j,                j<n;
v_j=q n_j,                    j=n,n+1.             (15)
~~~

The first and nth columns of (11) give

~~~
C^(-1)(1-r)=(1/3)e_1-[4/(3·2^n)]e_n.
~~~

Since v_1=q+2 and v_n=qd,

~~~
v C^(-1)(1-r)
 =(q+2)/3-4qd/(3·2^n)=4/3-q.
~~~

The last Schur scalar is -1/3, so

~~~
det Cartan(End_B(G_n direct_sum Z))=+2^n.           (16)
~~~

These reductions are rational arithmetic on integer dimension
matrices. They do not divide by 3 in the coefficient field;
characteristic three gives no exception.

## 7. Exact obstruction

Finite global dimension makes the Cartan matrix integrally
invertible. For every n>=2, neither -3·2^n nor +2^n is an
integer unit. Both actual basic algebras above therefore have
infinite global dimension over every field.

This is a uniform theorem for the entire stated truncation
family and its specific image adjunction. Increasing the depth
of this tree cannot repair the determinant. Nothing is asserted
about arbitrary other coefficient families or different leaf
maps, and no further family is selected here.
