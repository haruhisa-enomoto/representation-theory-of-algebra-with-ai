# There are no two-generator canonical Weyl labels

Date: 2026-11-11T03:40:38+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let k be algebraically closed of characteristic zero and let A have
vertices 0,1,2, three arrows t_i,x_i,y_i from i-1 to i, and relations

    t_1 x_2 = x_1 t_2,
    t_1 y_2 = y_1 t_2,
    x_1 y_2 - y_1 x_2 = t_1 t_2.

Modules are right modules, with paths in traversal order. A canonical
label means a member of either canonical brick semibrick of a bicompact
torsion pair. Such labels have open orbits by Claim 97.

**Theorem.** No canonical label generated at vertex 0 has top S_0^2.
Consequently, each boundary of a hypothetical bicompact pair in the
crossed Weyl interval has a label with at least three top generators.

The earlier [parity reduction](2026-11-11-031800-parity-and-the-weyl-boundary-annihilator.md)
annihilated t_1t_2 on a two-generator label. The present argument excludes
that label altogether. It does not exclude three or more generators or
settle the crossed interval.

## 1. Symmetry reduces the first kernel to five possibilities

Suppose D is such a label, put V=D_0, and use its projective cover

    P_0 tensor V -> D,       dim V=2.

Write its kernel as (0,K_1,K_2), with

    K_1 subset H_1 tensor V,   K_2 subset H_2 tensor V,
    K_1 H_1 subset K_2,
    H_1=kt direct-sum W,      W=kx+ky,
    H_2=span(t^2,tx,ty,x^2,xy,y^2).

Section 3 of the parity note constructs a compatible sl_2 action on D
and shows that its action on V is the standard two-dimensional one.
The trivial alternative would force a single top degree and contradict
the scalar-top theorem. Its Cartan weights differ by two. Sections 1
and 3 of that note also show that translations x->x+at and y->y+bt
act projectively trivially on V. Therefore K is invariant under the
natural translations on P_0 with trivial action on V.

The infinitesimal sl_2 action lifts to the cover by acting naturally on
P_0 and by its standard action on V; the cover map intertwines these
actions. Identify V with W and write its basis as e_x,e_y. Then

    H_1 tensor V = tV direct-sum Sym^2(W) direct-sum Lambda^2(W).

The three summands have dimensions 2,3,1 and are pairwise nonisomorphic
irreducible sl_2 modules. Thus an invariant subspace is a sum of a subset
of them. This can also be seen by projecting with the Casimir operator,
whose three eigenvalues are distinct in characteristic zero.

The three-dimensional summand is spanned by

    x e_x,  x e_y+y e_x,  y e_y,

and the one-dimensional summand by q=x e_y-y e_x. Differentiating either
summand along the translations produces all of tV. Hence K_1 is one of

    0;  tV;  tV+Lambda^2(W);  tV+Sym^2(W);  H_1 tensor V.       (1)

This uses both the sl_2 action and the translations; torus weights alone
would leave additional subspaces.

## 2. The dimension test for a family of quotients

We will use the following elementary observation. Fix K_1 and let K_2
vary in a Grassmannian of subspaces containing K_1H_1, with fixed
dimension. The quotients of P_0 tensor V form a flat family of modules.
Two such quotients are isomorphic exactly when their kernels are carried
to each other by an automorphism of P_0 tensor V. Indeed an isomorphism
lifts to the projective covers and its lift is invertible on the top.
Here

    Aut_A(P_0 tensor V)=GL(V).

Scalars fix every kernel, so each orbit has dimension at most three.
If D has an open representation orbit, its isomorphism locus in this
Grassmannian must be open: locally choose frames for the universal
quotient to obtain a morphism to the representation variety. Thus an
irreducible Grassmannian of dimension greater than three cannot contain
an open-orbit quotient when its isomorphism locus is one GL(V)-orbit.

We apply this only when K_1 is 0 or tV, both preserved by all of GL(V).

If K_1=0, set c=dim D_2. The Grassmannian has dimension c(12-c).
For 0<c<12 this is at least eleven. The two remaining quotients are
P_0^2 and (P_0/rad^2 P_0)^2; neither is a brick. This excludes K_1=0.

If K_1=tV, all t-monomials in H_2 tensor V are killed. The remaining
space is

    Sym^2(W) tensor V = Sym^3(W) direct-sum W,

with irreducible summands of dimensions four and two. Invariance of
K_2 permits only c=0,2,4,6. For c=2 or 4 the Grassmannian dimension is
c(6-c)=8, so the dimension test excludes an open orbit. For c=0 or 6
the module is a direct sum of two identical cyclic modules. This
excludes K_1=tV.

## 3. The alternating relation gives a deformable module

Suppose K_1=tV+Lambda^2(W). Multiplying q by x,y removes precisely the
two-dimensional W summand in Sym^2(W) tensor V. Thus the remaining
degree-two space is Sym^3(W), and its invariant quotients have dimension
zero or four.

If D_2=0, keep x_1,y_1 fixed and replace t_1=0 by a scalar parameter
times any nonzero map V->D_1. All second-arrow maps are zero, so this is
a family of A-modules. Every nonzero parameter gives a module with a
nonzero t_1-map, whereas D has t_1=0. Thus D has no open orbit.

For D_2=Sym^3(W), the module is

    W -> Sym^2(W) -> Sym^3(W),

with x,y acting by multiplication and t acting by zero. We give an
explicit deformation of this module inside the same representation
variety.

Let

    H=k<x,y,t>/(xy-yx-t^2, tx-xt, ty-yt),

graded with all three generators in degree one. It is the Ore polynomial
ring k[t,x][y;delta], where delta(x)=-t^2 and delta(t)=0: the normal
monomials t^a x^b y^c give a basis. Comparing leading y-coefficients
shows that H is a domain. For z in k put l_z=t+zx and take the right
module H/l_zH, restricted to its homogeneous degrees 1,2,3.

Multiplication by l_z is injective on every H_d. Hence these restricted
modules form a vector-bundle family of constant dimension (2,3,4), and
the fibre at z=0 is D. In the fibre at z!=0,

    [x]t = -z[x^2] != 0.

For the inequality, if x^2=(t+zx)(at+bx+cy), coefficient comparison in
the PBW basis first gives a=c=b=0 and then the impossible x^2 coefficient
1=0. Thus each nonzero fibre has nonzero t_1, so is not isomorphic to D.
An open orbit would pull back to an open neighborhood of zero in this
affine line, which is impossible. This excludes the alternating case.

## 4. The other two kernels

If K_1=tV+Sym^2(W), multiplication of its symmetric generators by x,y
spans all of Sym^2(W) tensor V. Explicitly the resulting vectors span

    x^2 e_x, xy e_x, y^2 e_x, x^2 e_y, xy e_y, y^2 e_y.

Thus D has dimension (2,1,0), with t_1=0. Varying t_1 while keeping the
first x,y maps fixed again gives nonisomorphic nearby modules, since
there are no second-arrow maps. Its orbit is not open.

Finally K_1=H_1 tensor V gives D=S_0^2, which is not a brick. These
cases exhaust (1), proving the theorem.

## Canonical implications

The invariant-projective criterion in Claim 174 already forces a label
with at least two top generators on each boundary of the crossed
interval. All nonordinary labels there are generated at vertex 0.
The theorem raises that lower bound to three on each boundary.

The single-parity annihilator alternative remains valid: either the
counterexample restricts to A/(t_1t_2), or some label has both top
parities. Neither that quotient nor the labels with at least three
generators are settled here. The full network goal remains open.
