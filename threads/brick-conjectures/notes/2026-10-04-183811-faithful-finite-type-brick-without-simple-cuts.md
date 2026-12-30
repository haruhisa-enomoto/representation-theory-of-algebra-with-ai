# A faithful finite-type brick with no brick simple cut

Date: 2026-10-04T18:38:11+09:00
Agent: /root/brick_nogap_structure (construction and proofs); /root/brick_nogap_search (exact census); Codex /root (deformation proposal and integration)
Status: proved/agent, with verified-computationally finite census over F₅; not independently audited or owner-checked

## Algebra and faithful brick

Use right modules, row-action matrices, and traversal-order products. The
vertices, in matrix dimension-vector order, are (0,c,e,b). The arrows are

    x:0->0, u:c->0, v:0->e, w:c->b,

and the relations are x^2=0 and xv=0. The algebra A has basis

    e0, ec, ee, eb, x, u, ux, v, w, uv.

In particular dim A=10 and rad(A)^3=0.

Define M of dimension vector (3,2,1,1) by

    x = [[0,0,1], [0,0,0], [0,0,0]],
    u = [[1,0,0], [0,1,0]],
    v = [[1], [1], [0]],
    w = [[0], [1]].

Write M_0=k d1 + k d2 + k a. Thus x sends d1 to a, u embeds M_c as
k d1+k d2, v is the functional (1,1) on this plane and kills a, and w is
the functional (0,1) on M_c. The relations hold in every characteristic.

The centralizer of x on M_0 consists exactly of matrices

    F0 = [[r,s,j], [0,z,h], [0,0,r]].

Compatibility with u forces j=h=0 and Fc=[[r,s],[0,z]]. Compatibility
with v gives z=r+s and the scalar at e equal to z. Compatibility with w
then gives s=0 and the scalar at b equal to z. Hence all endomorphisms are
scalar: End_A(M)=k. This calculation is valid over every field.

Faithfulness can be checked block by block in the displayed algebra basis.
The actions of e0 and x are linearly independent. In the c->0 block, u and
ux are linearly independent. Every other occupied block is one-dimensional
and acts nontrivially, including uv=(1,1). Distinct source-target blocks
cannot cancel, and all vertex spaces are nonzero. Thus ann_A(M)=0.

The top and socle are

    top M = S_c^2,       soc M = S_0 + S_e + S_b.

Indeed u already spans the d-plane and x supplies a, while v and w are
surjective. At vertex 0, the common kernel of x and v is precisely k a;
the injectivity of u rules out a socle at c.

## Every codimension-one submodule is a nonbrick

Every such submodule N has N_c=L for a line L=k(p,q) in M_c, and agrees
with M at all other vertices. This follows also from the displayed top:
every simple quotient is S_c and its kernel contains rad M.

At vertex 0 define

    E0 = [[0,0,q], [0,0,-p], [0,0,0]],

and take zero maps at c,e,b. This is a nonzero endomorphism of N. It
commutes with x, is killed by v, and kills the image of u restricted to L,
since (p,q,0)E0=0. Also E0^2=0. Thus End(N) is not k, for every line L,
over every field.

Moreover, for L=k(1,t) with t not equal to 0 or -1, this N is faithful
and indecomposable. Its matrices are the same x,v as above, with

    u_N=[[1,t,0]],       w_N=[[t]].

Its actions of u,ux are independent, while uv=1+t and w=t are nonzero;
the same block argument therefore proves faithfulness. Applying the
centralizer calculation above now gives exactly

    F0 = lambda I3 + eta [[0,0,t], [0,0,-1], [0,0,0]],

with scalar lambda at each other vertex. To see this directly, u_N F0
=lambda u_N gives r=lambda, s+t z=t lambda and j+t h=0, while
compatibility with v gives z=r+s. Since 1+t is nonzero, s=0 and z=r;
compatibility with w gives the remaining scalar. Thus

    End_A(N) is isomorphic to k[epsilon]/(epsilon^2).

It is local, so N is indecomposable, but N is not a brick. Over F5 one can
take t=1. Over every algebraically closed field a permissible t exists;
in characteristic two choose t outside {0,1}.

