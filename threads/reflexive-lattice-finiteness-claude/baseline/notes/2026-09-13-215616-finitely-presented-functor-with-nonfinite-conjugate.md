# A finitely presented functor with non-finitely-generated conjugate

Date: 2026-09-13T21:56:16+09:00
Agent: /root
Status: proved/agent

The owner prefers the two-sided finitely presented completion and asks
whether F can be finitely presented while its conjugate is not.
Here conjugate means F∨(X)=Nat(F,C(−,X)), not pointwise k-duality.
The following symbolic example works over every field.

## The category and its functor

Start with objects a,b,c₁,c₂,..., arrows

    f:a→b,       g_i:b→c_i       (i≥1),

and relations g_i f=0 for every i. Apart from scalar identities these
are the only nonzero morphisms. Take the additive idempotent completion
C of this k-linear category. Every Hom space is finite-dimensional.
Every object is a summand of a finite sum of the displayed vertices;
in particular this is an essentially small Hom-finite additive
idempotent-complete k-linear category. No finite-dimensional algebra
with a unit and finitely many vertices is being asserted here.

Put h_x=C(−,x), h^x=C(x,−), and set

    F=coker(h_a --h_f→ h_b).

This is a finite presentation by definition. On the displayed vertices,
F(b)=k and F(a)=F(c_i)=0, with all arrow actions zero. The map h_f
is monic, so 0→h_a→h_b→F→0 is also a projective resolution of
length one. It does not split: End(h_b)=k and h_a is a nonzero proper
subfunctor. Hence F has projective dimension exactly one. This
resolution takes place in the large functor category.

Conjugating the presentation gives

    0→F∨→h^b --precomposition with f→ h^a.

At b the map sends id_b to f and is injective. At a its domain is zero.
At c_i its domain is kg_i and the map is zero because g_i f=0.
Consequently

    F∨(a)=F∨(b)=0,       F∨(c_i)=k,
    F∨≅⊕_{i≥1} h^{c_i}.                              (1)

The equality is an equality of functors, extended to finite sums and
summands of vertices; each covariant h^{c_i} is supported at c_i on
the displayed vertex category.

## Why the conjugate is not finitely generated

A finite generating family would give an epimorphism h^X→F∨ for
some object X∈C. Since X is a summand of a finite sum of vertices,
it suffices to consider maps from a finite sum of their covariant
representables. Yoneda gives

    Nat(h^a,F∨)=F∨(a)=0,
    Nat(h^b,F∨)=F∨(b)=0.

A map from h^{c_i} can cover only the i-th component in (1).
A finite sum can therefore cover only finitely many c_i, which is
not enough. Thus F∨ is not finitely generated, hence not finitely
presented. Nevertheless F∨ is pointwise finite-dimensional.

This example is not reflexive: conjugating (1) gives

    F∨∨(x)=∏_{i≥1} C(x,c_i),

so F∨∨(c_i)=k while F(c_i)=0, and F∨∨(b)=∏_{i≥1}k.
It establishes failure of finite presentation under conjugacy for
general finitely presented functors. It does not prove that finite
presentation of the conjugate is independent of finite presentation
plus reflexivity of F; that stronger question is not resolved here.

## Exact criterion: weak cokernels

For any essentially small additive category C, the following conditions
are equivalent:

1. Every finitely presented contravariant F has finitely presented F∨.
2. Every finitely presented contravariant F has finitely generated F∨.
3. C has weak cokernels.

The implication 1⇒2 is immediate. Given f:a→b, use
F=coker(h_a→h_b). Then

    F∨=ker(h^b→h^a).                                 (2)

If this kernel is finitely generated, an epimorphism h^c→F∨,
followed by inclusion into h^b, corresponds by Yoneda to g:b→c.
The image equality is exactly

    C(c,−)→C(b,−)→C(a,−) exact,

so g is a weak cokernel of f. This proves 2⇒3.

Conversely assume weak cokernels exist. For the finite presentation
of any F, let g:b→c be a weak cokernel of f:a→b. Let u:c→d
be a weak cokernel of g. Then (2) and the two weak-cokernel properties
give a finite presentation

    h^d→h^c→F∨→0.

This proves 3⇒1 without requiring mod C to be abelian. The opposite
statement characterizes weak kernels. Thus in particular dualizing
varieties cannot give examples of the stated failure.

## Canonical implications

The conjugacy operation need not restrict to finitely presented functor
categories on an arbitrary Hom-finite category. Its restriction in this
one direction is equivalent to the weak-cokernel property. The explicit
example has a simple F of projective dimension one, but its conjugate
is an infinite sum of representables. The two-sided finite-presentation
convention remains the selected completion framework; this example alone
does not answer the stronger redundancy question restricted to reflexive F.
