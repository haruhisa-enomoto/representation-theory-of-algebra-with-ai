# Generic brick families preserving simple perpendiculars

Date: 2026-09-23T01:03:28+09:00
Agent: /root
Status: proved/agent

Let A be basic finite-dimensional over an algebraically closed field k
of arbitrary characteristic. Modules are left modules. Let G be a
generic brick, D=End_A(G)^op, and write

    T=supp(top G),       S=supp(soc G).

These are sets of ordinary simple types, with primitive idempotents
e_i. The radical and socle are stable under D, so all the vertex
spaces used below are right D-spaces. We strengthen
[the preceding vertex theorem](2026-09-23-003700-vertex-conditions-on-generic-bricks.md).

## Statement

Assume any one of the following:

1. dim_D e_i G=1 for every i in T union S;
2. dim_D e_i G=1 and G=A(e_i G) for some i;
3. dim_D e_i G=1 and G has no nonzero A-submodule killed by e_i,
   for some i.

Then A has an infinite semibrick {X_lambda} of one common k-dimension
d, with 2 <= d <= dim_k A, such that

    supp(top X_lambda) subset T,
    supp(soc X_lambda) subset S.                                 (1)

In particular, every vanishing Hom(G,S_i)=0 or Hom(S_i,G)=0 for an
ordinary simple S_i holds with X_lambda in place of G. These are
simultaneous conditions for all ordinary simples.

In case 1, the components away from T union S may have arbitrary
D-dimension. The resulting finite modules have square-free top and
socle. More precisely, if A_0=A/ann_A G and e is the idempotent on
T union S, then eA_0e is a hereditary bipartite algebra whose
underlying multigraph contains a cycle. Its cycle family lifts to
the required A-semibrick.

Cases 2 and 3 retain the sharper bounds from the preceding note,
respectively dim_k P_i-1 and dim_k Q_i-1, where P_i and Q_i are
defined below. There is no restriction on the centre of D.

This is a sufficient-condition theorem, not the full generic-brick
conjecture. The simple modules in the Hom statement cannot be replaced
by arbitrary finite modules, as the final section explains.

## Intermediate extension for arbitrary modules

We use the construction from
[the corner note](2026-09-10-215114-corners-and-top-socle-supports.md),
including its arbitrary-module version. Here are the points needed
for the present proof.

For a vertex idempotent e and B=eAe, put

    E(M)=eM,
    L(V)=Ae tensor_B V,
    R(V)=Hom_B(eA,V),
    c(V)=image(L(V) -> R(V)).

The displayed map restricts to Id_V. The functor c is fully faithful,
and its image consists of modules having no nonzero submodule or
quotient killed by e. Indeed, the counit L(eM)->M and unit M->R(eM)
are respectively surjective and injective under these conditions.
Their composite is the map defining c. A morphism between two
c-images with zero restriction has image killed by e and is zero;
every B-map lifts functorially through c.

Every nonzero A-module has a simple submodule and a simple quotient,
even when it is infinite-dimensional: use the nilpotence of rad A
and the semisimplicity of its socle and top. Consequently the image
condition on M is equivalent to its top and socle having only simple
types belonging to e. Each ordinary simple S_i for i in e is itself
c(S_i). Full faithfulness therefore also identifies Hom to and from
these simples. In particular, c preserves their top and socle
multiplicities and introduces no deleted simple type in either.

If G is in this image, eG is again a generic brick with endomorphism
ring End_A(G). Its D-dimension is finite. It is infinite-dimensional
over k, because otherwise G=c(eG), a quotient of L(eG), would be
finite-dimensional. No exactness of c is used.

## The corner on the top and socle is hereditary in case 1

First, T and S are disjoint. A common simple type would give a
nonzero composite G -> S_i -> G of finite-dimensional image, hence a
nonzero noninvertible endomorphism of the infinite brick G.

Pass to A_0=A/ann_A G. This does not change top or socle supports,
Hom spaces, or the division ring. The algebra A_0 is again basic
after omitting zero primitive images. For e on T union S, set

    B=eA_0e,       H=eG,       J_B=rad B.

The preceding section gives G=c(H), End_B(H)=End_A(G), and the same
top and socle supports T,S. The B-module H is faithful: an element
b=ebe killing H kills G and is therefore zero in A_0.