This refutes the assertion that every faithful indecomposable codimension-
one submodule of a brick in finite representation type is a brick. Passing
to the opposite algebra and dual modules gives the corresponding faithful
indecomposable simple-quotient counterexample.

## Every simple-socle quotient is a nonbrick

The three nonisomorphic simple summands in soc M each occur once. Therefore
there are exactly three simple kernels to consider.

* In M/S_0 the loop acts by zero, u identifies the two two-dimensional
  spaces, and the two functionals v=(1,1), w=(0,1) are independent.
  Endomorphisms preserve both functional lines, and End(M/S_0)=k x k.
* In M/S_e, compatibility with u and x gives the matrices F0 above with
  j=h=0; compatibility with w forces s=0. Thus F0=diag(r,z,r), with r,z
  independent, and End(M/S_e)=k x k.
* In M/S_b, the only remaining constraint is z=r+s. The endomorphism
  algebra maps isomorphically to k x k by its two characters (r,r+s).

Consequently M has no brick submodule or quotient of codimension one.
This is an all-field matrix assertion, independent of the finite-type
certificate. With representation-finiteness supplied below it refutes
universal brick accessibility in finite type.

## Every local cut margin is zero

The minimal projective cover is P_c^2 -> M, sending its generators to d1
and d2. The projective P_c has basis ec,u,ux,uv,w. The kernel of the cover
has basis ux in the second copy, uv in the first copy minus uv in the
second, and w in the first. These vectors generate respectively S_0,S_e,
and S_b. Hence

    Omega M = S_0 + S_e + S_b = soc M.

The injective envelope is I_0+I_e+I_b. Its dimension vector is (3,4,1,1).
The natural embedding of M is an isomorphism at 0,e,b; at 0 its three
coordinate functionals can be chosen as a*, a* after x, and v, which are
linearly independent. At c the embedding has rank two in a four-dimensional
space. Its cokernel is S_c^2, and S_c is injective because c is a source.
Thus

    Omega^- M = S_c^2 = top M,       id M=1.

It follows directly that

    dim Hom(S_i,M)=dim Ext^1(M,S_i),
    dim Hom(M,S_i)=dim Ext^1(S_i,M)

for every vertex i. In particular no strict inequality in Claim 63 occurs.
This refutes the proposed universal local-inequality premise, while leaving
Claim 63 itself untouched.

The injective resolution also proves Ext^1(M,M)=0: Hom(M,I_0+I_e+I_b)
has dimension 3+1+1=5, Hom(M,I_c^2) has dimension 2*2=4, and the kernel
of the map between them is End(M), of dimension one. The map is therefore
surjective. Here S=5 and T=4. The minimal-presentation identities give

    dim Hom(M,tau M)=2, dim Hom(tau^- M,M)=0, U=V=0.

Finally pd M is infinite: Omega S_0=S_0+S_e, as seen from the basis
e0,x,v of P_0, and S_0 is not projective. It is a summand of Omega M.

## Finite-type scope and transport

The [exact certificate and replay](../../../results/brick-conjectures/faithful-inaccessible-brick.md)
give a complete census over F5 with 57 indecomposables, 17 bricks, and split
endomorphism residues. The [split-census transport](2026-10-04-163515-field-transport-and-finite-field-brick-cuts.md)
gives representation-finiteness over the algebraic closure of F5.

The established fixed-ray-category transport in Claim 67 also upgrades this
particular finite-type result to every algebraically closed characteristic.
The required fixed ray model is explicit: use the ten displayed paths as
nonzero morphisms, with monomial multiplication. The only nonscalar local
corner is k[x]/(x^2); the only two-dimensional off-diagonal block is
span(u,ux), cyclic under x; all other nonzero off-diagonal blocks are
one-dimensional. These are precisely the uniserial corner/bimodule
conditions for the associated distributive ray category, and the algebra
is its standard linearization over each field. No field-dependent scalar
or relation occurs. Apply the finite-ray-category local representation-type
transport already established in Claim 67 from Bongartz arXiv:1301.4088v2,
source lines 1305-1312. This is use of an existing source input, not a new
census or a new proof audit.

