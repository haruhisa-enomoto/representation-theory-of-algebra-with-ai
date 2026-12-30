# Affine cover families exclude two loop-branch tails

Date: 2026-10-04T19:36:02+09:00
Agent: Codex (GPT-6), `/root` supplied the cover support;
`/root/brick_nogap_search` constructed the explicit flag family and pushdown proof.
Status: proved/agent; not independently audited or owner-checked.

The proof below is symbolic and supplies the full all-field construction.
Exploratory finite QPA samples remain scratch and are not evidence used
for the infinite-family assertion. No classification of affine quivers or
general covering-preservation theorem is required.

The starting algebra is the [finite-type inaccessible-brick example](2026-10-04-183811-faithful-finite-type-brick-without-simple-cuts.md).

## Result
Let k be any infinite field. On vertices (c,0,e,b,d), take arrows
 u:c->0, x:0->0, v:0->e, w:c->b,
and either z:b->d (the tail attachment) or z:d->b (the input attachment).
Impose traversal-order relations x²=xv=0. These algebras have dimensions 13
and 12, respectively. Both admit an explicit one-parameter family of pairwise
nonisomorphic faithful indecomposable right modules of dimension vector
 (5,7,2,3,1).
In particular, both are representation-infinite over every algebraically
closed field, in every characteristic. This replaces the previous incomplete
census status with a mathematical exclusion from the finite-type search.
The families are not brick families; no assertion about brick no-gap follows.

## Degree cover, full subquiver, and relations
Give every arrow degree 1. The cover has vertices i_n for each original vertex
i and integer n, and every arrow a:i->j lifts to a_n:i_n->j_(n+1).
The lifted relations are
 x_n x_(n+1)=0 and x_n v_(n+1)=0 for all n.
For the tail case retain the following eight vertices:
 0_0, 0_1, c_-1, c_0, e_1, b_0, b_1, d_1.
For the input case replace d_1 by d_-1.
The full subquiver on this support has exactly the arrows
 c_-1 -> 0_0 -> 0_1 <- c_0,
 0_0 -> e_1,
 c_-1 -> b_0,
 c_0 -> b_1,
and b_0 -> d_1 in the tail case, or d_-1 -> b_0 in the input case.
There are no additional arrows between retained vertices. The underlying tree
has arms of lengths 1,3,3 at 0_0, hence is affine E7. The originally suggested
larger support also retained the second added leaf; that vertex is not needed.

Every representation of this eight-vertex ordinary quiver extends by zero to
a representation of the bound degree cover. Only one x-arrow remains,
0_0->0_1, so every lifted x² has a zero factor. The only possibly problematic
lifted xv starting at a retained vertex is 0_0->0_1->e_2, but e_2 is omitted.
The other path reaching retained e_1 would start at omitted 0_-1. Thus every
lifted xv also has a zero factor. There are no relations involving z. This
explicit relation check is the reason extension by zero works here; a bare
affine underlying graph would not suffice.

## A Schur family on the support
Write W=V(0_0)=k^4 with ordered row basis e1,e2,e3,e4. Set
 dim V(0_1)=3, dim V(c_-1)=3, dim V(c_0)=2,
 dim V(e_1)=2, dim V(b_0)=2, dim V(b_1)=1, dim V(d_*)=1.
The left arm encodes the standard flag
 L1=<e1> < L2=<e1,e2> < L3=<e1,e2,e3> < W.
The right arm encodes the opposite flag
 R1=<e4> < R2=<e4,e3> < R3=<e4,e3,e2> < W.
More explicitly, use these arrow matrices (row-action convention):

 c_-1 -> W : [[1,0,0,0],[0,1,0,0],[0,0,1,0]];
 W -> 0_1 : [[1,0,0],[0,1,0],[0,0,1],[0,0,0]];
 c_0 -> 0_1 : [[0,1,0],[0,0,1]];
 c_-1 -> b_0 : [[0,0],[1,0],[0,1]];
 c_0 -> b_1 : [[1],[0]].

