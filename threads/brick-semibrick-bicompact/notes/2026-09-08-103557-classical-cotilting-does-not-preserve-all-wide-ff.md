# Classical cotilting does not preserve the all-wide-ff property

Date: 2026-09-08T10:35:57+09:00
Agent: codex
Status: proved/agent

## Result

The algebra A of Claim 95 is derived equivalent, by a faithful classical
cotilting module of injective dimension one, to the following 14-dimensional
algebra Gamma. Its vertices are v_2,v_3,v_4,h,t, with arrows

    p_i:v_i -> h,       q_j:h -> t       (i,j=2,3,4),

and relations

    q_j p_i=0 whenever i!=j.

Use composition-of-maps products and left representations. The three
paths q_i p_i survive. The original algebra A is representation-finite,
so all its wide subcategories are functorially finite. Gamma has a
three-arrow Kronecker quotient on h,t, so it has an infinite semibrick
and fails the all-wide-ff property.

Consequently that property is not invariant under derived equivalence,
even the equivalence induced by one faithful classical cotilting module.
By vector-space duality the same failure occurs for faithful classical
tilting modules of projective dimension one. This strengthens Claim 95;
it is not a counterexample to any of the four campaign conjectures.

## The cotilting module

Recall A has vertices 1,2,3,4,5, arrows a_i:1 -> i and b_i:i -> 5
for i=2,3,4, and relations b_i a_i=0. Let I_j be its indecomposable
left injectives. Then I_1=S_1; I_i, for i=2,3,4, has dimension one at
1 and i with a_i the identity; and I_5 has dimension one at 2,3,4,5
with each b_i the identity.

Let

    0 -> K -> I_2 direct-sum I_3 direct-sum I_4
      --pi--> I_1 -> 0                                      (1)

be the exact sequence whose map at vertex 1 is the sum of coordinates.
Thus K has the plane x_2+x_3+x_4=0 at vertex 1, one-dimensional spaces
at 2,3,4, zero at 5, and a_i equal to the i-th coordinate functional
on that plane. Any two of the three functionals are linearly independent,
over every field. In particular End_A(K)=k.

Set

    C=K direct-sum I_2 direct-sum I_3 direct-sum I_4 direct-sum I_5.

For every A-module X, applying Hom_A(X,-) to (1) gives

    Ext^1_A(X,K)
      = coker( Hom_A(X,I_2+I_3+I_4) -> Hom_A(X,I_1) )
      = D ker( X(1) --(a_2,a_3,a_4)--> X(2)+X(3)+X(4) )
      = D Hom_A(S_1,X).                                    (2)

Here sums in the middle expression are direct sums and D is k-duality.
Equation (1) gives id_A C<=1. The joint arrow map of each summand of C
is injective, so (2) gives Ext^1_A(C,C)=0. Adding the identity map on
I_2+I_3+I_4+I_5 to pi gives an exact sequence

    0 -> K -> (I_2+I_3+I_4)+(I_2+I_3+I_4+I_5) -> DA -> 0,

whose first two terms are in add C. These are the classical cotilting
conditions. Since Ext^1_A(S_1,K)=k, its injective dimension is exactly
one. The arrows and idempotents of A all act nontrivially on the
I_2,I_3,I_4,I_5 summands in independent matrix positions; hence C is
faithful.

## Identifying the same HRS heart

Put T=add(S_1), F=S_1^perp, and H=F*T[-1]. Equation (2) says
F={X : Ext^1_A(X,C)=0}. Every projective A-module lies in F: the
socle of P_1 is S_2+S_3+S_4, those of P_2,P_3,P_4 are S_5, and
P_5=S_5. Thus F generates mod A and (T,F) is a cotilting torsion pair.
The HRS realization is therefore a derived equivalence.

The exact source is Chen–Han–Zhou, *Derived equivalences via HRS-tilting*,
arXiv:1804.05629v2, `source/arxiv-source.tex`, lines 585–600:
corollary `cor:3` and case (1) of the following example. The source uses
the usual globally shifted heart; shifting it yields our convention
F*T[-1] and does not affect the equivalence assertion. The official
versioned arXiv page was checked on 2026-09-08.

There is also a direct check of the finite module model. C lies in H
and is injective there: for F_0 in F,

    Ext^1_H(F_0,C)=Ext^1_A(F_0,C)=0,
    Ext^1_H(S_1[-1],C)=Ext^2_A(S_1,C)=0.

Extension closure gives this vanishing for every H-object. Claim 95
identified the five H-simples as S_1[-1],I_2,I_3,I_4,S_5. Each maps
nontrivially to C: for the shifted simple use
Hom_H(S_1[-1],K)=Ext^1_A(S_1,K)=k; for I_i use its summand in C;
for S_5 use its socle embedding in I_5. As H is a length heart, C is
an injective cogenerator. Hence

    H equivalent to mod Gamma,       Gamma=End_A(C)^op.

## Computing the endomorphism algebra directly

Each summand of C has endomorphism ring k. The only nonzero off-diagonal
Hom spaces are

    Hom_A(K,I_i)=k        for i=2,3,4,
    Hom_A(I_5,K)=k^3,
    Hom_A(I_5,I_i)=k      for i=2,3,4.

For example a map I_5 -> K is specified independently by its scalars
at vertices 2,3,4. A map K -> I_i uses the i-th coordinate functional
at vertex 1. A map I_i -> K would have its vertex-1 image in the
kernels of the other two independent functionals, so it is zero.
The remaining zero spaces follow immediately from an a_i or b_i
commutativity equation.

Let e_j:I_5 -> K be the map with scalar one at j and zero at the other
two vertices, and let c_i:K -> I_i be the coordinate map. Then

    c_i e_j=0 for i!=j,

whereas c_i e_i spans Hom_A(I_5,I_i). Thus the latter maps are all
compositions, and End_A(C) has dimension 5+3+3+3=14. Passing to its
opposite gives exactly the displayed quiver of Gamma, with p_i=c_i^op
and q_j=e_j^op. Its path algebra modulo the six displayed relations has
basis consisting of five idempotents, six arrows and the three surviving
length-two paths; the dimension count verifies the presentation.

Deleting v_2,v_3,v_4 gives the three-arrow Kronecker quotient. Its
(1,1)-dimensional modules with arrow scalars (1,lambda,0), for lambda
in k, are an infinite semibrick, and inflation preserves their Hom
spaces. Their wide extension closure in mod Gamma is not functorially
finite, by the finite-wide-category correspondence already audited in
Claim 95.

## Canonical implications

The transport failure in Claim 95 persists when the tilted heart is
identified with the original bounded derived category by a classical
cotilting equivalence. Requiring faithfulness and projective dimension
one on a dual tilting module does not repair it. Therefore an argument
along faithful tilting mutation paths must separately justify any use of
the all-wide-ff hypothesis in the endomorphism algebras on that path.

This proof is by explicit module maps and injective resolutions; no
computational or data artifact is used as evidence.
