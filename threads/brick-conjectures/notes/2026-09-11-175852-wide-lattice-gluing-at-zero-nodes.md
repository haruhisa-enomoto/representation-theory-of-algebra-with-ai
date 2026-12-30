# Wide-lattice gluing at zero nodes

Date: 2026-09-11T17:58:52.621786+09:00
Agent: /root
Status: proved/agent

## Statement

Let A=kQ/I be a finite-dimensional bound-quiver algebra over a field k.
Let v be a loopless vertex such that every length-two path through v is
zero. Write B=A/(incoming arrows at v), C=A/(outgoing arrows at v),
E=A/Ae_vA, and D=A/(all arrows incident with v). Thus D is E times k.
Assume A is tau-tilting finite; equivalently B and C are tau-tilting
finite, by [Claim 37](../CLAIMS.md#37-pairwise-completion-is-preserved-by-zero-node-reduction).

For any quotient R of A define

```text
Phi_R : wide R -> wide A,    W |-> Filt_A(W).
```

Here Filt means finite filtrations whose factors lie in W; equivalently
one may use only the simple objects of W. Then:

1. Each Phi_R is an order embedding preserving the number of simple
   objects, for R=B,C,D.
2. The images of Phi_B and Phi_C cover wide A, and their intersection
   is the image of Phi_D, which is isomorphic to wide E times B1.
3. An element belonging only to the B image is incomparable with every
   element belonging only to the C image. Hence the order on wide A is
   precisely the union of the two image orders along their common part.

In particular, with W_R(x) the polynomial counting wide subcategories by
rank,

```text
W_A(x) = W_B(x) + W_C(x) − (1+x) W_E(x).
```

If wide B and wide C admit symmetric Boolean decompositions which both
contain their common image of wide D as a union of whole blocks, and the
two partitions on that common image agree, then wide A admits a
symmetric Boolean decomposition.

The compatibility requirement in the last assertion is substantive.
Separate Boolean decompositions of wide B, wide C and wide D do not by
themselves meet it. The theorem is a reduction mechanism, not a proof
of the general Boolean-decomposition conjecture.

## Quotient transport

If R=A/J and S is a semibrick in mod R, its Hom spaces are unchanged by
inflation to mod A. Thus it remains a semibrick, and Filt_A(S) is wide,
with simple objects exactly S. This uses the standard semibrick–wide
bijection, recorded explicitly in S. Asai, *Semibricks*,
[arXiv:1610.05860v5](https://arxiv.org/abs/1610.05860v5),
`source/arxiv-source.tex`, lines 1989–1995.

For W=Filt_R(S), we have Filt_A(W)=Filt_A(S), by refining filtrations.
Moreover

```text
Filt_A(W) intersect mod R = W.
```

Indeed, a filtration of an R-module by A-submodules is already a
filtration by R-submodules, since J annihilates every submodule and
quotient of that module. This proves the displayed equality.
If W⊆V then Filt_A(W)⊆Filt_A(V); the displayed equality gives order
reflection. The simple objects remain S, so their number is preserved.
These statements do not assert that mod R itself is extension-closed
inside mod A.

## Bricks at the node

For a module M put V=sum of incoming images in M_v and K=the common
kernel of outgoing maps from M_v. The zero-path hypothesis gives V⊆K.
Every linear map M_v/V -> K, extended by zero elsewhere, defines an
endomorphism of M. If M is a brick other than S_v, such an endomorphism
cannot be nonzero: its image is supported at v and cannot be all of M.
Consequently either V=M_v or K=0. In the first case all outgoing maps
vanish, and in the second all incoming maps vanish. Thus every brick
is a B-brick or a C-brick. This is the brick argument behind Claim 37.

A B-brick outside mod C has nonzero space at v, its top contains S_v,
and it has a nonzero map onto S_v. A C-brick outside
mod B has nonzero space at v and contains S_v in its socle. For such
bricks X and Y respectively, every nonzero linear map X_v -> Y_v,
extended by zero elsewhere, is a nonzero A-module map X -> Y.
Its image is a nonzero sum of copies of S_v.

It follows that a semibrick cannot contain both a B-only brick and a
C-only brick. All its bricks therefore belong to B, or all to C.
The semibrick–wide bijection and the quotient transport prove that the
two wide images cover wide A. A wide subcategory lies in both images
exactly when all its simple objects belong to both quotient module
categories, equivalently to mod D. This identifies the intersection.
The category mod D is mod E times mod k, so its wide lattice is the
product of wide E and the two-element chain B1.

## There are no additional cross comparisons

First, any wide subcategory V of mod A which contains S_v belongs to
the common image. The ambient simple S_v is a simple object of V.
Every other simple object of V is Hom-orthogonal to S_v. By the node
argument, any brick with nonzero v-coordinate has a nonzero map to
or from S_v. Thus all other simple objects of V have zero
v-coordinate. Its simple semibrick therefore lies in mod D.

Suppose W belongs to the B image but not the C image, and W⊆V with
V in the C image. Choose a simple object X of W which is a B-only
brick. Since X belongs to V, it has a finite filtration by the simple
objects of V. The v-coordinate of X is nonzero, so one of these
simple objects Y has nonzero v-coordinate. The object Y is a C-brick.
If Y=S_v, then S_v is already in V. Otherwise X has a nonzero map
to Y supported at v, whose image is a sum of copies of S_v. Both
objects belong to the wide category V, so this image and its simple
summands belong to V. Hence S_v belongs to V and V is in the common
image.

For the reverse direction, suppose W is C-only and W⊆V with V in
the B image. Choose a C-only simple X of W and a B-simple Y of V
with nonzero v-coordinate occurring in a filtration of X. A nonzero
map Y -> X supported at v gives S_v in V by the same argument.
Therefore V is again in the common image. No two elements in the
exclusive parts can be comparable.

## Boolean gluing and the remaining gap

In the tau-tilting finite situation, the number of simple objects is a
strict rank function on the wide lattice. The required rank fact and
module-category realization were checked in
[the finite wide-duality proof](2026-09-11-111914-finite-wide-lattices-need-not-have-realizable-duals.md).
The order embeddings above preserve this rank. In particular, covers
of a Boolean block remain covers in wide A, because their endpoints
have consecutive ranks.

Take the stipulated compatible decompositions of the B and C images.
Keep their common blocks once, all remaining B blocks, and all
remaining C blocks. The union/intersection statement proves disjointness
and coverage; rank preservation proves the symmetric Boolean conditions.
This establishes the conditional assertion. The polynomial identity
follows independently by rankwise inclusion–exclusion.

The eight-vertex D4–D5 example gives a consistency check: the two wide
images have sizes 2,100 and 1,456, their common part has size 672,
and their union has size 2,884. Direct order checks on the existing
Hom certificate agree with the theorem. These checks are exploratory
sanity checks; the proof above is independent of their execution.

The missing step for an inductive Boolean theorem is a construction of
compatible decompositions of the two quotient lattices along the common
wide E times B1. The already verified decomposition of the eight-vertex
example alone does not provide this relative construction for arbitrary
algebras. This is now a precise structural route for allocation 54.

## Canonical implications

This is a new reusable reduction at proved/agent status, not a resolution
of allocation 54. The renewed free-choice goal remains active. No new
pool target or resolution is counted. The proof has an authoring-agent
audit; owner checking remains pending.
