# Open bricks with simple top in the Sklyanin encoding

Date: 2026-09-08T17:02:48+09:00
Agent: codex
Status: proved/agent

## Classification and consequence

Use A and B of Claim 108, with the smooth Sklyanin point curve
and the nonperiodic point correspondence rho. Write P_i and I_i
for the indecomposable projective and injective A-modules, and
put Q_12=P_1/rad^2(P_1), of dimension (1,4,0).

The complete list of A-bricks with simple top and open orbit is

    S_1, S_2, S_3, P_1, P_2, Q_12, B.                (1)

In particular the only sincere members are P_1 and B. Dually,
the only sincere open bricks with simple socle are I_3 and B.

Consequently every additional sincere canonical lower label in
a bicompact class retaining B has both nonsimple top and
nonsimple socle. Such a label exists by the
[nonsincere-generator exclusion](2026-09-08-162728-nonsincere-generators-cannot-complete-the-sklyanin-brick.md),
and its underlying C-module is outside P_C by Claim 111.

There is also a statement for generators that need not themselves
be bricks or canonical labels. Let Q be any finite direct sum of
modules, each of which is nonsincere, has simple top, or has simple
socle. If B is a canonical lower label of T_A(B,Q), that compact
class is not cocompact.

## A necessary dimension inequality for openness

In dimension vector (u,v,w), the representation variety of A is
cut out in affine space of dimension 4uv+4vw by 6uw scalar
quadratic equations. Every irreducible component therefore has
dimension at least 4uv+4vw-6uw. A brick orbit has dimension
u^2+v^2+w^2-1. Thus an open brick necessarily satisfies

    q_A(u,v,w)=u^2+v^2+w^2-4uv-4vw+6uw >= 1.          (2)

This uses dimensions of the reduced variety and remains valid
when the representation scheme has nonreduced structure.

Every module with simple top S_i is a quotient of P_i. Since
there are no oriented cycles, its space at vertex i is one-
dimensional. A module map is determined by the image of that
generator, so its endomorphism ring is k. It is therefore enough
to classify the possible open quotients of the P_i.

## The rank property of the Sklyanin relations

Let S be the graded Sklyanin algebra used to define A and let
R=S[e], where e is central of degree one. The first three graded
pieces model the projective P_1:

    R_0=k,      R_1=ke+S_1,      R_2=ke^2+eS_1+S_2,

of dimensions 1,4,10. The arrows act by left multiplication,
with the products truncated after degree two.

The coefficient matrix of a nonzero linear combination of the
three Sklyanin relations has rank at least two. It is the matrix
R_(a,b)(lambda) from the point-curve calculation. Off the cubic
its rank is three; on the smooth cubic it is two, since rank at
most one would make all cofactors, and hence the gradient of
the determinant, vanish.

In particular a nonzero product of two linear forms of S cannot
vanish in S_2: its tensor has rank one and cannot belong to the
relation space. The same conclusion holds in R_2. Indeed, if
ell=alpha e+ell_0 and r=beta e+r_0 satisfy r ell=0, with ell!=0,
then the e^2 and eS_1 components give

    alpha beta=0,       beta ell_0+alpha r_0=0.

When alpha!=0 these imply r=0. When alpha=0, they give beta=0,
and the rank-one argument applied to r_0 ell_0 gives r_0=0.
Thus multiplication R_1->R_2 by a nonzero linear form is injective.
No general domain theorem is needed here.

## Quotients generated at vertex 1

Let M be a quotient of P_1 with dimension (1,v,w). Its four
first-stage arrows span M_2, and all length-two paths span M_3.
Consequently 0<=v<=4. We treat all five possibilities.

If v=0, generation gives w=0 and M=S_1.

Suppose v=1. If e_1 is nonzero, normalize it to 1 and write
(x_1,y_1,z_1)=p. Commutation forces

    (x_2,y_2,z_2)=p e_2.

If w>0, generation makes e_2 nonzero and w=1. The Sklyanin
relations then give R_(a,b)(p)p=0. For p!=0 this would be a
fixed point of rho, which does not exist. Hence p=0 and M=B.

If e_1=0, the tuple p is nonzero and commutation gives e_2=0.
The remaining outgoing vectors satisfy R_(a,b)(p)(x_2,y_2,z_2)=0.
The rank property implies w<=1. A positive w occurs precisely
at p in E and gives the point module Z_p. These modules vary
with p on E and have non-open orbits, by the point-family
calculation in claims 110--111. Finally, for v=1,w=0, inequality
(2) fails. Thus B is the only open quotient in this case.

