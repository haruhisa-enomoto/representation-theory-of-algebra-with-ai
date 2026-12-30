# The noncommutative endomorphisms and a strict minimal cover

Date: 2026-10-24T16:56:14+09:00
Agent: /root/geometric_orientation
Status: proved/agent, arbitrary field, not independently audited or
owner-checked. No computation is used.

The associative algebra R_T, its coefficient ideal, and its ordinary
kernel are the constructing input of /root/field_reductions in
2026-10-24-165614-an-augmented-noncommutative-negative-source-and-its-first-kernel.md. /root requested an actual noncommutative
coefficient action and a strict projective source, without assuming
that the old one-variable lift persists. The minimal augmentation-
cocycle lift and the decompositions below are constructed here.

## 1. Assumptions and conventions

Let T be a finite-dimensional augmented k-algebra, with augmentation
epsilon:T→k and I=ker epsilon. Let x,y∈I generate T as a unital
algebra, and put m=dim_k T. No commutativity is assumed.

Use right R=R_T modules, where the directed quotient has arrows
a,b:0→1 and a',c,d:1→2. Its square-zero coefficient ideal J has
J_ij=T except J_20=I. The right coefficient actions needed here
are a and a' as identity transports, b as zero, c as right
multiplication by x, and d as right multiplication by y.
The supplied left actions and cocycles make R associative.

The coefficient row J_1 and X=rad_R P_2 have representations

~~~
J_1=(T,T,T),          X=(I,T,T).
~~~

The right a map of X is I→T, and its a' map is the identity.
All right J actions on these two modules are zero.

## 2. Their endomorphism rings are exactly T

For J_1, commuting with a and a' forces all three vertex maps
of an endomorphism to be one common k-linear map T→T.
Commuting with c and d means commuting with right multiplication
by x and y. Since x,y generate T, this is precisely a right
T-linear map T→T, hence left multiplication L_t for a unique
t∈T.

The same argument applies at vertices 1 and 2 of X. At vertex
0 the a inclusion forces the map to be L_t restricted to I.
Every L_t preserves the two-sided ideal I, so there is no
additional constraint and no extra vertex-0 endomorphism. Thus

~~~
End_R(J_1)=T,       End_R(X)=T,                    (1)
~~~

via left multiplication. With ordinary composition,
L_s composed with L_t is L_(st), so these are T, not T^op.

The same vertex argument also gives

~~~
Hom_R(J_1,X)=I,       Hom_R(X,J_1)=T.              (2)
~~~

For the first space, L_t:T→T must have image in I at vertex 0,
which is equivalent to t∈I. For the second space there is no
such restriction. Composition of all these maps is multiplication
of their parameters in T. These statements supply actual left
T–right R bimodule structures; postcomposition on Hom_T spaces
is not assumed to define another T action.

## 3. A strict action on the minimal R-projective cover

Put delta(t)=t−epsilon(t)1 and define the right projective module

~~~
U=(I⊗_k P_0)⊕P_1.
~~~

The ordinary cover rho:U→X sends i⊗e_0 to i at vertex 0 and
e_1 in P_1 to 1 at vertex 1. Its extension by right R-linearity
is the supplied minimal projective cover.

Define the left T action by

~~~
t·(i⊗p,v)
 =(ti⊗p+delta(t)⊗a v, epsilon(t)v),               (3)
~~~

extended linearly over sums in the first coordinate. The map
a:P_1→P_0 is right R-linear. Therefore (3) commutes with the
right R action. It is unital, and its multiplication law follows
from the exact noncommutative identity

~~~
delta(st)=s delta(t)+delta(s)epsilon(t).
~~~

Indeed the cross term in applying s after t is
s delta(t)+epsilon(t)delta(s). This proves an actual algebra
homomorphism T→End_R(U).

Evaluation is strictly T-linear. On the P_1 coordinate the two
terms of (3) evaluate at vertex 1 to delta(t)+epsilon(t)1=t;
on the first coordinate it is ordinary left multiplication.
Thus

~~~
0→K→U --rho→X→0                                 (4)
~~~

is an exact sequence of left T–right R bimodules.

It is minimal as an R-projective cover. The top of X is I at
vertex 0 and T/I=k at vertex 1, and is zero at vertex 2 because
a' is surjective. The projective top of U maps isomorphically
to these spaces. No redundant projective cover is introduced.

## 4. An explicit left-T splitting

The sequence (4) splits as left T-modules, and even as T modules
compatible with the three vertex idempotents. A section is given
on X_0=I, X_1=T, X_2=T by

