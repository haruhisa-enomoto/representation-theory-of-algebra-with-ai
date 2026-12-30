# A homogeneous wide category containing every ambient brick as a filtration label

Date: 2026-09-06T13:25:48+09:00
Agent: Codex (GPT-6)
Status: proved/agent. The proof is algebraic over every field. The QPA check
has only the finite scope recorded below. No publication novelty is claimed.

## Question and answer

The locally recorded homogeneous-category question asks whether, for a fixed
brick B, the ambient bricks occurring in brick chain filtrations of objects
of E(B)=Filt(B) must form a finite set. This is the question following
[claim 55's finite-test criterion](2026-09-05-130824-uniform-tests-for-homogeneous-categories.md),
also listed as open in the four-source campaign's brick pool. It is motivated
by Ringel's study of E(B), not a formally stated conjecture attributed to him.

The answer is no, even when E(B) is functorially finite, has a projective
generator, and has intrinsic Loewy length two. For an explicit 11-dimensional
algebra, a family of length-four uniserials in E(B) exhibits infinitely many
different length-two labels over every infinite field. The same category
also exhibits labels of unbounded length over every field.

Here an ambient label is a brick D appearing in a filtration whose factors
belong to Filt(D_i), with Hom(D_i,D_j)=0 for i<j. It need not belong to E(B).
Indeed, the only brick *inside* E(B) in the example is B.

## The algebra and its homogeneous category

Fix a field k and an integer r>=2. Use finite-dimensional right modules,
arrows acting from their source space to their target space, and path
multiplication in traversal order. Let A_r have vertices 1,2, arrows

    a:1->2,             b_1,...,b_r:2->1,

and all r^2 relations

    b_i a b_j=0             (1<=i,j<=r).                     (1)

This is a finite-dimensional monomial algebra. Its surviving paths are

    e_1,e_2; a,b_i; a b_i,b_i a; a b_i a.

They form a basis, so dim A_r=3+4r and its Loewy length is four. The algebra
is connected and basic. In particular dim A_2=11.

Let B have one-dimensional spaces at both vertices, a=1 and b_i=0.
Its endomorphisms are scalar, so B is a brick. Put

    R_r=k[x_1,...,x_r]/(x_i x_j:1<=i,j<=r).

The full subcategory of modules on which a is invertible is exactly E(B).
Indeed, invertibility survives extensions. After using a to identify the two
vertex spaces with V, relations (1) say that the operators X_i=b_i on V
satisfy X_i X_j=0 for all i,j. Conversely every such R_r-module has a
composition filtration by the unique simple k, which yields a B-filtration.
The same normalization identifies morphisms and exact sequences. Thus

    E(B) ~= mod R_r.                                         (2)

In particular its only intrinsic simple is B, its intrinsic Loewy length
is two, dim Ext^1_A_r(B,B)=r, and the image of the regular R_r-module is
a projective generator. The Ext assertion uses extension closure and the
exact full equivalence, so ambient and intrinsic first extensions agree.

This wide subcategory is also functorially finite in mod A_r. Define

    A_r -> Gamma=M_2(R_r)
    e_i |-> E_ii,    a |-> E_12,    b_i |-> x_i E_21.           (3)

These matrices respect traversal products and (1). Restriction of right
Gamma-modules is fully faithful and has image E(B): multiplication by
E_12 identifies the two vertex spaces, multiplication by E_21 is its
inverse, and the remaining actions are the X_i of (2). Any A_r-linear
map between such objects commutes with the inverse of a as well, so is
Gamma-linear. Since Gamma is finite-dimensional, induction and coinduction
give finite-dimensional left and right adjoints to this inclusion. Their
unit and counit provide left and right E(B)-approximations.

## Every ambient brick occurs as a label

Write H_r for the path algebra of the reverse r-arrow Kronecker quiver
2->1, inflated to A_r by setting a=0. We first determine the bricks of A_r:

    brick(A_r) = {B} union brick(H_r).                        (4)

For this, z_i=a b_i+b_i a is central and z_i z_j=0 for every i,j.
Commutation with a follows from the common product a b_i a; commutation
with b_j follows from (1). Thus z_i acts as zero on every brick, since it
gives a nilpotent endomorphism in a division ring. Multiplication by the
vertex idempotents shows that A_r/(z_1,...,z_r) is the radical-square-zero
algebra on the same quiver.

In a nonsimple brick over that quotient, its top and socle cannot contain
the same simple S_i: composing a nonzero quotient to S_i with an inclusion
of S_i into the socle would give a nonzero noninvertible endomorphism.
The two vertex sets supporting top and socle are therefore disjoint.
There are only two vertices, so all active arrows go in one direction.
In the forward direction the only nonsimple brick is B; in the reverse
direction one obtains exactly the nonsimple H_r-bricks. The two simples
are already H_r-bricks. This proves (4).

Now let N be a nonsimple H_r-brick, written as spaces T at vertex 2 and S
at vertex 1, with maps f_i:T->S. Then

    intersection ker f_i=0,          sum im f_i=S.            (5)

A nonzero common kernel splits off a simple at vertex 2, and a complement
to the sum of the images splits off a simple at vertex 1. Either would
contradict nonsimple indecomposability.

Set V=S direct-sum T and X_i(s,t)=(f_i(t),0). All products X_i X_j vanish.
Let X have V at both vertices, a=1, and b_i=X_i. It belongs to E(B) by
(2). The following are submodules:

    U=(0,S),           W=(S,V).

Their successive quotients in 0<U<W<X are

    U ~= S_2^(dim S),       W/U ~= N,       X/W ~= S_1^(dim T). (6)

Moreover

    Hom(S_2,N)=0,   Hom(N,S_1)=0,   Hom(S_2,S_1)=0

by (5). Thus (6) is a brick chain filtration of type (S_2,N,S_1).
The two simples appear already in the filtration of B of type (S_2,S_1),
and B itself is the label of 0<B. Together with (4), this proves

    union over X in E(B) of ambient labels of X = brick(A_r). (7)

In particular all reverse Kronecker bricks occur inside the ambient
filtrations of a rank-one wide category of intrinsic Loewy length two.

The right-hand side of (7) has bricks of unbounded length over every field.
One explicit family for r=2 has T=k[t]_(<n), S=k[t]_(<=n), n>=1, with maps
the inclusion and multiplication by t. An endomorphism is determined by
q(1), where q:T->T; the compatibility equations force q(t^i)=t^i q(1).
The degree bound for q(t^(n-1)) forces q(1) to be scalar. Its action on S
is the same scalar. These are bricks of dimensions (n+1,n). For r>2 set
the extra arrows to zero.

## The length-four family

For r=2 write b=b_1 and c=b_2. For lambda in k take V with basis w,u,
let N(u)=w and N(w)=0, and define

    X_lambda:   a=1,       b=N,       c=lambda N.             (8)

There is also the projective-line parameter infinity, with b=0,c=N.
For finite lambda define the brick C_lambda by

    dimensions (1,1),      a=0, b=1, c=lambda.

Define C_infinity by a=0,b=0,c=1. Their endomorphism rings are k, and
Hom(C_lambda,C_mu)=0 whenever the projective-line parameters differ.

The complete submodule lattice of X_lambda is the chain

    0 < (0,kw) < (kw,kw) < (kw,V) < X_lambda.                 (9)

To check this directly, a submodule is a pair L_1<=L_2<=V with
N(L_2)<=L_1. For a one-dimensional L_2, either L_1=0, forcing L_2=kw,
or L_1=L_2, again forcing L_2=kw. For L_2=V one must have kw<=L_1.
This gives precisely (9), over every field and including infinity.

Thus X_lambda is uniserial and is a self-extension of B, using the
middle term (kw,kw) in (9). Its endomorphism ring is the centralizer of N,
namely k[N], and it has exactly two brick chain filtrations:

    0<X_lambda,                         type (B);
    0<(0,kw)<(kw,V)<X_lambda,             type (S_2,C_lambda,S_1). (10)

Here are completeness details. The middle cut (kw,kw) is not solid:
its submodule and quotient are both B, so their Hom is nonzero. All terms
of a brick chain filtration must be solid. The other two proper cuts
are solid by the Hom vanishings in (6). Neither the length-three module
(kw,V) nor X_lambda/(0,kw) is homogeneous: each has endomorphism ring
k[epsilon]/(epsilon^2), while its primitive dimension vector would force a
homogeneous module to be a single brick. The endomorphism calculation follows
by commuting with its forward inclusion and reverse projection: the two
diagonal entries agree and one off-diagonal entry is free. Consequently
neither three-term chain retaining only one of these cuts is a brick chain
filtration. This leaves exactly (10).

Over every infinite field, infinitely many labels therefore occur already
among length-four uniserials in E(B), although each has only two filtrations.

## Finite-test consequence and scope

Over an algebraically closed field, [claim 17](../CLAIMS.md#17-uniform-ambient-brick-finiteness-is-equivalent-to-a-finite-test-for-a-category) and (7) show
that infinitely many restrictions t_T|E(B) of ambient torsion radicals
occur. There is no finite-dimensional G in E(B) whose torsion parts determine
these restrictions on every object. In particular a projective generator,
or a projective generator together with an injective cogenerator, is not
necessarily such a test object.

This does not contradict pointwise finiteness: each fixed X has finitely
many labels. Nor does it contradict automatic uniform finiteness for a
brick-finite *ambient* algebra. Our A_r is brick-infinite, already through
its H_r quotient. The point is that a functorially finite rank-one wide
category can expose all the ambient bricks while having only one intrinsic
brick and a very small intrinsic Loewy length.

## Literature and verification

Claus Michael Ringel, *The brick chain complexity of an artin algebra*,
[arXiv:2606.27879v1](https://arxiv.org/abs/2606.27879v1),
local `source/complexity.tex`, lines 125--164, proposes studying the
structure of E(B) alongside Loewy number and self-extension dimension.
The current public history checked on 2026-09-06 has only v1. The universal
uniform-finiteness question is our recorded refinement of that program;
the source's stated pointwise finiteness question is different.

The repository already contains a one-reverse-arrow
[delayed-refinement construction](2026-09-05-102609-arbitrarily-delayed-homogeneous-refinement.md).
The present construction adds independent reverse directions with all
b_i a b_j zero; it supplies an infinite label family, which that finite-brick
example cannot do. Internal searches found no prior uniform-finiteness
refutation. The forward-citation command

    uv run python tools/reference_citations.py 2606.27879 --json

completed OpenAlex with zero citing works; Semantic Scholar returned HTTP
429. Focused searches for brick chains, homogeneous categories and finite
tests found no exact matching result. This does not certify publication
novelty.

The [QPA verification](../../../results/paper-conjecture-resolutions/homogeneous-infinite-labels.md)
checks A_2 over F_2,F_3,F_5, all 13 projective-line parameters, all 65
submodules of their X_lambda, End and Hom conditions, the B-self-extension
and the three factors in (10), and dim Ext^1(B,B)=2. Its
[verifier](../../../experiments/paper-conjecture-resolutions/verify_homogeneous_infinite_labels.py)
uses the Python binding to the Rust QPA port. The algebraic proof above,
not that finite calculation, establishes infinitude and arbitrary fields.

## Canonical implications

Add claim 57 to the owning paper-conjecture catalog and change the uniform
homogeneous-label question from open to refuted in the brick status map.
The existing finite-test equivalence remains valid and now gives the
negative consequence above. Record this as the tenth resolved question
of the four-source campaign; do not add it to the index reserved for formally
labelled paper conjectures. No separate conjecture about all torsion classes
in an infinite-rank length category has been resolved here.
