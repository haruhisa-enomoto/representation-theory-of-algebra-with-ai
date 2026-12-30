# An ordinary model of the exceptional block and restrictions on self-return

Date: 2026-10-10T02:31:19+09:00
Agent: /root/cotilting_construction; assembled by /root
Status: proved/agent, not independently audited or owner-checked.
No new QPA computation or data file is used.

## Input and conventions

Work over k=Q in D=Db(A25-mod), with left modules and cohomological shifts.
Use the actual Liu–Shen exceptional modules E,F,G and their admissible,
proper block B=thick(E,F,G) from the canonical source note
`threads/gorenstein-symmetry-counterexample/notes/2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md`.
The source data are used as constructing inputs, without independent audit:

    End(E)=End(F)=End(G)=k;
    Ext^2(E,F)=k^5, Ext^2(F,G)=k^7, Ext^2(E,G)=k^31;

all other forward derived Hom groups and every backward derived Hom group
vanish. The modules have dimension vectors (3,2,1), (1,1,1), (1,2,4).
The left orthogonal P={}^perp B is a nonzero admissible phantom.

The construction below produces a tilting generator of B, not of D.
Its endomorphism algebra is ordinary and has finite global dimension.
Its projective generators are not an exceptional triple.

## Two actual universal extensions

Put X=E, Y=F[1], Z=G[2]. The nonidentity Hom groups are now

    Hom^1(X,Y)=k^5, Hom^1(Y,Z)=k^7, Hom^0(X,Z)=k^31.

Choose bases throughout. Let b:Y -> Z[1]^7 be the morphism with components
the chosen basis of Hom^1(Y,Z), and define T_F by the triangle

    Z^7 --u--> T_F --v--> Y --b--> Z[1]^7.                 (1)

Applying RHom(-,Z), the connecting map k^7 -> k^7 is the identity in the
chosen bases. Hence RHom(T_F,Z)=0. Applying RHom(Z,-) and RHom(-,Y)
gives

    RHom(Z,T_F)=k^7, RHom(T_F,Y)=k, RHom(T_F,T_F)=k.

All these groups are in degree zero. Further,

    H^0 RHom(X,T_F)=k^217, H^1 RHom(X,T_F)=k^5,
    RHom(T_F,X)=0.                                         (2)

The first group is exactly the compositions X->Z->T_F; its dimension
is 31*7. The degree-one map induced by v identifies the second group
with Hom^1(X,Y).

Choose its basis and form the corresponding universal extension

    T_F^5 --i--> T_E --p--> X --c--> T_F[1]^5.              (3)

The connecting map Hom(T_F^5,T_F)->Hom^1(X,T_F) is again an isomorphism.
The long exact sequences for (1) and (3) give the following complete
degree-zero Hom table, with rows denoting source and columns target:

              T_E     T_F     Z
    T_E       1086    217     31
    T_F          5      1      0
    Z           35      7      1.

All derived Hom groups between these three objects in nonzero degrees
vanish. For detail, Hom(T_E,T_F)=Hom(X,T_F)=k^217; Hom(T_F,T_E)=k^5;
Hom(T_E,Z)=Hom(X,Z)=k^31; Hom(Z,T_E)=Hom(Z,T_F^5)=k^35.
Finally, applying Hom(T_E,-) to (3) gives the short exact sequence

    0 -> Hom(T_E,T_F^5) -> End(T_E) -> Hom(T_E,X) -> 0,

whose outside dimensions are 1085 and 1. Positive degrees vanish by
the universal-extension connecting isomorphisms; negative degrees
vanish because X,Y,Z have no negative mutual Hom and are closed under
the extensions (1),(3).

The triangles show that T=T_E direct_sum T_F direct_sum Z generates B.
The endomorphism algebra has no higher or negative cohomology, so ordinary
derived Morita theory gives Perf(End(T)^op) equivalent to B, with the
opposite determined by the usual left-module convention. In the path
presentation below we instead use right modules and paths written in
the order they are traversed; this avoids an implicit opposite.

The actual A25 cohomology illustrates why this is a complex construction:

    H^-2(T_F)=G^7, H^-1(T_F)=F;
    H^-2(T_E)=G^35, H^-1(T_E)=F^5, H^0(T_E)=E.

There are no other cohomology groups. No ordinary A25-module placement
is claimed.

## Endomorphism multiplication and a finite presentation

Use vertices a=T_E, b=T_F, c=Z. Select the following actual arrows:

    alpha_i:a->c (31), beta_j:c->b (7), gamma_l:b->a (5).

Here alpha_i is p followed by the i-th basis map X->Z; beta_j is the
j-th component of u; gamma_l is the l-th component of i.
Every composition gamma_l alpha_i is zero: alpha_i factors through p,
and p i=0 in (3). Thus there is a homomorphism from the path algebra
modulo all 5*31 paths b->a->c to the actual Hom category.

All allowed paths form independent bases of the Hom spaces:

* a->c->b: 31*7=217 paths, by the identification (2) followed by p;
* c->b->a: 7*5=35 paths, by applying Hom(Z,-) to (3);
* a->c->b->a: 31*7*5=1085 paths, by the injective map
  Hom(T_E,T_F^5)->End(T_E) above.