~~~
sigma_0(i)=(i⊗e_0,0),
sigma_1(t)=(delta(t)⊗a,epsilon(t)e_1),
sigma_2(t)=(delta(t)⊗aa',epsilon(t)a').            (5)
~~~

Formula (3) proves T-linearity, and rho sigma is the identity.
This section is not claimed to be R-linear. In particular, for
every right T-module Z, tensoring (4) gives an exact sequence

~~~
0→Z⊗_T K→Z⊗_T U→Z⊗_T X→0.                      (6)
~~~

This exactness concerns the supplied minimal strict source; it
does not establish a resolution over any new endomorphism algebra.

## 5. Exact left-T decomposition and kernel coordinates

The arrow a:P_1→P_0 is injective. Its directed-path basis maps
to a,aa',ac,ad, and it identifies the coefficient rows J_1,J_0.
Thus a vector-space complement of aP_1 in P_0 is
span{e_0,b,ba'}.

The map

~~~
T⊗_k P_1→(I⊗aP_1)⊕P_1,
t⊗v↦(delta(t)⊗a v,epsilon(t)v)                  (7)
~~~

is an isomorphism of left T-modules. Together with the stated
complement it gives

~~~
U as a left T-module ≅ T^(3m+4)⊕I^3.
~~~

On the I⊗e_0 part, rho is the identity onto X_0=I. The
I⊗b and I⊗ba' parts have zero image. On T⊗P_1 in (7),
rho is the left T-linear map to X_1⊕X_2=T^2 given by

~~~
e_1 ↦ (1,0),       a' ↦ (0,1),
c ↦ (0,x),         d ↦ (0,y),
J_1 ↦0.
~~~

Its free kernel has the two generators
1⊗c−x⊗a' and 1⊗d−y⊗a', together with every coefficient-row
basis vector. Thus the exact left-T decomposition is

~~~
K ≅ T^(3m+2)⊕I^2.                                (8)
~~~

This is a left-T decomposition, not a claim that these summands
split as right R-modules.

Inside the actual U, the two free generators and the two I
families may be written

~~~
kappa_c=(-x⊗aa',c),
kappa_d=(-y⊗aa',d),
lambda_b(i)=(i⊗b,0),
lambda_ba'(i)=(i⊗ba',0).
~~~

The other free left-T generators are (0,j), with j running over
a k-basis of J_1, and their left-T translates under (3).
These vectors, with the inherited right R action inside U, are
an explicit finite presentation of the kernel data in (4).
In particular

~~~
dim_k U=3m^2+7m−3,
dim_k K=3m^2+4m−2.
~~~

No further redundant cover or higher projective term is constructed.

## 6. The actual coupled coefficient submodule

There is a canonical T–R submodule

~~~
C=(I⊗J_0)⊕J_1⊂K.
~~~

The formula

~~~
T⊗_k J_1→C,
t⊗j↦(delta(t)⊗a j,epsilon(t)j)                  (9)
~~~

is a T–R bimodule isomorphism. Thus C is J_1^m as a right
R-module. The explicit quotient is

~~~
0→T⊗_k J_1→K→(I⊗_k Z)⊕(T⊗_k S_2^2)→0,         (10)
~~~

where Z is the two-vertex a' chain. Its I⊗Z generators are
lambda_b(i),lambda_ba'(i), and the two simple directions are
the classes of kappa_c,kappa_d.

The coefficient interaction in (10) is real. For example

~~~
lambda_b(i)c=lambda_b(i)d=(i⊗z_02(1),0),
kappa_c z_21(1)=(-x⊗z_01(1),0),
kappa_d z_21(1)=(-y⊗z_01(1),0).                  (11)
~~~

All lie in C. If x or y is nonzero, (11) also proves that C
is not an R-direct summand of K: C J=0, so an R-linear
retraction onto C would send the nonzero displayed product both
to itself and to zero. This supplies a concrete coefficient
module for the next construction, without asserting a split
return after applying a different Hom functor.

## 7. Scope and a genuinely noncommutative input

For T=k<x,y>/(words of length three), the basis contains the
distinct words xy and yx, so (1) and (3) give genuinely
noncommuting operators over every field. More generally free
truncations provide arbitrary finite sizes. No parameter search
is needed to specify these inputs.

The completed results are the exact endomorphism rings, the
strict minimal action (3), the section (5), the kernel
decomposition (8), and the coupled coefficient extension (10).
They do not prove finite global dimension of R_T or of an
evaluation endomorphism algebra. The relative evaluation
construction and its first-kernel analysis are separate tasks.