For t in T the component e_t H has D-dimension one and its top is
nonzero. Hence e_t J_B H=0. Faithfulness implies e_t J_B=0. For
s in S, the nonzero socle of the D-line e_s H is the entire line,
so J_B e_s H=0 and faithfulness gives J_B e_s=0. It follows that

    J_B = e_S J_B e_T,       J_B^2=0.                            (2)

Thus B is the path algebra of a bipartite quiver with all arrows
from T to S. There are no paths of length two, so there are no
relations among the chosen radical-basis arrows.

Every arrow acts nontrivially on H, by faithfulness, and is an
isomorphism between right D-lines. If the underlying multigraph
were a forest, bases could be chosen successively along each tree
so that every arrow acts as Id_D. Then H would be V tensor_k D
for a finite-dimensional B-module V. Since H is infinite-dimensional,
D is infinite-dimensional over k. Applying a nonzero proper k-linear
projection to its D-factor would be a noninvertible B-endomorphism
of H, a contradiction. Therefore the multigraph has a cycle;
parallel arrows count as a cycle of length two.

Choose a cycle with no repeated vertices. At its vertices put k,
give all but one cycle arrows scalar 1 and the last scalar lambda
in k^*, and set all other vertex spaces and arrow maps to zero.
Call the resulting B-module Y_lambda. A map between two such modules
has one common scalar along the spanning tree obtained by deleting
the distinguished edge. The remaining edge shows

    End_B(Y_lambda)=k,
    Hom_B(Y_lambda,Y_mu)=0 for lambda != mu.

Their tops lie in T and their socles in S, both square-free.
Intermediate extension to A_0 and inflation to A preserve this
semibrick and these boundary multiplicities. If T_0 is the set of
cycle sources, the projective cover of Y_lambda has one copy of
B e_t for t in T_0. Applying L and taking its image gives an
epimorphism

    direct-sum_(t in T_0) A_0 e_t -> c(Y_lambda).

Thus all these modules have dimension at most dim_k A_0 <= dim_k A.
An infinite subfamily has one common dimension vector. This proves
case 1, including (1), without a classification of hereditary algebras.

## Quotients cogenerated by a prescribed set of vertices

For cases 2 and 3 we use the division-ring descent lemma proved in
the preceding note: if a finite module N has finitely many actual
submodules, every left A, right D submodule of N tensor_k D is
N_0 tensor_k D. Its proof applies to any vertex corner as well.

Let e be any vertex idempotent, B=eAe, and P any finite A-module.
For each B-submodule V of eP define

    alpha_V : P -> R(eP/V),
    K_V = ker alpha_V,

where alpha_V is adjoint to the quotient eP -> eP/V. Then

    eK_V=V,
    P/K_V embeds in R(eP/V).                                     (3)

In particular the quotients P/K_V have no nonzero submodule killed
by e. Conversely, if P/K has that property, its unit into R(e(P/K))
is injective, and K=K_(eK). This gives a bijection between submodules
of eP and such quotient kernels in P.

The construction commutes with extension by D. For a finite
B-module W,

    R(W tensor_k D) ~= R(W) tensor_k D:

Hom_B(eA,-) is the kernel of finitely many k-linear equations, and
tensoring with D over k is exact. The same applies to the kernel
defining K_V. This statement concerns the additional right D-action;
it does not assume that D is commutative.

## Preserving the socle condition in case 2

Put

    P_i=Ae_i / Ae_i rad(e_i A e_i).

As in the preceding note, e_i P_i=k, every nonzero quotient of P_i
is a brick, and distinct quotient kernels of one dimension vector
give pairwise Hom-orthogonal quotients. Choosing a D-basis of e_i G
gives an epimorphism P_i tensor_k D -> G.

Let e be the idempotent on S=supp(soc G). The module G has no
nonzero submodule killed by e. Suppose eP_i had finitely many
B-submodules. Write K for the kernel of the displayed epimorphism.
The descent lemma gives

    eK=V tensor_k D

for some V subset eP_i. By (3) and its compatibility with D,
K=K_V tensor_k D. This would make

    G ~= (P_i/K_V) tensor_k D,

contradicting the brick assumption by the k-linear projection argument.
Hence eP_i has infinitely many B-submodules V.

