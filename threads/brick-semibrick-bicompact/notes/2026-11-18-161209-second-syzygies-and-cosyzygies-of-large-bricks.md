# Second syzygies and cosyzygies of large bricks

Date: 2026-11-18T16:12:09+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra over an algebraically closed
field. Write |M|=dimₖ M. Write Ω²M for the kernel in a minimal
two-term projective presentation, and Ω⁻²M for the dual construction
in a minimal injective copresentation. Put D=dimₖ A.

If every integral g-vector of A is covered by the two-term silting
fan, there is a constant c>0 such that for every pair M,N of the
same ordinary composition vector, with |M|=|N|=d,

    dim Hom_A(M,N) + 2(D−1)d min(|Ω²M|, |Ω⁻²N|) ≥ c d².          (1)

In particular each sufficiently large brick X of such an algebra
has both |Ω²X| and |Ω⁻²X| at least ε|X| for some ε>0 depending only
on A. Conversely an unbounded sequence of bricks on which either
ratio tends to zero forces infinitely many bricks of one ordinary
dimension vector stable at one integral weight. The same conclusion
holds for equal-class pairs with dim Hom(M,N)=o(d²) and with the
minimum in (1) sublinear in d. No finite global dimension or
restriction on the ordinary quiver is required.

## An extension of projective dimension at most one

Take a minimal projective presentation P₁→P₀→M and put K=Ω²M.
Decompose P₁ into individual indecomposable projective summands.
At most |K| coordinate projections are jointly injective on K.
Indeed all the projections have zero joint kernel there. As long
as the intersection of the chosen kernels on K is nonzero, some
further projection reduces its dimension by at least one.

Let R be the sum of the chosen summands, P′ its complementary sum
in P₁, and π:P₁→R the projection. Then P′→P₀ is injective. Its
cokernel T has projective dimension at most one and fits into

    0 → L → T → M → 0,       L ≅ R/πK,
    l=|L|=|R|−|K| ≤ (D−1)|Ω²M|.                                  (2)

The identification follows from (im P₁)/(im P′) ≅ P₁/(P′+K).
Each chosen projective has dimension at most D. Also P₀, the
projective cover of M, has at most d indecomposable summands.

Write χ(T,Z)=dim Hom_A(T,Z)−dim Ext¹_A(T,Z). The short projective
resolution of T makes χ(T,−) additive and determined by the
composition vector. The projective Euler gap of Claim 20 supplies
χ(T,T)≥c_A |T|² under integral coverage. Therefore

    χ(T,N) = χ(T,M) = χ(T,T)−χ(T,L) ≥ c_A(d+l)² − dl.

Here dim Hom_A(T,L)≤dim Hom_A(P₀,L)≤dl. Applying Hom_A(−,N) to
(2) and bounding dim Hom_A(L,N) by ld now gives

    dim Hom_A(M,N) ≥ c_A(d+l)² − 2dl.

This proves (1) with the projective defect. Apply the same argument
over the opposite algebra to the dual pair in reverse order and
take the smaller Euler constant. Integral coverage is preserved by
opposition. For bricks dim End_A(X)=1. If D=1 there are no unbounded
bricks. Otherwise (1) gives a positive lower bound for both ratios
as soon as d is large. The stable-family conclusion uses
[Mousavand–Paquette's missing-vector theorem](https://arxiv.org/abs/2609.31417v2).

## Exact defects for sources over a hereditary base

Suppose A is basic and obtained from hereditary B by adjoining
independent sources s with radical B-modules M_s. For covariant
representations write Y for the old module, T_s for the new vertex
spaces and u_s:M_s⊗T_s→Y for the action. Denote the old simples and
projectives by S_b and P_b. Then

    |Ω⁻²X| = Σₛ dim Ext¹_B(M_s,Y),
    |Ω²X|  = Σ_b |P_b| dim coker[
                 Ext¹_B(Y,S_b) → ⊕ₛ Homₖ(T_s,Ext¹_B(M_s,S_b)) ],

where the displayed map is pullback along the u_s. Old projectives
remain projective over A. Each old simple has projective dimension
at most one, and 0→M_s→P_s→S_s→0 gives global dimension at most
two. It also gives Ext²_A(S_s,X)=Ext¹_B(M_s,Y). The last term
in a minimal injective resolution is therefore supported on the
injectives at the new sources, all of which are the one-dimensional
simples S_s. For the second formula use the exact sequence

    0 → ⊕ₛ (M_s⊗T_s) → Y ⊕ ⊕ₛ (P_s⊗T_s) → X → 0.

On old vertices the first map has components given, up to sign,
by the u_s and by the inclusions in the projectives. On the new
vertices the last map is the identity. Its Ext sequence into S_b
computes the stated cokernel. Ext²_A(X,S_s)=0 at new sources by
injectivity, so the old projectives with these multiplicities give
exactly the last term in the minimal projective resolution.

## A coefficient with both proportional rank and proportional extension space

Fix indecomposable decompositions M_s=⊕ₐ Dₛₐ. Under integral coverage
there are ε>0 and d₀ for which every brick X of dimension d≥d₀ has
at least one occurrence Dₛₐ with

    rank(u_s|Dₛₐ⊗T_s) ≥ εd,       dim Ext¹_B(Dₛₐ,Y) ≥ εd.         (3)

It suffices to prove the assertion successively on an unbounded
sequence. If it failed, take such a sequence with the maximum
of the minima of the two ratios tending to zero. Pass to a
subsequence on which the normalized action ranks all converge.
Let L⊆Y be the sum of the B-images of the occurrences with zero
limiting rank. It is an A-submodule in the old vertices and
|L|=o(d). The quotient X′=X/L belongs to the algebra A′ obtained
by deleting those radical summands. This is a quotient of A, since
each removed B-submodule of a source radical is a two-sided ideal
in the corresponding source-to-old block. Thus A′ retains integral
coverage by Claim 44.

There is an elementary bound

    dim End_A(X′) ≤ dim Hom_A(X,X′)
                 ≤ dim End_A(X) + dim Ext¹_A(X,L) = o(d²).

For the last estimate ΩX has dimension at most Dd, since P₀
has at most d indecomposable summands. Thus even the bound
dim Ext¹_A(X,L)≤Dd|L| suffices. Hom over A′ on its modules is
the same as Hom over A. Formula (1) forces |Ω⁻²_{A′}X′| to be
at least a positive fraction of d. By the hereditary formula,
some retained occurrence Dₛₐ has dim Ext¹_B(Dₛₐ,Y/L) at least
a positive fraction along a subsequence. Heredity makes
Ext¹_B(Dₛₐ,Y)→Ext¹_B(Dₛₐ,Y/L) surjective. This retained
occurrence has positive limiting action rank, contradicting
the choice of the sequence and proving (3).

When B is Dynkin, its finite list allows a further description.
Along any unbounded sequence of bricks under integral coverage,
pass to a subsequence with the same occurrence in (3). Some old
indecomposable U of positive limiting multiplicity receives a
nonzero map from Dₛₐ, because the image in all summands of
sublinear multiplicity has sublinear dimension. A second old
indecomposable V of positive limiting multiplicity satisfies
Ext¹_B(Dₛₐ,V)≠0. The Auslander–Reiten formula gives a map
V→τDₛₐ. In the directed Dynkin Auslander–Reiten quiver this places
V strictly before U, using the almost split sequence ending in
Dₛₐ and the map Dₛₐ→U. In particular U and V are different.
The obstruction uses the same effective source-radical summand for
both requirements, even when the radical decomposes into many pieces.