Suppose v=2. We claim w<=3. First consider e_1=0. Then the
three non-e first-stage vectors span M_2, so commutation gives
e_2=0. Their single linear relation spans a line L in S_1.
The three Sklyanin relations remain independent in
S_1 tensor (S_1/L): a dependence would give a relation tensor
with right support contained in L, hence rank at most one.
There are six outgoing generators and three independent
relations, proving w<=3.

If e_1!=0, choose a basis v_0,v_1 of M_2 with e_1(1)=v_0 and
write

    x_1(1)=alpha_x v_0+beta_x v_1,
    y_1(1)=alpha_y v_0+beta_y v_1,
    z_1(1)=alpha_z v_0+beta_z v_1.

The tuple beta is nonzero because the four first-stage vectors
span M_2. Put u=e_2(v_0), v'=e_2(v_1), and w_j=j_2(v_1) for
j=x,y,z. Commutation determines j_2(v_0) as
alpha_j u+beta_j v'. Thus these five vectors generate M_3.
In the three remaining relations, the coefficient block on
(w_x,w_y,w_z) is R_(a,b)(beta), of rank at least two. This again
gives w<=3. But

    q_A(1,2,w)=w^2-2w-3<1       for 0<=w<=3.

There is no open quotient with v=2.

Suppose v=3. The kernel of R_1->M_2 is generated by one nonzero
linear form ell. The preceding injectivity gives
dim R_1 ell=4 in R_2, so w<=10-4=6. For this whole range,

    q_A(1,3,w)=w^2-6w-2<1.

There is no open quotient with v=3 either.

Finally, v=4 means that there are no first-stage relations and
0<=w<=10. Here

    q_A(1,4,w)=w^2-10w+1.

Inequality (2) permits only w=0 and w=10. They give Q_12 and
P_1 respectively: at w=10 there is no further quotient of R_2.
Both have open orbits. For Q_12, the invertible four-column
chart is one orbit; P_1 is projective and rigid.

This proves that the quotients of P_1 with open orbit are
S_1, Q_12, P_1 and B.

## The remaining projectives and duality

A quotient of P_2 has dimension (0,1,w), 0<=w<=4. Formula (2)
gives 1+w^2-4w>=1, allowing only w=0 or w=4. These are S_2
and P_2. The only nonzero quotient of P_3 is S_3. Together with
the previous section this proves (1), including the existence
of the asserted open orbits. Openness of B is Claim 108.

Duality reverses the three vertices and exchanges the Sklyanin
parameters a,b. The determinant curve is unchanged and the
point correspondence is inverted, so the same hypotheses apply.
The simple-socle list is therefore the dual list: the three
vertex simples, I_2, I_3, the four-arrow injective on vertices
2,3, and B. Only I_3 and B are sincere.

For any additional lower label D in a canonical semibrick
containing B, both Hom(B,D) and Hom(D,B) vanish. But

    Hom_A(P_1,B)=k,       Hom_A(B,I_3)=k.

Thus a sincere such D with open orbit can have neither simple
top nor simple socle. Claim 100 makes this applicable to every
bicompact canonical lower semibrick.

## Passing from labels to arbitrary finite generators

Let Q be as in the statement, and suppose T=T_A(B,Q) is
bicompact with B as a canonical lower label. Every other lower
label D receives a nonzero map from some summand Q_j. Otherwise
Hom(B+Q,D)=0 would put the nonzero D in T intersect T^perp.
Its image is a nonzero T-subobject of the simple object D in
alpha(T), so the map Q_j->D is epic, as in the preceding note.

If Q_j is nonsincere, then D is nonsincere. If Q_j has simple
top, its nonzero quotient D also has simple top. The classification
above and Hom-orthogonality to B again make D nonsincere.

It remains to check a summand Q_j with simple socle. If its
socle is S_1 or S_2, it embeds in I_1 or I_2 and is already
nonsincere. If its socle is S_3, it embeds in I_3 and has
one-dimensional space at vertex 3. Every nonzero submodule
contains that socle. Consequently any proper quotient has zero
vertex-3 space and is nonsincere. An epimorphism to a sincere D
would therefore be an isomorphism. Then D itself would have
simple socle, which the classification and Hom-orthogonality
again exclude.

All additional lower labels would be nonsincere, contradicting
the uniform Kronecker exclusion from the preceding note. This
proves the assertion for arbitrary finite Q in the stated class.

## Canonical implications

The remaining sincere lower labels in the Sklyanin completion
problem have both top length and socle length at least two.
They also have underlying C-module outside P_C. No finite sum
of modules with proper support, simple top or simple socle can
provide a bicompact completion retaining B.

This proof gives a structural exclusion and does not settle a
full campaign conjecture. No computation is used in its evidence.