The kernels K_V are all distinct by (3). Choose infinitely many of
one dimension vector and take X_V=P_i/K_V. They form a semibrick,
have top S_i, and have socle supported on S. Since G=A(e_i G), its
top is supported on i as well, so (1) follows. Discarding the possible
zero kernel and zero quotient gives the sharper bound
d <= dim_k P_i-1.

## Preserving the top condition in case 3

Put

    Q_i=Hom_k(e_i A / rad(e_i A e_i)e_i A,k).

The preceding note embeds G into Q_i tensor_k D. The finite module
Q_i is cogenerated by e_i Q_i=k; all its nonzero submodules are
bricks, and distinct submodules of one dimension vector are mutually
Hom-orthogonal.

Let f be the idempotent on T=supp(top G). Then G=A(fG), by
nilpotence of rad A. If the fAf-module fQ_i had finitely many
submodules, the descent lemma would give fG=V tensor_k D for a
submodule V of fQ_i. It would follow that

    G=A(fG)=(AV) tensor_k D,

again impossible for an infinite brick. Therefore fQ_i has infinitely
many submodules V. The modules X_V=AV subset Q_i are distinct,
since fX_V=V. They have top supported on T and socle supported at i,
which is the socle support of G. Selecting an infinite subfamily of
one dimension vector proves (1), Hom-orthogonality, and
d <= dim_k Q_i-1. This uses only duality on the finite module defining
Q_i, not the k-dual of the infinite module G.

## Why arbitrary finite Hom conditions remain different

The [matched Weyl controllers](../../brick-semibrick-bicompact/notes/2026-09-08-083522-weyl-localization-controller-obstruction.md)
already rule out extending (1) to arbitrary finite test modules on
both sides. We restate the obstruction using that note's right-module
convention; passage to the opposite algebra gives the left-module form.

In characteristic zero take the four-vertex algebra with arrow pairs
(e1,x1),(e2,y2),(e3,x3), and relations

    x1 e2 e3 - e1 e2 x3 = 0,
    x1 y2 e3 - e1 y2 x3 - e1 e2 e3 = 0.

For the projective maps sigma_i induced by e_i, put

    M = direct-sum coker(sigma_i),
    N = direct-sum ker(nu sigma_i).

The identities in the linked note hold for arbitrary modules X:
Hom(M,X)=0 means the three selected arrow maps are injective, and
Hom(X,N)=0 means they are surjective. For the latter identity,
projective-injective Nakayama duality uses the full k-linear dual of
Hom(sigma_i,X), which is exact for arbitrary vector spaces.

Let D_0 be the Weyl quotient division ring, with yx-xy=1. Put D_0
at each vertex and use selected arrows Id and remaining arrows
L_x,L_y,L_x. Traversing x1 then y2 composes L_y after L_x, so the
displayed second relation acts as L_(yx-xy)-Id=0. These maps define
a generic brick G_0 of endolength
four: its endomorphisms are exactly right multiplications by D_0,
since x,y generate D_0 as a division ring. Thus

    Hom(M,G_0)=0=Hom(G_0,N).

There is no nonzero finite-dimensional X satisfying both conditions.
The selected arrow isomorphisms identify all vertex spaces, and the
second relation becomes a commutator equal to the identity. Taking
traces gives dim_k X_i=0 in characteristic zero.

The linked proof also gives nonzero Hom(M,N), so these particular
controllers do not define an Asai counterexample. Their role here is
to delimit the transfer theorem: it preserves ordinary-simple Hom
vanishings, not all finite-module vanishings satisfied by G.

## Canonical implications

Strengthen Claim 49 rather than adding another catalog entry. Thinness
is now required only on top and socle types. In all three cases the
finite family preserves every Hom vanishing involving ordinary simples.
The hereditary corner in case 1 replaces the longer chordal argument
when continuing this route; the earlier proof remains valid.

A brick-discrete generic witness must have D-dimension at least two at
some top or socle vertex and avoid the single-vertex generation and
cogeneration conditions. Handling the remaining vertex multiplicities,
or transporting arbitrary finite-controller vanishings under additional
hypotheses, is still open. No full campaign target is settled.

This checkpoint is symbolic and creates no new computation or data file.