## Scope: brick dimension no-gap is not refuted

There is an explicit faithful dimension-six brick B over the same algebra:

    dimvec B=(2,2,1,1),
    x=[[0,1],[0,0]], u=I2, v=[[1],[0]], w=[[0],[1]].

These matrices satisfy x^2=xv=0. Commutation with x gives [[r,s],[0,r]],
and compatibility with w forces s=0; u and v then identify all scalar
endomorphisms. The path-basis block test again proves faithfulness. Thus B
supplies the dimension immediately below dim M=7, although it is not a
simple cut of M. The census gives brick dimensions
exactly 1 through 7, and faithful brick dimensions 5,6,7.

This example therefore closes three proposed shortcuts, not the full target:
universal brick accessibility, universal strict local Hom/Ext cut inequalities,
and preservation of brickness by faithful indecomposable simple cuts.

## The nonbrick quotient is a degeneration of dimension-six bricks

There is also an explicit deformation. Keep dimension vector (2,2,1,1) and set

    u=I2, v=[[1],[1]], w=[[0],[1]],
    x_z = z [[1,-1],[1,-1]]       (z in k).

The rank-one matrix inside this expression squares to zero and annihilates
v, in every characteristic. Thus these are A-modules B_z. At z=0 one gets
exactly M/S_0.

For z nonzero, an endomorphism has a common matrix F at 0 and c, and
satisfies Fv=mu v, Fw=nu w. These two independent vectors diagonalize its
description. The displayed nilpotent sends w to -v and sends v to zero;
commutation with it forces mu=nu. Hence End(B_z)=k. The path-basis block
test also proves faithfulness for z nonzero.

The two-scalar automorphisms of B_0 rescale the off-diagonal map from w to
v by an arbitrary nonzero factor. Using the same automorphism at 0 and c
and the corresponding scalars at e and b shows that all B_z with z nonzero
are isomorphic. Consequently M/S_0 lies in the orbit closure of a faithful
dimension-six brick. This supplies an explicit instance of replacement by
a brick with the same dimension vector as a nonbrick simple cut; it does
not assert that such a replacement always exists.

## The additional endomorphism appears under pushdown

The example also makes the earlier covering obstruction explicit. Give c
degree zero, the d-plane at vertex 0 degree one, the a-line at vertex 0
degree two, e degree two, and b degree one. All arrows have degree one.
The support of the graded lift is the hereditary D5 quiver

    c -> d -> a,       d -> e,       c -> b.

Its two vertices d,a both project to vertex 0 of A. The lifted M has
dimensions (2,2,1,1,1) in this five-vertex description. The lifted generic
submodule N has dimensions (1,2,1,1,1) and is a brick: the two independent
functionals d->a and d->e diagonalize the description of an endomorphism at
d; the incoming line L avoids both kernels, forcing their scalars to agree.
The nonzero map c->b identifies the remaining scalar.

After pushdown, N gains precisely the previously displayed square-zero
endomorphism from the d-plane to the a-line. It has degree one and is not
an endomorphism of the graded lift. Thus even a faithful brick simple cut
on a hereditary Dynkin support can become a faithful indecomposable
nonbrick after pushdown. The ordinary degree-zero endomorphisms are scalar,
and the full endomorphism algebra has this one additional homogeneous
direction, as calculated above.

## Canonical implications

Universal brick accessibility and universal positivity of a local or weighted
cut margin are refuted in representation-finite radical-cube-zero algebras
over every algebraically closed field. The local implication in
[Claim 63](../CLAIMS.md#63-a-local-hom-and-ext-inequality-gives-a-brick-simple-cut)
remains valid. The fixed-ray-category transport used for the all-characteristic
statement is [Claim 67](../CLAIMS.md#67-finite-ray-category-models-reduce-brick-no-gap-across-characteristics).

Mousavand's dimension no-gap question remains open: the faithful brick B
explicitly supplies the missing dimension for this M. The deformation shows
how a nonbrick simple quotient can be replaced by a brick of the same
dimension vector in this example. A general replacement theorem is not
established. No publication novelty claim is made.
