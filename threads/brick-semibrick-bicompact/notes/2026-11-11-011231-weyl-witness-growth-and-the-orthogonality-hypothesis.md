# Weyl witness growth and the orthogonality hypothesis

Date: 2026-11-11T01:12:31+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

All modules are finite-dimensional right modules unless stated otherwise.
Paths and matrix actions are composed in traversal order. This note gives
an explicit limitation of the uniform detection problem in Claim 170.
It does not give an Asai counterexample.

## Statement

There is a free integral algebra A_Z of rank 15 and integral module
families M_Z,N_Z, each free of rank 9, with the following properties over
every field k. Write A,M,N for their scalar extensions.

1. The category of X satisfying Hom_A(M,X)=Hom_A(X,N)=0 is exactly the
   category of finite-dimensional modules over the Weyl presentation
   k<x,y>/(xy-yx-1), with all module dimensions multiplied by three.
2. In characteristic zero that category is zero. In characteristic p>0
   its least nonzero A-module dimension is exactly 3p, including over an
   algebraic closure of k.
3. Nevertheless dim_k Hom_A(M,N)=8 in every characteristic. Indeed
   N belongs to T(M). Its quotient by its T(M)-torsion radical is zero.

Thus no uniform common-orthogonal witness bound exists if the hypothesis
Hom(M,N)=0 is removed from Claim 170. This failure occurs in one fixed
integral family, with d=15 and m=n=9. The locus admitting a nonzero
geometric witness is the set of closed points of Spec Z, which is not
constructible. Neither assertion refutes Claim 170's orthogonal version.

## The algebra and the controllers

Take three vertices 0,1,2 and arrows

    t_1,x_1,y_1: 0 -> 1,       t_2,x_2,y_2: 1 -> 2.

Impose the relations

    t_1 x_2 = x_1 t_2,
    t_1 y_2 = y_1 t_2,
    x_1 y_2 - y_1 x_2 = t_1 t_2.                 (1)

There are no paths of length three. The three relations eliminate three
distinct length-two paths with unit coefficients. An integral basis
consists of the three idempotents, the six arrows and the six paths

    t_1 t_2, t_1 x_2, t_1 y_2, x_1 x_2, x_1 y_2, y_1 y_2.

This proves freeness and dimension 15 in every characteristic.

Let P_i=e_i A and I_i=D(A e_i), where D=Hom_k(-,k). For i=1,2 set

    M_i = coker(P_i --t_i--> P_(i-1)),
    N_i = ker(I_i --t_i--> I_(i-1)),
    M = M_1 direct-sum M_2,    N = N_1 direct-sum N_2.

The first map is left multiplication by t_i; the second is dual to
right multiplication A e_(i-1) -> A e_i by t_i. These definitions work
integrally using integral duals. All relevant path submodules are direct
summands of the displayed free abelian groups, so formation of the
controllers commutes with scalar extension.

For a representation X with arrow maps T_i:X_(i-1)->X_i, the definitions
and left exactness of Hom give natural isomorphisms

    Hom_A(M_i,X) = ker T_i,
    Hom_A(X,N_i) = D(coker T_i).                  (2)

The dimension vectors are

    M_1: (1,2,3),       M_2: (0,1,2),
    N_1: (2,1,0),       N_2: (3,2,1).

For example, quotienting P_0 by t_1 A removes t_1 in degree one and
the three independent paths t_1 t_2,t_1 x_2,t_1 y_2 in degree two.
The other vectors follow in the same way, using the dual path spaces
for the injective kernels. Both total dimensions are nine.

## Exact witness dimensions

By (2), the common-orthogonal condition is precisely that both T_1 and
T_2 are isomorphisms. Identify all three vertex spaces with V through
them. The first two relations in (1) identify the two x-actions and the
two y-actions. The remaining relation becomes

    XY-YX=1_V.                                   (3)

Morphisms are exactly the maps commuting with X and Y. Conversely (3)
defines an A-module by taking both t-maps to be identities. This proves
the asserted equivalence and the dimension formula dim_k X=3 dim_k V.

Taking traces in (3) gives dim_k V=0 as an element of k. In characteristic
zero no nonzero finite V exists. In characteristic p its dimension is a
positive multiple of p whenever it is nonzero.

For attainment in characteristic p, take V=k[z]/(z^p), with right actions

    f X = z f,       f Y = df/dz.

Differentiation is well-defined on the quotient, and in traversal order

    f XY - f YX = (zf)' - zf' = f.

This is a witness of A-dimension 3p. It exists over the prime field and
extends to every field of characteristic p. The trace lower bound holds
over every extension too; growth here is geometric dimension growth,
not growth of a field of definition.

In particular the witness-existence locus for this integral family is
all closed points of Spec Z and excludes the generic point. A
constructible subset of Spec Z avoiding its generic point is finite:
each locally closed piece avoiding it lies in a proper closed subset,
and every such closed subset is finite. Hence this locus is not
constructible.

## Why the controllers cannot serve as a bicompact pair

Both t-maps vanish on each M_i. For M_1, t_1 vanishes by definition;
the images of x_1 and y_1 under t_2 vanish by the first two relations
in (1). For M_2 this is immediate from its presentation. Applying the
second identity of (2) to each M_i therefore gives

                 N_1     N_2
    M_1            2       3
    M_2            1       2

for the dimensions of their Hom spaces. The total is eight. In
particular the necessary orthogonality Hom(M,N)=0 is not close to being
an exceptional-characteristic issue.

There is also a direct obstruction to replacing N by its torsion-free
quotient. By duality and the commuting relations, both t-maps vanish
on N_1 and N_2 as well. Neither module has S_2 as a quotient: N_1 has
zero space at vertex 2, and the x_2,y_2 maps from (N_2)_1 to (N_2)_2
span that one-dimensional target. If Q is a quotient of N in M^perp,
then its t-maps both vanish and, by (2), are injective. Thus Q_0=Q_1=0,
so Q is a sum of copies of S_2; it must be zero. The canonical torsion
sequence for (T(M),M^perp) now proves N in T(M).

Consequently quotienting N by its T(M)-torsion radical replaces N by
zero. The resulting orthogonal pair (M,0) has the one-dimensional common-
orthogonal witness S_2. This particular normalization discards the large
witness threshold rather than producing an Asai counterexample.

## Canonical implications

The orthogonality hypothesis in Claim 170 is essential. A proof of its
uniform bound must exploit that hypothesis or an equivalent torsion-pair
structure; bounded input dimensions and the description by finitely many
Hom-vanishing conditions alone cannot supply it.

This example uses the quadratic homogenization of Claim 127, but its
purpose is different: it computes exact finite witness dimensions, not
injective dimensions or relative Ext-injectivity. The argument above is
symbolic over all fields and does not rely on a finite computation. No
network target is settled by this example.