In the tail case b_0->d_1 is [[0],[1]]; its kernel recovers L2/L1.
In the input case d_-1->b_0 is [[1,0]]; its image recovers L2/L1.
The remaining arrow W->e_1 has matrix
 V_lambda=[[-1,-1],[-1,-lambda],[1,0],[0,1]].
Its kernel is the plane
 H_lambda = <(1,0,1,1),(0,1,1,lambda)>.
These matrices define the cover representation C_lambda for every lambda in k.

Any endomorphism induces on W an operator preserving both complete flags,
so it is diagonal, say diag(a,b,c,d). The other vertex endomorphisms are
uniquely determined by this operator because the displayed maps are injective
or surjective: recover c_-1 by its injection, 0_1 by its quotient, c_0 by its
injection into 0_1, b_0 and b_1 by their quotients, d_* by its injection or
quotient, and e_1 by the quotient V_lambda.
Preservation of H_lambda forces c=d=a from the first spanning vector and
c=b from the second. Thus all four diagonal entries are equal, for every
lambda and in every characteristic. Therefore End(C_lambda)=k.

Likewise, an isomorphism C_lambda->C_mu induces an invertible diagonal operator
on W. The image of the first spanning vector of H_lambda forces c=d=a;
the second forces c=b and lambda*d=mu*b. Hence lambda=mu. Thus the C_lambda
are pairwise nonisomorphic Schur representations.

## Pushdown is an explicit module construction
At each original vertex, take the direct sum of its retained graded spaces;
each original arrow is the sum of its retained lifted arrows. Extension by
zero proved above ensures x²=xv=0. The resulting module M_lambda has vector
 (c,0,e,b,d)=(3+2,4+3,2,2+1,1)=(5,7,2,3,1).
Its grading is
 c: degrees -1,0; 0: degrees0,1; e: degree 1;
 b: degrees0,1; d: degree 1 in the tail case, degree-1 in the input case.
This construction is just a finite block-matrix representation of A; no
unproved preservation property of a covering functor is being assumed.

Every A-linear homomorphism between two such modules decomposes into homogeneous
maps by degree shift, since all arrow maps have degree 1. Homogeneous degree 0
maps are exactly morphisms of the displayed support representations. All
homogeneous map degrees lie in {-1,0,1}, since each original vertex is supported
in at most two consecutive degrees.
For E=End_A(M_lambda), this gives E_0=k and E=E_-1 direct-sum E_0 direct-sum E_1.
Put J=E_-1 direct-sum E_1. Products of two same-sign degrees vanish. Products
of opposite degrees lie in E_0, but vanish on the nonzero e-space, since any
nonzero-degree endomorphism vanishes there. A scalar endomorphism vanishing
on e is zero. Consequently J²=0, and E=k direct-sum J is a local algebra.
Thus every M_lambda is indecomposable over k.

Suppose f:M_lambda->M_mu is an isomorphism, with inverse g. On vertex e,
only their degree 0 components f_0,g_0 occur, and g_0 f_0 is the identity there.
But g_0 f_0 is a degree 0 endomorphism of C_lambda, hence scalar; it is therefore
the identity everywhere. The cover dimension vectors are equal, so f_0 is an
isomorphism C_lambda->C_mu. Section 2 now gives lambda=mu. Pushdown therefore
preserves the distinct parameters in this family.
This proves representation infinitude without any appeal to an affine-type
classification or a general theorem on preservation of indecomposables.

## Faithfulness (additional, not needed for infinitude)
A basis consists of vertex idempotents, the five arrows, ux and uv, and, only
in the tail case, wz. Every corresponding one-dimensional corner acts
nontrivially in M_lambda. The only larger corners have bases(e0,x) and(u,ux).
The first pair is independent because x is a nonzero square-zero operator;
the second pair has different homogeneous degrees and both operators are
nonzero. Hence every M_lambda is faithful. This applies to all lambda over
any field.


## Canonical implications

Both specified one-arrow enlargements of the inaccessible-brick algebra
are representation-infinite over every algebraically closed field, so
they are excluded from the finite-type no-gap search. The proof uses an
actual relation-compatible affine support and explicit pushdown control.
The resulting family consists of indecomposables, and is not asserted to
consist of bricks. The no-gap question remains open.
