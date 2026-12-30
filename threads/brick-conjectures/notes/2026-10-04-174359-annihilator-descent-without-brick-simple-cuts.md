# Annihilator descent without brick simple cuts

Date: 2026-10-04T17:43:59+09:00
Agent: Codex /root/brick_nogap_sources (constructing proof); /root (integration)
Status: proved/agent; not independently audited or owner-checked

The brick B11 and its faithful quotient A are inherited from the
canonical constructing-agent proof
[faithful singular contraction](../../brick-semibrick-bicompact/notes/2026-09-05-125216-faithful-brick-finite-singular-contraction.md).
Its [representation-infinite status](2026-10-04-162803-the-singular-e6-contraction-is-representation-infinite.md) was established by an explicit family. These prior constructing-agent
arguments are used with their existing evidence status.

## Algebra and brick

Use right modules and traversal-order paths. A has vertices0,...,5,
arrows
  a:0->2, c:0->4, u:1->0, b:2->0, v:3->2, d:4->0, w:5->4,
and relations
  ab+cd=ba=bc=da=dc=0.
It is a nineteen-dimensional quotient of the E6 preprojective algebra,
on the tree with edges0--1,0--2,2--3,0--4,4--5.

The prior faithful brick B11 has bases x,y,t at0; p,q at1; e,f at2;
one vector at3; g,h at4; one vector at5. Its nonzero maps are
  xa=e, ya=f;  xc=-g, yc=h;  pu=x, qu=y;
  fb=t; hd=-t;  v(1)=-e-f; w(1)=-h.
All other basis actions are0. Its dimension vector is
  theta=(3,2,2,1,2,1).
This is the highest positive E6 root, of total height11.

## No codimension-one submodule or quotient of B11 is a brick

Every brick of the E6 preprojective algebra has a positive-root
dimension vector, by the layer theorem. This applies to every A-brick
by inflation. In the symmetric E6 form, direct substitution gives
  (theta,alpha_1)=1,
  (theta,alpha_i)=0 for i!=1.
Thus q(theta-alpha_i)=2-(theta,alpha_i), which equals1 only for i=1.
Consequently a brick simple cut of B11 would have to remove S_1.

There is no S_1 submodule: u:k^2->k^3 is injective. Hence a quotient
by a simple submodule cannot have the required dimension vector.

Every submodule of codimension S_1 replaces the space at1 by a line
L in <p,q> and keeps every other vertex space unchanged. Choose a
nonzero functional ell:<x,y>->k vanishing on u(L). Define an
endomorphism of this submodule by
  z |-> ell(z)t for z in <x,y>,  t |->0,
at vertex0, and by0 at every other vertex.
It commutes with u because ell vanishes on u(L); with a,c because
both kill t; and with b,d because their images lie in kt. All other
arrow identities are immediate. It is a nonzero square-zero
endomorphism. Thus every such submodule is nonbrick.

This proves, over EVERY field, that B11 has no brick submodule or
quotient of codimension1. This statement concerns simple cuts of B11;
it is not a gap in the brick spectrum of A.

## A nevertheless has a ten-dimensional brick

Define C10 at0 with basis X,Y,Z; at2 with E,F; at4 with G,H; and
one-dimensional spaces at1,3,5. Set
  a(X)=E, a(Y)=F, a(Z)=0;
  c(X)=G, c(Y)=0, c(Z)=H;
  u(1)=X+Y+Z; v(1)=E; w(1)=G; b=d=0.
These maps satisfy the relations of A over every field.

An endomorphism at0 preserves ker(a)=kZ and ker(c)=kY. Write it as
  T(X)=alpha X+beta Y+gamma Z,
  T(Y)=delta Y,  T(Z)=epsilon Z.
The v arrow and the a arrow force beta=0; the w arrow and the c arrow
force gamma=0. Preservation of im(u)=k(X+Y+Z) then forces
alpha=delta=epsilon. The surjections a,c and the injections u,v,w
determine the remaining endomorphism components. Hence End(C10)=k.
Its dimension vector is(3,1,2,1,2,1), of height10.

Since A=Pi/ann_Pi(B11), the fact that C10 is an A-module gives
  ann_Pi(B11) contained in ann_Pi(C10).

## Why forcing is a stronger condition

IRRT, [arXiv:1604.08401v3](https://arxiv.org/abs/1604.08401v3), local `references/items/arxiv/1604.08401v3/source/IRRT-final2.tex`, lines682-689 and1818-1833,
identify the forcing order with the doubleton extension order.
Each generating relation replaces one layer by an extension with
another nonzero layer, hence strictly increases total dimension.

A forcing relation from a ten-dimensional layer to B11 therefore
could have only one generating step, and its other extension factor
would be simple. That would exhibit a brick simple cut of B11,
contrary to section2. Thus no dimension10 brick can force B11 in
this smaller-to-larger direction, although the annihilator inclusion
in section3 holds.

Therefore annihilator-compatible predecessor existence is strictly
weaker than a forcing predecessor or a brick simple cut. A general
proof of no-gaps for preprojective quotients cannot require such a
forcing step at every dimension.

No new module computations or data/ outputs were needed for this proof.

## Canonical implications

Annihilator-compatible brick descent need not be realized by a brick simple
cut or a dimension-one forcing step, even for Dynkin preprojective quotients.
This explains why those stronger routes do not follow from the
[preprojective quotient result](2026-10-04-173340-no-gap-for-all-d6-and-e6-preprojective-quotients.md).
The example is representation-infinite and does not disprove brick
accessibility, or brick no-gap, in finite representation type.