Together with the arrows and identities these exhaust the displayed
Hom table, so there are no additional relations. Consequently the
ordinary algebra C can be specified, in the right-path convention, by

    a --31--> c --7--> b --5--> a,
    every length-two path b->a->c is zero.                 (4)

Its dimension is

    3 + (31+7+5) + (31*7+7*5) + 31*7*5 = 1383.

Every path of length at least four contains a forbidden subpath. The
1085 length-three loops at a span a square-zero ideal in End(T_E),
annihilated on both sides by every nonidentity path. Hence End(T_E)
is local, and T_E,T_F,Z are three nonisomorphic indecomposables.

For the right projectives P_a,P_b,P_c of (4), the path bases give

    rad(P_a)=P_c^31, rad(P_c)=P_b^7, rad(P_b)=S_a^5.

Thus pd(S_a)=pd(S_c)=1 and pd(S_b)=2; gl.dim(C)=2. Its center is

    Z(C)=k direct_sum k^1085,

with square-zero multiplication on the second summand. Indeed the
idempotents force a central element to be a sum of vertex scalars and
loops; the arrows force the three scalars to agree, and all displayed
loops commute with everything because they annihilate the radical.

## What this supplies and what it does not

This gives a proper admissible embedding Perf(C)->Perf(A25), with C
ordinary, three simple modules, and global dimension two. It is an
explicit full-rank partial tilting complex in the ambient category.
It does not give a proper selfembedding: dim Z(C)=1086 whereas
dim Z(A25)=1, and derived equivalence preserves Hochschild cohomology
in degree zero. The latter center equality is also elementary from
the directed connected presentation of A25.

There is no conflict with claim34. Its constructing-agent proof says
that every exceptional collection of length three in B is full, not
that B has no ordinary tilting generator. T_E is not exceptional.
As a consequence of that same existing theorem, every enhanced fully
faithful self-endofunctor of B is essentially surjective: its images
of the original exceptional triple form a length-three exceptional
collection and therefore generate B. This consequence uses claim34;
it is not an independent audit of its proof.

## Literal finite algebra self-epimorphisms

An elementary restriction is useful for the alternative localization
route. Let phi:A->A be a unital k-algebra endomorphism of a finite-
dimensional algebra, and suppose phi is an epimorphism in the category
of unital k-algebras. Then phi is an automorphism.

Choose m so B=im(phi^m)=im(phi^(m+1)). The restriction phi|B is a
surjective linear map of the finite-dimensional algebra B, hence an
automorphism. Factor phi^m as A --q--> B --i--> A. Since phi^m is an
epimorphism, i is an epimorphism. The composite qi=(phi|B)^m is an
automorphism, so r=(qi)^(-1)q satisfies ri=Id_B. Now

    (ir)i=i=Id_A i.

Cancel the epimorphism i to obtain ir=Id_A. Thus i is an isomorphism,
B=A, and phi is surjective, hence bijective. No Tor-vanishing assumption
was required.

This excludes a strict finite-dimensional homological ring
self-epimorphism. It does not exclude a homological epimorphism A->D
where D is merely derived-equivalent, rather than isomorphic, to A.

For such a finite homological epimorphism with gl.dim(A)<infinity,
restriction is fully faithful on bounded derived categories. In
particular D_A is perfect and selforthogonal and gl.dim(D)<=gl.dim(A).
If D and A have the same number of simple modules, the restriction of
the basic D-projective generator has that many indecomposable summands.
One cannot infer fullness from this summand count without a further
completion theorem. When pd_A(D)<=1, Bongartz completion does give
fullness, so this specific short-projective-dimension route cannot
produce a proper derived self-return.

## Literature boundary, not a new target

The local source `references/items/arxiv/2302.12502v2/source/arxiv-source.tex`,
lines238--287, is Liu--Zhou, *A negative answer to Complement Question
for presilting complexes*, arXiv:2302.12502; the official versioned
identity checked for this continuation is
https://arxiv.org/abs/2302.12502v2 (26 May 2023).
It recalls Bongartz's completion for modules of projective dimension
at most one, the failure of arbitrary higher-dimensional completion,
and completion for two-term/piecewise-hereditary presilting objects.
Its historical rank-question statements are not asserted here as
current open-problem statuses. No new conjecture target is selected.

Aihara, *A note on a homological epimorphism whose source is a piecewise
hereditary algebra*, arXiv:2601.01883v1,
https://arxiv.org/abs/2601.01883v1, local
`references/items/arxiv/2601.01883v1/source/dgah1.tex`, lines145--198,
uses piecewise-hereditary completion to constrain proper dg homological
epimorphisms. Those hypotheses do not apply to the general ordinary
smooth base sought here. They are not silently generalized.

## Next constructive interface

The model (4) permits replacing the three exceptional objects by a
single ordinary smooth block. This is potentially useful for controlling
the additional seeds in an ordinary cyclic realization. It does not
already realize the block projector as an ordinary stage: its embedding
generator T is a complex, and the block coevaluation involves the
inverse Serre functor of C. Any proposed transfer must retain the actual
unit/counit maps and all auxiliary defects. Intrinsic finite counit of
a block return alone is insufficient for one finite regular dimension.
