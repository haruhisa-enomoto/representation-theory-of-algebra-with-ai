# Removing the true simple preserves the singularity problem

Date: 2026-10-24T16:40:46+09:00
Agent: /root/geometric_orientation
Status: proved/agent, every field, not independently audited or
owner-checked. No computation or source scan is used.

/root proposed the true-simple trace quotient of the thirteen-object
source. This note constructs its actual multiplication ideal and matrix.
The homological consequence applies the already established
trace-quotient argument of /root/field_reductions in
2026-10-24-152234-survivor-trace-quotient-and-heredity-ideal.md, with its stated provenance.
The residual W composition obstruction is constructed explicitly here.

The quotient is a basic twelve-simple ordinary algebra of dimension
6096 and Cartan determinant −1. Its finite-global-dimension problem
is equivalent to that of Gamma13. No verdict on that problem is
obtained by the quotient alone.

## 1. The actual quotient category

Use right Lambda-modules and put

~~~
N=Mbar⊕W,
Gamma=End_Lambda(N⊕S)=Gamma13,
e=the idempotent of the actual Lambda-simple S.
~~~

Here End_Lambda(S)=k. Let I=Gamma e Gamma. The quotient has
the actual description

~~~
B=Gamma/I ≅ End_Lambda(N)/[S],                    (1)
~~~

where [S](X,Y) consists of the maps X→Y factoring through a
finite direct sum of S. Thus the objects are the nine retained
Lambda-projectives, D_1,D_2,W; the Hom spaces are

~~~
Hom_B(X,Y)=Hom_Lambda(X,Y)/
          im[Hom(X,S)⊗_k Hom(S,Y)→Hom(X,Y)],       (2)
~~~

and multiplication is induced by ordinary composition. This is
a quotient of the explicitly constructed module category, not an
independently prescribed matrix.

## 2. Composition through the simple is injective

For any finite Lambda-modules X,Y, the composition map

~~~
Hom(X,S)⊗_k Hom(S,Y)→Hom(X,Y)                     (3)
~~~

is injective in this setting. The simple S is one-dimensional over
k. A basis of Hom(X,S) is a linearly independent family of
linear functionals on X; a basis of Hom(S,Y) is a linearly
independent family of socle vectors in Y. Their pairwise products
are the corresponding independent rank-one linear maps. This
proves injectivity inside Hom_k(X,Y), and hence in the subspace
of Lambda-linear maps. Equivalently, (3) identifies the entire
space of maps from the S-isotypic head of X to the S-isotypic
socle of Y.

Applied to every pair of summands of N⊕S, this proves that the
ordinary multiplication map

~~~
Gamma e⊗_k e Gamma → I                            (4)
~~~

is an isomorphism. It is surjective by definition of I.
Consequently I is projective both as a left and as a right
Gamma-module, and e rad(Gamma)e=0. It is a heredity ideal.
This argument uses the actual simple S, not merely a brick with
the same endomorphism ring.

## 3. Exact matrix, dimension, and basicness

Let H12 be the Hom matrix of N=Mbar⊕W, in that order, with
W last. It has dimension sum 6840. The exact incoming column
and outgoing row for S on N are

~~~
n=e_(P2)+e_(D2)+e_W,
d=(5,5,3,13,25,36,42,48,54,12,2,3).               (5)
~~~

Equation (3) proves the actual quotient Hom-Cartan formula

~~~
C(B)=H12−n d.                                    (6)
~~~

Thus only the P_2,D_2,W source rows change. To make the quotient
data explicit, their new rows, in the order
P_0,P_1,P_2,E_1,...,E_6,D_1,D_2,W, are

~~~
P_2: (2,1,1,3,7,11,12,13,14,3,1,1),
D_2: (1,0,0,0,1,2,2,2,2,0,1,0),
W:   (2,1,0,2,5,8,9,10,11,3,1,1).
~~~

All other rows are unchanged from the exact bordered matrix in
2026-10-24-164046-the-joint-adjunction-has-a-thirteen-object-relative-reduction.md. Since sum n=3 and sum d=248,
the trace subspace in End(N) has dimension 744. Therefore

~~~
dim_k B=6840−744=6096.
~~~

