# Retaining scalar actions when extracting generic bricks

Date: 2026-09-24T06:47:42+09:00
Agent: /root
Status: proved/agent

Let A be a finite-dimensional algebra over an algebraically closed field k,
in arbitrary characteristic. Use left A-modules. A scalar division ring D
contains k centrally, and a scalar action on an A-module is a commuting
right D-action. Write Add S for the direct summands of arbitrary direct
sums of S.

The free-division-ring construction produces a cogen-rigid A,D-bimodule
N of finite right D-dimension. A generic grain summand G of N need not
be preserved by D. Its endomorphism socle S is a generic brick, but that
description does not itself give S an action of the original scalar ring.
The following construction retains D after allowing a multiplicity of S.

## A scalar model for the extracted brick

**Theorem.** Suppose that N is an A,D-bimodule of finite right D-dimension
d and

    Ext^1_A(cogen N,N)=0.

Let G be an infinite-dimensional indecomposable A-module summand of N,
put E=End_A(G), and set

    Delta=E/rad E,   S=soc_E G,   r=dim_Delta S.

Then there are A,D-subbimodules K contained in L contained in N such that
H=L/K is nonzero and, as an A-module, is a direct sum of copies of S.
For some positive integer q,

    dim_D H=r q<=d,                                         (1)
    Delta^op embeds in Mat_q(D).                            (2)

H can also be chosen so that End_(A,D)(H) is a division ring. Here
End_(A,D) means the A-endomorphisms that commute with the right D-action;
thus H is a brick over A tensor_k D^op.

In particular H has no nonzero endomorphism with finite-dimensional
k-image. For every embedding of division k-algebras D -> D', the underlying
A-module H tensor_D D' is again a direct sum of copies of S.

The assertion is about the actual generic brick S attached to G, not
just about the existence of some generic brick for A. It does not assert
that S itself admits a right D-action, or that H is cogen-rigid.

## Construction using the endomorphism ring of N

Put R=End_A(N), and let p in R be the projection onto G. Then

    pN=G,     pRp=E.

The right D-action identifies D^op with a subring of R. Every left
R-submodule of N is therefore a right D-subspace, so N has finite length
over R, at most d. In particular N is endofinite. Its summand G is
endofinite and pure-injective, and the assumed Ext vanishing passes to G.
Thus G is a generic grain.

Schlegel's endomorphism-socle lemma gives that S is a generic brick,
that E acts on S through Delta, and that

    End_A(S)=Delta.

The A-action commutes with R. Define

    L=R S,
    K={x in L : p a x=0 for every a in R}.                   (3)

Both L and K are R-submodules and A-submodules. Hence they are A,D-
subbimodules. Since pS=S, one has

    pL=pR S=pRp S=S,     K intersect pL=0.                  (4)

For H=L/K, equation (4) identifies pH with S, respecting both its
A-action and its E-action. Also H=R(pH).

There is no nonzero R-submodule U of H with pU=0. Indeed, for a lift
x in L of an element of U, each p a x lies in K intersect pL. It is
therefore zero, for every a in R, and (3) gives x in K.

## The R-module H is semisimple

Decompose the left E-module S as

    S=S_1 direct-sum ... direct-sum S_r,

where every S_i is a copy of the simple E-module Delta. This is only an
E-module decomposition; the individual S_i need not be A-submodules.
Inside H, let V_i=R S_i. Then pV_i=S_i.

If U is a nonzero R-submodule of V_i, the preceding observation gives
pU!=0. Simplicity of S_i implies pU=S_i, and consequently S_i is
contained in U. Thus U=V_i, so V_i is simple. Moreover,

    V_i intersect sum_(j!=i) V_j=0:

the p-image of this intersection is contained in
S_i intersect sum_(j!=i) S_j=0, and an R-submodule killed by p is zero.
Since H=R S, we obtain

    H=V_1 direct-sum ... direct-sum V_r.                     (5)

We will use the elementary corner identity

    Hom_R(V,W) -> Hom_E(pV,pW)                              (6)

for simple R-modules V,W with pV,pW nonzero: restriction is an
isomorphism. To check surjectivity, extend an E-map alpha by

    sum_i a_i v_i |-> sum_i a_i alpha(v_i),   v_i in pV.

If the expression on the left is zero and y is its proposed image,
then p b y=0 for every b in R, by E-linearity of alpha. A nonzero y
would generate W and force pW=0, a contradiction. This proves that
the extension is well defined. It is R-linear, and uniqueness follows
from V=R pV.

All the V_i are consequently isomorphic, since all pV_i are isomorphic
to Delta. Choose V=V_1 and let q=dim_D V. The R-isomorphisms between
the V_i commute with D, so (5) gives dim_D H=r q. The subquotient
construction gives dim_D H<=d, proving (1). Taking V=W in (6) yields

    T:=End_R(V) isomorphic to End_E(Delta)=Delta^op.

Every R-endomorphism commutes with D. The resulting inclusion
T -> End_D(V)=Mat_q(D) proves (2).

