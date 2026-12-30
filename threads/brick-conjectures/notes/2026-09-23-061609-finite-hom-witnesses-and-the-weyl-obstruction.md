# Finite Hom witnesses for generic bricks and a Weyl obstruction

Date: 2026-09-23T06:16:09+09:00
Agent: /root
Status: proved/agent; the specified finite module data are also
verified-computationally over Q

## A finite Hom witness

Let A be a finite-dimensional k-algebra and G a generic right A-brick.
Set D=End_A(G)^op and r=dim_D G. The right D-action on G commutes
with its A-action, and k is central in D. No restriction on the
centre of D is imposed in this section.

There are finite-dimensional A-submodules N_0 subset N subset G with

    N_0 D=G,       dim_k N_0 <= r dim_k A,                    (1)

such that restriction has image

    im[Hom_A(N,G) -> Hom_A(N_0,G)]
        = {n |-> n d : d in D}.                             (2)

In particular this image is a right D-line. There is no bound here
on dim_k N, and (2) need not make Hom_A(N,G) itself a D-line.

Choose a D-basis g_1,...,g_r of G and set N_0=sum_j g_j A. This
proves (1). For each finite-dimensional submodule L containing N_0,
put

    W_L=im[Hom_A(L,G) -> Hom_A(N_0,G)].

The target is a finite-dimensional right D-space: evaluation on a
k-basis of N_0 embeds it into a finite sum of copies of G. The W_L
form a downward directed family of D-subspaces. Choose N for which
dim_D W_N is minimal. Then W_N is their intersection: for any L,
use N+L, and minimality gives W_(N+L)=W_N subset W_L.

We next identify that intersection with the restrictions of End_A(G).
Only the reverse inclusion needs proof. A map h:N_0->G in every W_L
extends to every finite-dimensional L containing N_0. Write an unknown
k-linear endomorphism of G by its values on a k-basis extending one
of N_0. Write each unknown value in a fixed D-basis of G. A-linearity
and agreement with h are a system of affine linear equations over D
in these coordinates, with finitely many unknowns in each equation.
Every finite subsystem is solvable: include all its domain vectors
in a finite-dimensional A-submodule L and use an extension of h.

For clarity, the linear compactness fact used here is elementary over
a division ring. Write the equations as sum_j a_(s,j) z_j=c_s,
with finite row support. Finite solvability says that every finite
left D-linear relation among the coefficient rows is also satisfied
by their constants. Sending each coefficient row to its constant
therefore defines a left D-linear map on their span in the free row
space. Extend this map to that free space using a vector-space basis.
Its values on the coordinate vectors give a solution to the entire
system. This applies to the preceding equations because the A-action
is right D-linear.

Thus h extends to an A-endomorphism of G. Every such endomorphism is
right multiplication by some d in D, proving (2). This proof does not
require an unproved extension property for ordinary submodules of G.

## What the finite data would provide

For the inclusion i:N_0->N define the covariant functor

    F_i(X)=im[Hom_A(N,X) --restriction--> Hom_A(N_0,X)],

and let t_i(X) be the sum of the images of the maps in F_i(X).
Equivalently, t_i(X) is the image of the evaluation map
N_0 tensor_k F_i(X)->X. These definitions apply to finite and infinite
modules. Equations (1)--(2) give

    dim_D F_i(G)=1,             t_i(G)=G.                    (3)

If a nonzero finite module X satisfies

    dim_k F_i(X)=1,             t_i(X)=X,                    (4)

then X is a brick and dim_k X<=dim_k N_0. Indeed, postcomposition
makes every endomorphism of X act on the one-dimensional space F_i(X).
If this action is multiplication by lambda, evaluation and t_i(X)=X
make the endomorphism itself lambda times the identity. A nonzero map
spanning F_i(X) is surjective N_0->X, giving the dimension bound.

Infinitely many isomorphism classes satisfying (4) would therefore
give brick continuity in dimension at most r dim_k A. However, (3)
does not imply that there are infinitely many such finite classes.
The next example proves this even with actual inclusions
N_0 subset N subset G and with both N_0 and N finite bricks.

## The generic Weyl brick

Work over k=C. Let D be the division ring of fractions of

    k(t)[p;d/dt],             p t-t p=1.

The skew-polynomial division algorithms give its Ore division ring.
In particular the monomials t^a p^b in its Weyl polynomial subalgebra
are k-linearly independent. Let A be the three-arrow Kronecker path
algebra, with a,b,c:1->2, using right-module traversal-order conventions.
Define G by putting D at both vertices and using the k-linear maps

    a=Id,             b=L_p,             c=L_t,              (5)

where L denotes left multiplication. They commute with right
multiplication by D.

An A-endomorphism has the same map on the two vertices, by a=Id,
and that map commutes with L_p and L_t. It therefore commutes with
left multiplication by k(t)[p;d/dt] and by the inverses of its nonzero
elements, hence with L_d for every d in D. Such a map is exactly
right multiplication by its value at 1. Consequently End_A(G)=D^op.
The module G is infinite-dimensional over k and has endolength two,
so it is a generic brick.

Its endomorphism division ring is not finite-dimensional over its
centre. Otherwise L_p and L_t on the finite-dimensional central vector
space D would have commutator Id, contradicting the characteristic-zero
trace identity. This is the same division-ring mechanism as in the
[earlier three-arrow example](2026-09-10-210944-commutative-generic-bricks-and-exact-endolength.md).

