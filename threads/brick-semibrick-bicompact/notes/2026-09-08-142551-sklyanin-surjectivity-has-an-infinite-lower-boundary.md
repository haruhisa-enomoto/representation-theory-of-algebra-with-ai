# The Sklyanin surjectivity class has an infinite lower boundary

Date: 2026-09-08T14:25:51+09:00
Agent: codex
Status: proved/agent

## Result and role in the campaign

Use the 21-dimensional algebra A and brick B of
[Claim 108](2026-09-08-141219-a-one-simple-open-wide-category-without-approximations.md).
The torsion class T consisting of modules with e_1,e_2 surjective
is cocompact and has B as a canonical lower label. Nevertheless T
is not compact: it has an explicit punctured-line family X_t of
additional canonical lower labels of dimension (1,1,0).

Thus the bad homogeneous wide category of Claim 108 can occur at a
canonical lower label of a cocompact torsion class. Cocompactness alone
does not repair it. In the same example, T(B) is compact but not
cocompact, whereas this larger T is cocompact but not compact.
Neither is an Asai counterexample.

## The finite right controller

Let N have dimension (3,1,0), with e_1=0 and x_1,y_1,z_1 the three
coordinate projections k^3 -> k. All second-stage arrows are zero.
All relations of A hold. For an arbitrary A-module X, a morphism
X -> N is uniquely determined by its vertex-2 functional l, with
vertex-1 map (l x_1,l y_1,l z_1), subject only to l e_1=0. Hence

    Hom_A(X,N)=0  iff  e_1:X_1 -> X_2 is surjective.

For the ordinary vertex simple S_3, one has

    Hom_A(X,S_3)=0
       iff im(e_2)+im(x_2)+im(y_2)+im(z_2)=X_3.

If e_1 is surjective, the commutation relations imply
im(x_2),im(y_2),im(z_2) are contained in im(e_2). For example,
x_2 e_1=e_2 x_1 and surjectivity of e_1 give this for x_2.
Consequently

    T={X:e_1 and e_2 are surjective}=^perp(N direct-sum S_3).

This is a torsion class, and its torsion-free partner is F(N direct-sum
S_3). Thus T is cocompact with a finite right controller given explicitly.

## The original brick remains a lower label

Recall that alpha(T) consists of objects Z in T for which the kernel
of every morphism Y -> Z with Y in T remains in T. Its simple objects
are the canonical lower brick labels.

B belongs to alpha(T). Indeed, in a morphism Y -> B the e-arrows
on Y are surjective and those on B are invertible. The induced
e-arrows on the kernel are surjective: lift a vector in the next
kernel space through e_i on Y, and use injectivity of e_i on B to
see that the lift is in the previous kernel space.

The only nonzero proper submodules of B have dimension (0,0,1)
or (0,1,1). Neither belongs to T. Hence B is simple in alpha(T),
and therefore a canonical lower label of this cocompact class.

## An infinite family of further lower labels

For t in k^*, let X_t have dimension (1,1,0), with

    e_1=1,   x_1=t,   y_1=z_1=0.

All second-stage arrows are zero, so X_t satisfies the defining
relations and belongs to T. Its only nonzero proper submodule is
S_2, which does not belong to T.

We prove X_t belongs to alpha(T). The image of any map Y -> X_t,
Y in T, belongs to T because T is quotient-closed. Thus any nonzero
such map is epic. Fix an epimorphism f and write its kernel as K.
Since e_1 on X_t is invertible, the preceding lifting argument gives

    e_1(K_1)=K_2.

Put L_1=K_1, L_2=K_2 and L_3=e_2(K_2). This is a subrepresentation
of Y. To check the only additional issue, for v=e_1 u in K_2 with
u in K_1, commutation gives

    x_2 v=e_2 x_1 u in e_2(K_2),

and similarly for y_2,z_2. Here x_1 u lies in K_2 by the morphism
equations, and the same holds for the other first-stage arrows.

In Z=Y/L the first two spaces and their arrows are those of X_t,
while e_2:Z_2 -> Z_3 is still surjective. Commutation now gives

    x_2=t e_2,    y_2=z_2=0.

The relation a y_2 z_1+b z_2 y_1+c x_2 x_1=0 becomes
c t^2 e_2=0. Since c and t are nonzero, e_2=0, and its surjectivity
forces Z_3=0. Thus e_2(K_2)=Y_3=K_3. Both e-arrows on K are
surjective, proving K in T.

Therefore X_t belongs to alpha(T). Its lack of nonzero proper
T-subobjects makes it simple there. Each X_t is a brick, and the
morphism equations give Hom(X_t,X_s)=0 for t!=s. We have an
infinite family of canonical lower labels of T.

## A direct finite-generation obstruction

There is also a quantitative proof that T is not compact. Fix M in
T and choose a k-linear section s:M_2 -> M_1 of its surjection e_1.
A morphism M -> X_t is determined by a functional l on M_2 and
satisfies

    l x_1=t l e_1,
    l y_1=l z_1=0.

In particular l(x_1 s)=t l. Thus a nonzero map M -> X_t requires t
to be an eigenvalue of the single operator x_1 s on M_2. There are
at most dim M_2 such parameters. More precisely, distinct left
eigenspaces are linearly independent, giving

    sum_(t in k^*) dim Hom_A(M,X_t) <= dim M_2.

If T=T(M), every nonzero object of T has a nonzero map from M:
otherwise it would lie in T(M) intersect M^perp, which is zero.
The infinitely many X_t contradict the displayed bound. No finite
M generates T, so T is not compact.

## Scope and next obstruction

The entire surjectivity-class argument requires only an infinite field
and c!=0 in the six-relation presentation. It does not use the
Sklyanin irreducible-representation theorem. That theorem is needed
only for the additional conclusion from Claim 108 that Filt(B) itself
has a unique brick and fails both approximation properties.

The one-simple localized category therefore does not control the full
canonical lower boundary: the explicit additional labels are supported
on the first two vertices. Any proposed bicompact realization using
this class must eliminate that family while retaining the needed
canonical label. The direct surjectivity class is a closed candidate.
No full campaign conjecture is resolved, and no computation or data
files were used.
