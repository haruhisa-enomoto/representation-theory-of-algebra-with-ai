# A faithful finite-type brick with nonsimple top and socle

Date: 2026-10-04T16:38:06+09:00
Agent: Codex /root (construction); /root/brick_nogap_sources (elementary proof); /root/brick_nogap_search (finite-type certificate)
Status: proved/agent using an exact computational certificate over F₅;
not independently audited or owner-checked

The residual case after the simple-top/simple-socle theorem need not be
representation-directed. The following example has both nonsimple top and
nonsimple socle, and the algebra has an indecomposable nonbrick. It does not
refute brick no-gap or brick accessibility.

## Algebra and module

Let k be a field. Use right modules and row-action matrices. The quiver
has vertices0,1,2,3, a loop x at0, and arrows

  u:1->0,  v:2->0,  w:1->3.

Set A=kQ/(x^2,vx), where products are in traversal order. A has basis

  e0,e1,e2,e3,x,u,v,w,ux,

and hence dimension9. Let M have dimension vector(2,1,1,1), with

  x=[[0,1],[0,0]],  u=[[1,0]],  v=[[0,1]],  w=[[1]].

The relations hold. Commutation with x makes the matrix of an
endomorphism at0 equal to [[a,b],[0,a]]. Compatibility with u forces
b=0 and the scalar at1 to equal a. Compatibility with v and w then
forces the scalars at2 and3 also to equal a. Thus End_A(M)=k.

The actions of the displayed basis of A are linearly independent:
e0 and x are independent in the0->0 block; the other three idempotents
occupy their distinct diagonal blocks; u and ux act as the independent
rows(1,0),(0,1) in the1->0 block; v and w occupy distinct nonzero
blocks. Thus M is faithful.

At0 the images of x,u,v span M_0, and w spans M_3. Therefore

  top M = S1 + S2.

The kernel of x in M_0 is the line k(0,1), the maps from1 and2 have
zero common kernels, and3 is a sink. Therefore

  soc M = S0 + S3.

Both top and socle are nonsimple, so M is neither local nor colocal.
Do not replace "local" here by "cyclic": M is cyclic in the usual
sense, since its top is multiplicity-free. Explicitly, the sum of
the basis vectors at1 and2 generates M under the action of A.

Nevertheless A has an indecomposable nonbrick: take the module L
supported only at0, with L_0=k^2 and x acting by the same Jordan block.
It is the regular module for the quotient k[x]/(x^2), and

  End_A(L)=k[x]/(x^2).

In particular A is not representation-directed, and its indecomposables
are not all bricks.

## Representation-finiteness

The [computational manifest](../../../results/brick-conjectures/loop-branch-faithful-brick.md)
records a complete F₅ census with 57 indecomposables and 17 bricks, whose
dimensions are exactly 1,2,3,4,5,6,7. The verifier checks the fixed module
list, pairwise nonisomorphism, all AR neighbors and seeds, and the split
endomorphism residues. It also checks the displayed faithful brick and the
nonbrick projective P₀.

The split-census scalar-extension argument in the
[seven-dimensional example](2026-10-04-161543-faithful-brick-with-infinite-projective-dimension-in-finite-type.md)
therefore preserves this full census over the algebraic closure of F₅.
The elementary matrix arguments hold over every field, but this certificate
does not claim representation-finiteness in other characteristics.
As usual, right modules over A are left modules over Aᵒᵖ, so the example
also applies to the campaign's left-module convention.

## Consequence and limitation

Existence of a faithful brick with nonsimple top and socle does not force
representation-directedness or imply that every indecomposable is a brick.
The remaining no-gap case includes such algebras with loops. Nevertheless
M/S₃ is the earlier dimension-four brick for the loop-two-input algebra,
inflated to A. Thus M itself has a brick simple cut and gives no gap.

## Canonical implications

Do not replace the residual nonsimple-top/nonsimple-socle case by the
representation-directed case. This proposed shortcut fails in finite
representation type over the algebraic closure of F₅.