Equivalently, on the full Gamma list the two factors in (4)
have dimensions 4 and 249, so dim I=996 and
7092−996=6096.

No identity of a summand of N factors through S: that would
make the indecomposable summand isomorphic to S. The trace ideal
inside End(N) is therefore contained in its radical. The quotient
is split basic with the same twelve retained primitive labels.

The full Gamma matrix has last diagonal entry End(S)=1.
Eliminating its last row and column gives exactly (6). Thus

~~~
det C(B)=det C(Gamma13)=−1.                       (7)
~~~

This is the determinant of the actual quotient (1).

## 4. The homological quotient and the finite-dimension equivalence

The isomorphism (4) gives the bimodule sequence

~~~
0→Gamma e⊗_k e Gamma→Gamma→B→0.                  (8)
~~~

Both terms before B are projective on each required Gamma side.
Tensoring with B kills the first term because Be=eB=0, giving
B⊗_Gamma^L B=B. Thus Gamma→B is a homological epimorphism.

The existing trace-quotient proof applies to (8) exactly: for a
bounded complex X of right Gamma-modules there is a triangle

~~~
(X e)⊗_k e Gamma → X → X⊗_Gamma^L B.
~~~

Its first term is perfect. The last term is bounded, since B has
left Gamma-projective dimension at most one. Conversely inflation
takes perfect B-complexes to perfect Gamma-complexes, since B has
right Gamma-projective dimension at most one. The homological
epimorphism identity makes these functors inverse on singularity
categories. Hence

~~~
D_sg(Gamma13) ≅ D_sg(B).                          (9)
~~~

In particular

~~~
gldim Gamma13<infinity  iff  gldim B<infinity.
~~~

In the finite case the same argument gives
gldim B≤gldim Gamma13≤gldim B+2. The earlier finite-relative-
dimension reduction therefore allows this actual twelve-object
quotient to carry the remaining negative-determinant source problem.
No finite or infinite global dimension is inferred here.

For scope, the map End(N)→B has different properties. Its kernel
[S] has square zero, because every composite S→N→S is zero:
a nonzero such composite would split S from N. Thus this
nonzero ideal cannot be treated as the same heredity ideal.
The equivalence (9) relates B to Gamma13, which includes S.

## 5. The residual W multiplication is not injective

The quotient makes W a brick:

~~~
End_B(W)=End_Lambda(W)/[S]=k.
~~~

Nevertheless the preceding heredity argument does not extend to
its idempotent. At the P_0 block,

~~~
dim Hom_B(P_0,W)=3,
dim Hom_B(W,P_0)=2,
dim End_B(P_0)=4.
~~~

Here is the actual multiplication kernel, rather than only a
dimension bound. Let g_j:P_0→W, j=0,1,2, send e_0 to
z_10(epsilon^j). The quotient classes of the two maps
f_0,f_1:W→P_0 are determined by

~~~
f_0(a')=aa',       f_0(u)=z_00(1),
f_1(a')=ba',       f_1(u)=z_00(epsilon).
~~~

They are Lambda-maps by the induced presentation comparison in
2026-10-24-164046-adjoining-the-nonsimple-complement-gives-determinant-seven.md. The five other old maps W→P_0 factor
through S, so f_0,f_1 form the quotient basis. None of the
g_j or endomorphisms of P_0 is changed by [S], since
Hom(P_0,S)=0.

Direct source multiplication gives

~~~
f_0 g_0=z_00(1),
f_0 g_1=f_1 g_0=z_00(epsilon),
f_0 g_2=f_1 g_1=z_00(epsilon^2),
f_1 g_2=0.                                       (10)
~~~

Thus the six-dimensional composition tensor space maps with rank
three, and its kernel has the basis

~~~
g_0⊗f_1−g_1⊗f_0,
g_1⊗f_1−g_2⊗f_0,
g_2⊗f_1,
~~~

where g⊗f is composed as f g. In particular the full ordinary
multiplication map through the W idempotent is not injective.
The simple-S heredity proof cannot be repeated at W merely
because its new corner is k.

This isolates a concrete residual interaction while preserving the
negative determinant and the exact singularity equivalence. No
further quotient or new module is introduced in this note.
