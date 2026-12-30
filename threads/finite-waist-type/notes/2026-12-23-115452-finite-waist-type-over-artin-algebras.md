# A finite test for algebras of finite waist type

Date: 2026-12-23T11:54:52+09:00
Agent: Codex
Status: proved/agent

We answer [ARS P9](../../auslander-reiten-smalo-book-problems/QUESTIONS.md#p9-finitely-many-modules-with-proper-waists)
for arbitrary Artin algebras. A proper waist N in E is nonzero, proper and
comparable with every submodule. Say A has finite waist type if only
finitely many isomorphism classes of finite left modules E have such an N.

## Criterion

Work blockwise. In fact a waist forces indecomposability, since in a
decomposition into two nonzero summands it could neither contain both,
be contained in both nor lie between them. Use a commutative Artinian local
base O for the block, with residue field k, and write J=rad A. Finite
blocks always have finite waist type by the bound recalled below. On
each infinite block run the following tests.

1. For all simple S,T, require at least one of the two division-ring
   dimensions of Ext¹(S,T) over End T and End S to be at most one.
2. Form the lists of modules with simple top and with simple socle by the
   finite recursion below, rejecting the block if a linear test fails.
3. Take N among the nonzero radicals of modules on the first list, U among
   the nonzero quotients by the socle on the second. Set

       H = Ext¹(U,N),     π:H → Ext¹(soc U,top N)

   by restriction and projection. Use a pair only if there is x∈im π
   such that for every simple submodule S of soc U and every simple
   quotient T of top N the induced class in Ext¹(S,T) is nonzero.
   For any one h over such an x require surjectivity of

       End N ⊕ End U → Ext¹(U,N),      (a,b) ↦ a h − h b.             (1)

Here the actions are pushout and pullback. All requirements together are
necessary and sufficient. In a passing infinite block, for every pair used
in step 3, *all* these extensions give a single isomorphism class of
modules with marked waist. The resulting list can repeat an unmarked
module only by marking waists of different lengths. In a failing block
one gets |k| classes of modules with proper waists.

These are finite conditions on the module data of A. Only decompositions,
Hom, Ext¹, operations on finite modules, and finite-dimensional rank and
polynomial nonvanishing tests over k are needed. Effective execution
presupposes these operations in the given presentation. In particular
there is no assumption that k is algebraically closed. We use the
[linear orbit test](../../auslander-reiten-smalo-book-problems/notes/2026-12-23-115225-a-linear-test-for-transitivity-on-lifts.md)
throughout.

## Why the two lists suffice

A nonsimple module with simple top has a proper waist, its radical.
Dually, a nonsimple module with simple socle has that socle as a proper
waist. Thus the two lists have to be finite.

Conversely, given 0<N<E a waist, put U=E/N. The inverse image of any
simple submodule of U has N as its unique maximal submodule by
comparability. For a maximal N′ in N the simple N/N′ is the whole socle
of E/N′, again by comparability. Hence the two lists in step 3 contain N
and U. They also give the classical bound

    length E ≤ max length P_i + max length I_j − 2

where P_i,I_j range over the indecomposable projectives and injectives,
respectively. This is the mechanism in Auslander–Green–Reiten,
[Modules with waists](https://doi.org/10.1215/ijm/1256050749),
Proposition 1.4 and Corollary 1.5, with [source check and the earlier
algebraically closed criterion](2026-09-06-064825-proper-waist-finiteness-criterion.md).
A finite ring has only finitely many module classes in that bound.

## Building the simple-top list

Start with the simples. For an already constructed U of Loewy length r,
take a projective cover P→U with kernel L. For every nonzero semisimple
quotient type N of JʳP/Jʳ⁺¹P consider the extensions

    0 → N → E → U → 0,           JʳE = N.                            (2)

These are exactly the possible next modules with prescribed U=E/JʳE
and last layer N. They still have simple top. Every simple-top module is
reached by its successive radical quotients, and r never exceeds the
Loewy length of A.

As L⊆JP and N is semisimple, the standard exact sequence identifies
Ext¹(U,N) with Hom(L,N). Under this identification (2) means that the
restriction to JʳP⊆L is onto. Indeed E is obtained by the pushout of
L→P along h:L→N, and JʳE is the image of JʳP in N. Project to the image V
of this restriction. Equivalently

    V = Hom(W,N),       W = (JʳP + JL)/JL ⊆ L/JL,

since maps out of a semisimple submodule extend in L/JL. Skip the pair if
W does not surject onto N. Otherwise choose any such surjection and lift
it to h. Test (1) with this h and these N,U. On failure the list is
infinite. On success retain the middle term as the only child of this type.

To justify the test, End N acts on the left and End U on the right.
The latter is local since U has simple top. Its radical acts trivially
on V, as a lift of a nonunit to P has image in JP and sends JʳP into
Jʳ⁺¹P. Write F=End U/rad. On the open set of surjections x∈V the algebra
of squares in End N × F is a division ring. In ax=xb, b=0 forces a=0,
and b invertible forces a onto, hence invertible. The linear orbit test
applies. Isomorphisms of E preserve JʳE, so their classes are precisely
the extension orbits by units of both end rings. This proves the recursion.
Use Artin duality and the same construction over the opposite algebra
for the simple-socle list.

In particular, over a split algebra over an infinite field every W
encountered on a finite simple-top list must be multiplicity free.
Indeed, F=k and projecting a repeated simple summand to one copy already
gives infinitely many kernels. If W is multiplicity free, use one
projection x for each nonempty subset of its summands. Then (1) reduces to

    h · rad End U = Hom(L/(JL+JʳP),N).

In fact End N accounts for all of V, and a square at x has equal scalar
components since x is onto and F=k. The remaining image in the kernel
thus comes precisely from rad End U.

## Detecting a waist and classifying the lifts

In an extension with class h, comparability is exactly the condition
on x=π(h) in step 3. If the contraction at S and N/N′=T vanishes, a section
of the restricted extension modulo N′ has inverse image meeting N in
N′ and mapping onto S. This submodule is incomparable with N. Conversely,
for an incomparable submodule L choose a maximal N′ of N containing L∩N
and a simple S in the image of L in U. The image of L modulo N′ maps
isomorphically to its image in U, so gives a section over S. This proves
the equivalence.

First take U=S, N=T simple. Every nonzero extension qualifies. If both
dimensions of Ext¹(S,T) are at least two, its k-dimension is at least
dim_k End T + dim_k End S. As in the [projected orbit argument](../../auslander-reiten-smalo-book-problems/notes/2026-12-23-115225-a-linear-test-for-transitivity-on-lifts.md),
normalizing by simultaneous scalars gives |k| orbits. This proves step 1.

Now decompose top N and soc U into simple types with multiplicities t_T,
s_S. Write x in blocks x_TS of size t_T by s_S with entries in Ext¹(S,T).
The condition says

    u x_TS v ≠ 0   for all nonzero rows u over End T and
                   nonzero columns v over End S.                     (3)

For each present pair, fixing a column bounds t_T by the left dimension,
and fixing a row bounds s_S by the right dimension. After step 1 either
the bounds fail or each block has one row or one column. Thus (3) is simply
independence of the entries on the corresponding side, an open rank test
on underlying k-spaces. Even on a proper linear subspace im π, the
simultaneous test is finite. In coordinates on im π, for each rank
requirement some full minor must be a nonzero polynomial. A product of
such minors is nonzero and has a nonzero value over the infinite field k.
One may search a finite grid larger in each coordinate than the degree.

Take B₀ and C₀ to be the images of End N and End U on top N and soc U,
respectively. The two kernels are nilpotent. Maps killing the top lower
the radical filtration, and dually maps killing the socle lower the socle
filtration. These quotient algebras act on im π. Every square ax=xb in
B₀ × C₀ is either zero or invertible. Indeed a singular component a_T
has a nonzero annihilating row. By (3) this forces every b_S=0 and then
every a_T=0. The dual argument works for b_S. A componentwise invertible
pair has its inverse in the same finite-dimensional subalgebras by
Cayley–Hamilton. Hence the algebra of squares is a division ring.

The orbit test gives (1) exactly as claimed. The orbits classify marked
extensions and a module has at most one waist of a given length. Thus
infinitely many orbits at a fixed pair always give as many unmarked
modules. This completes the criterion.

For a split algebra over an infinite field, parallel arrows are eliminated
by step 1. A complete two-by-two rectangle in the Ext graph, keeping the
source and target copies separate, already gives infinitely many classes
with semisimple N,U by the invariant ratio of the two diagonal products
of four nonzero entries. Thus one may also reject these rectangles at
the outset. Every surviving pair in step 3 then has either simple top N
or simple socle U, since (3) requires a complete bipartite support with
multiplicities one. The tests on longer modules retain the effect of
relations.

## Scope of the source check

The forward check of the 1975 article on 2026-12-23 returned the earlier
source neighborhood. The [author list](https://yunus.hacettepe.edu.tr/~keskin/Makale/Derya.htm)
still lists D’Este, Kaynarca and Keskin Tütüncü on some algebras with
this property. I did not locate the manuscript in the targeted search.
No publication priority is claimed.