## Recovering the A-module S

Set W=Hom_R(V,H). It is a left A-module by postcomposition and a
right T-module by precomposition. The module V is a left T-module by
evaluation. Since H is a sum of copies of V, the evaluation map is an
isomorphism

    W tensor_T V -> H,      f tensor v |-> f(v).             (7)

Here R acts on V and A acts on W. Restriction to pV, using (5)--(6),
identifies W with Hom_E(pV,S). Choose an E-isomorphism pV=Delta.
Evaluation at 1 then identifies Hom_E(Delta,S) with S as an A-module:
the A-action on S commutes with E.

Choose a left T-basis of V in (7). It follows that H, as an A-module,
is a direct sum of copies of W, and hence of S. The multiplicity may
be infinite; equation (1) concerns its finite right D-dimension.

If an A-endomorphism of H is nonzero, its restriction to some S-summand
has a nonzero coordinate in an S-summand of the target. That coordinate
is an automorphism because S is a brick. The image therefore contains
a copy of the infinite-dimensional module S, proving the assertion
about finite-dimensional images.

Finally, a left D-basis of D' identifies H tensor_D D', as an A-module,
with a direct sum of copies of H. This proves the scalar-extension
assertion. The basis is on the left; no centrality of D in D' is used.

## Choosing a brick over the scalar algebra

In (7), W is a right T-space of dimension r, while V is a left T,
right D-bimodule of right D-dimension q. The two actions on V commute:
T consists of R-endomorphisms, and the D-action comes from R.
Every T,D-subbimodule is a right D-subspace. Thus V has finite length
as a T,D-bimodule. Choose a nonzero simple subquotient V_0 and put

    H_0=W tensor_T V_0.

Tensoring with W is exact, because T is a division ring. Hence H_0
is an A,D-subquotient of H, and therefore of N. As an A-module it is
again a sum of copies of W=S. If q_0=dim_D V_0, then

    dim_D H_0=r q_0<=r q<=d.

The faithful left T-action on V_0 embeds
T=Delta^op in End_D(V_0)=Mat_(q_0)(D), retaining (2).

The functor W tensor_T - from left T-spaces to Add S is fully faithful.
One can see this directly from the brick condition: W is self-small,
since a map W -> W^(I) has only finitely many nonzero coordinates.
Indeed, evaluate at a fixed nonzero element of W; every nonzero
coordinate endomorphism is an automorphism and cannot vanish there.
Maps between arbitrary sums of W are consequently the usual matrices
over End_A(W)=T^op. It follows that

    End_(A,D)(H_0)=End_(T,D)(V_0).

The ring on the right is a division ring by simplicity of V_0. Replacing
H by H_0 proves the additional assertion, with q_0 in place of q. The
earlier conclusions about finite-dimensional images and extensions of
the scalar division ring continue to hold because they use only the
underlying direct-sum decomposition into copies of S. They do not assert
that End_(A,D)(H) equals End_A(S).

## Application to missing integral classes

For a nonrigid integral class gamma=[P_+]-[P_-], take the module N
from the [free-division-ring construction](2026-09-24-053738-free-division-rings-produce-generic-grains.md).
Its scalar ring is the free division ring on a basis of
Hom_A(nu P_-,nu P_+), and dim_D N<=dim_k nu P_-.
Apply the theorem to a generic grain summand. The resulting H satisfies

    0<dim_D H<=dim_k nu P_-,

and its underlying A-module is a sum of copies of a single generic
brick. In a right D-basis, the A-action is therefore given by matrices
whose entries are noncommutative rational functions in the original
free variables, and the representation can be chosen to be a brick
over A tensor_k D^op. The statement is an existence construction: it does
not give an algorithm for finding the projection p or the subspaces
in (3) from a presentation matrix.

This improves the input available for a specialization argument.
Specialization itself remains unresolved. H has only been constructed
as a subquotient of N, so the proof does not pass cogen-rigidity to H.
Evaluating rational matrices has not been shown
to preserve the property of being a sum of copies of a generic brick
or to produce finite bricks. The scalar-extension assertion above
concerns embeddings of division rings, not matrix evaluations.

## Evidence and canonical implications

The generic-grain and generic-brick input is Schlegel,
*Infinite tau-tilting theory*,
[arXiv:2606.23297v1](https://arxiv.org/abs/2606.23297v1),
`source/preprint.tex`, lines 701--735, especially the lemma labelled
`genericbrick`. Its socle statement applies to the endofinite grain G
used here. The endofinite decomposition and locality inputs have the
checked locators in the free-division-ring note. The corner identity
(6), semisimple subquotient and A-module recovery are proved above.

Claim 139's construction now retains a finite scalar model of its
extracted generic brick after allowing multiplicity. It supplies a
rational-matrix object for the remaining specialization test without
assuming scalar stability of a chosen summand. This is a reusable
construction, not a proof of brick BT2, Demonet's conjecture, the full
generic-brick equivalence, or another campaign target.