## Two finite submodules

Inside G take N with source and target spaces

    N_1 = span_k{1,p,t,tp},
    N_2 = span_k{1,p,t,tp,p^2,tp^2,t^2,t^2p}.                 (6)

These spaces are preserved by the three required arrow maps from
N_1 to N_2, using p(tp)=tp^2+p and pt=tp+1. Let

    (N_0)_1=k1,             (N_0)_2=span_k{1,p,t}.            (7)

Then N_0 subset N subset G, N_0 is the first projective of A,
and N_0 D=G.

Here is a presentation which also fixes F_i explicitly. At the source
of N write z=1, u=p, v=t, w=tp. The target is generated by their
twelve arrow images, subject exactly to the four independent relations

    a(u)=b(z),
    a(v)=c(z),
    a(w)=c(u),
    b(v)=a(w)+a(z).                                         (8)

These relations hold in (6). They are independent, and the eight
remaining target vectors are independent by the displayed Weyl
monomials. Thus (8) is the full presentation, not just a list of
necessary relations.

Every map N->G is determined by z's image d. The first three equations
force the images of u,v,w to be pd,td,tpd. The fourth is then pt d=
tp d+d, which holds. Thus

    Hom_A(N,G) -> Hom_A(N_0,G)

is an isomorphism of right D-lines. In particular this example has
the stronger property that all of Hom_A(N,G) has D-dimension one.

Both finite modules are bricks. For N_0 this follows from its projective
presentation. An endomorphism of N, composed with N subset G, is
right multiplication by d as above. Since it preserves N_1, we have
d in span{1,p,t,tp}. The condition td in N_1 kills the coefficients
of t and tp in d; the condition pd in N_1 then kills the coefficient
of p. Hence d lies in k and End_A(N)=k.

## The finite rank-one realization is unique

Under Hom_A(N_0,X)=X_1, the space F_i(X) consists exactly of the
vectors z in X_1 for which u,v,w in X_1 solve (8). Suppose X is
nonzero and satisfies (4). Then

    X_1=F_i(X)=kz,       X_2=span{a(z),b(z),c(z)}.

Write u=alpha z, v=beta z and w=gamma z. The first two equations
in (8) give b(z)=alpha a(z) and c(z)=beta a(z). The third and fourth
give, respectively,

    gamma a(z)=alpha beta a(z),
    alpha beta a(z)=(gamma+1)a(z).

It follows that a(z)=0, then b(z)=c(z)=0, and X_2=0. Hence X is
the ordinary source simple S_1. Conversely S_1 satisfies (4).

We have proved the all-dimensional classification

    {nonzero finite X satisfying (4)} / isomorphism = {S_1}. (9)

Thus (3) is not a valid specialization argument for producing a
finite brick family satisfying the same finite Hom condition. The
obstruction is not an absence of ordinary finite points: there is one,
but it is the wrong kind of point for the intended family conclusion.
Allowing a different finite Hom witness or dropping condition (4)
is a different strategy and is not excluded by this example.
Indeed, for this same G one can take N=N_0: already
Hom_A(N_0,G)=G_1=D. With that smaller witness, the thin modules
displayed below satisfy (4). Thus this example specifically does not
exclude a family-extraction theorem for a suitably chosen minimal
witness.

The algebra A itself is brick-continuous. For example its thin modules
(a,b,c)=(1,lambda,0) form an infinite semibrick. They do not satisfy
(4) for the larger witness (6). Accordingly (9) refutes only the proposed
inference concerning this finite witness, not the generic-brick conjecture
or any campaign node.

## Finite verification

The [closed QPA check](../../../results/brick-conjectures/generic-hom-capture.md)
verifies the explicit rational matrices for N_0, N and their inclusion:
the dimensions are (1,3), (4,8); the inclusion kernel is zero and its
cokernel has dimension (3,5); both endomorphism spaces have dimension
one; Ext^1_A(N,N) has dimension 17. Scalar extension to C preserves
these Hom, kernel and Ext calculations. The End assertion also has
the preceding independent proof. The Ext value agrees with the
hereditary Euler calculation 1-(4^2+8^2-3*4*8)=17.

The computation does not represent D, test infinite modules, or prove
(9). Those assertions have the separate arguments above.

## Literature check and canonical implications

A September 23 forward-citation check of Mousavand--Paquette,
arXiv:2209.05696v2, completed both enabled providers: Semantic Scholar
returned nine citing works and OpenAlex one, with nine after merging.
Successful pagination is not a guarantee of universal citation coverage.
No full resolution was identified among the returned works.

The latest source of Bautista, Perez and Salmeron,
*On generic bricks over tame algebras*,
[arXiv:2408.16127v2](https://arxiv.org/abs/2408.16127v2), was also checked.
In `references/items/arxiv/2408.16127v2/source/genbricks_up.tex`, lines
242--260 impose tameness and give the rational realization; lines
701--716 impose tameness in the reduction to the minimal ditalgebra.
Thus that reduction does not establish a rational realization for an
arbitrary division-ring generic brick. The file's finite-dimensional
family equivalence at lines 284--296 is explicitly a tame assertion.

Equations (1)--(4) give a finite Hom description available for every
generic brick. Equation (9) closes the naive family-extraction step
from that description, even for inclusions of finite bricks. Record
this as a route obstruction, not a new resolved node. The full
generic-brick three-way equivalence and the campaign goal remain open.
