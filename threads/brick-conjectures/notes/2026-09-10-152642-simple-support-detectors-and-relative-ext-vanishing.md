# Simple support detectors and relative Ext vanishing

Date: 2026-09-10T15:26:42+09:00
Agent: /root
Status: proved/agent; Sentieri's unrestricted question remains open

Let C be an essentially small abelian length category. Write [X:S] for
the composition multiplicity of a simple S in X. Ext¹ means Yoneda Ext,
so no existence of projective or injective objects is assumed.

The [previous proof](2026-09-10-151225-wide-generation-and-top-socle-supports.md)
constructs I(S) under WCD and P(S) under WD. The former has socle S and
[I(S):S]=1; the latter has top S and [P(S):S]=1. Every object with socle
supported at S belongs to F(I(S)), the closure under subobjects and
finite extensions. Dually, every object with top supported at S belongs
to T(P(S)), the closure under quotients and finite extensions.
Moreover every object with simple socle S and S multiplicity one embeds
in I(S), and every object with simple top S and S multiplicity one is
a quotient of P(S).

## Proposition

Under WCD, for every X in C,

    Hom(X,I(S)) != 0  iff  [X:S] > 0.

Also Ext¹(N,I(S))=0 whenever [N:S]=0. Under WD the dual statements are

    Hom(P(S),X) != 0  iff  [X:S] > 0,
    Ext¹(P(S),N) = 0  whenever [N:S]=0.

Thus, when both wide properties hold, the Serre subcategory omitting S
is simultaneously the zero class of Hom(P(S),−) and Hom(−,I(S)), and
it is Ext¹-orthogonal to these objects in the indicated directions.

## Proof of support detection

A nonzero map X->I(S) has a nonzero image containing its essential
socle S. Hence S is a composition factor of X.

Conversely suppose [X:S]>0. A composition series gives a quotient of X
containing an embedded S. In this quotient choose a subobject maximal
among those disjoint from S. The further quotient Q has essential
simple socle S: a nonzero subobject disjoint from S would lift to a
strictly larger subobject disjoint from S, contrary to maximality.
Such a maximal subobject exists by finite length. In particular there
is an epimorphism X->Q with Q nonzero and Q in F(I(S)).

If Hom(X,I(S)) were zero, the class of Y with Hom(X,Y)=0 would contain
I(S) and would be closed under subobjects and extensions, by left
exactness. It would therefore contain Q. This contradicts X->Q.
The support-detection assertion under WD follows in C^op.

## Proof of relative Ext vanishing

We prove the WD assertion. Consider an extension

    0 -> N -> E -> P(S) -> 0,       [N:S]=0.

Choose a subobject E' of E minimal among those surjecting onto P(S).
It exists by finite length. Put K=E' intersect N. Every maximal proper
subobject M of E' contains K. Otherwise M+K=E', so M would still
surject onto E'/K=P(S), contradicting minimality. Thus K is contained
in rad E', the intersection of its maximal subobjects. Correspondence
of maximal subobjects now gives top E'=top P(S)=S.

Since K has no S factor, [E':S]=[P(S):S]=1. The domination property
of P(S) recalled above supplies an epimorphism P(S)->E'. Together
with E'->P(S), finite length forces both epimorphisms to be
isomorphisms. The inclusion E'->E therefore gives a section of the
original epimorphism. Every such extension splits.

Applying this argument in C^op proves Ext¹(N,I(S))=0 under WCD. QED.

## Limits and canonical implications

The statement does not assert that P(S) is projective or I(S) injective
in C. For finite modules over k[t]/(t²), the only brick is S=k,
the category has WD and WCD, and P(S)=I(S)=S. The nonsplit sequence
0->S->k[t]/(t²)->S->0 shows why kernels or cokernels containing S
cannot be included in the vanishing assertion.

Claim 15 is strengthened with these properties of its existing objects.
They provide finite tests for simple support and relative extension
splitting, but do not bound the number of bricks detected by one such
test. The infinite alternating ray already has projective and injective
support detectors while its intervals give infinitely many bricks
through an endpoint. It fails WD and WCD; these detector properties
alone cannot supply the missing converse.

The campaign remains at 45 allocations and 33 resolutions. No new
allocation, full resolution, computation, or manuscript edit occurs.
