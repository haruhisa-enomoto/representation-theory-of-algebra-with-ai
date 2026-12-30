# Representation type from the radical multiplication tensor

Date: 2026-12-23T16:47:33+09:00
Agent: Codex
Evidence: proved/agent. [Ringel Problem 4](../QUESTIONS.md#problem-4--representation-type-and-the-radical-cube).

Let k be algebraically closed. We give a numerical classification for
the finite/tame/wild question and the family counts in the tame case.
It is indexed by partitions of **unbounded** size. Each calculation is
finite. This is not a decision procedure with a proved stopping point
for tame representation-infinite input.

## Input for the radical cube case

Pass to a basic representative for type. Its radical is J and its split
diagonal is S=kʳ. Suppose J³=0. Set E=J/J² and F=J². The data are
the two arrays of spaces eⱼEeᵢ and eⱼFeᵢ and the surjection

    m : E ⊗_S E → F

from multiplication. Choose an S-bimodule splitting of J→E. Then
S⊕E⊕F with the displayed multiplication reconstructs A, since F
annihilates J on both sides. The calculation uses only these arrays,
m and ordinary nilpotent Jordan matrices, even for loops and parallel
arrows. No module isomorphism or indecomposability conditions occur.

## The numerical list

Take a tuple of partitions λ=(λᵢ) with sizes tᵢ and Σtᵢ>0. Let T
have vertex spaces k^{tᵢ} with the indicated nilpotent Jordan matrices
Nᵢ. Put

    X = E ⊗_S T,    Y = F ⊗_S T,
    c = Σᵢ Σⱼ (λᵢ′ⱼ)²,

where primes denote column lengths. Write N_X,N_Y for the maps
induced by N. Take the following subvarieties of products of ordinary
Grassmannians at the vertices. All spaces and maps of subspaces are
S-linear, that is, vertex by vertex.

1. Choose U⊆X, V⊆Y with fixed dimension vectors u,v and invariant
   under N_X,N_Y. Require (m⊗1)(E⊗_S U)⊆V.
2. For p:T→X put D_p=(m⊗1)(1⊗p):X→Y. Use the rank ρ of the map

       Hom_S(T,X) ⊕ Hom_S(U,Y/V) → Hom_S(U,Y/V)
       (p,h) ↦ D_p|U mod V + N_{Y/V} h − h N_U.

   Take the stratum of exact rank ρ and write B for it. Empty strata
   contribute nothing. Set

       L = Σᵢ uᵢ(dim Yᵢ−vᵢ),
       d = dim T + dim X + dim Y − dim U − dim V.

For each irreducible component of B list, in degree d, the integer

    dim(component) + L − ρ − c.                         (1)

The requested classes are as follows.

* Every entry negative gives finite type, with the number of −1
  entries in degree d equal to the number of indecomposables there.
* Entries nonpositive with at least one zero give tame infinite type.
  Count zero entries degree by degree and adjoin constant 1. The
  [product formula](2026-12-23-164733-counting-families-by-nilpotent-endomorphisms.md) gives all μ_A(d) and generic counts, hence
  also polynomial growth, domesticity and its exact bound.
* Some positive entry gives wild type.

For a nonbasic algebra retain the same construction but grade the
vector t+dim X+dim Y−u−v by the dimensions of the corresponding simple
modules in the chosen Morita class. The proof counts summands and
families by their actual dimension in that class. Morita equivalence
takes the polynomial families to polynomial families, since summands
of finite free modules over k[t] are free. The finitely many possible
vectors in any given degree make the argument symmetric.

Every coefficient involves finitely many partitions and sizes.
In particular no growth of a family of **unknown modules** is needed
to evaluate a coefficient. The strata use invariance, containment and
minors. One may take closures of the rank charts, discarding components
in the excluded loci, and identify components across overlapping charts.
For the signs alone the dimensions of the strata suffice.

## Proof

Use the projective-cover calculation in the [component theorem](2026-12-23-164733-counting-families-by-nilpotent-endomorphisms.md).
Here P=A⊗_S T, with JP=X⊕Y. Any submodule C⊆JP has intersection V
with Y, projection U in X and a unique graph map h:U→Y/V. The first
containment in the list is necessary and sufficient for such a graph
to be a submodule. An endomorphism of P is specified by its action
on T, with components N:T→T, p:T→X and q:T→Y. It is nilpotent
iff N is nilpotent. On X⊕Y it acts as

    (x,y) ↦ (N_X x, D_p x + N_Y y).

Preservation of C is exactly the invariance and the linear kernel
condition above. For a fixed Jordan representative the fiber over B
is therefore a vector bundle of rank
`dim Hom_S(T,X)+dim Hom_S(T,Y)+L−ρ`. The orbit of N adds
`Σ tᵢ²−c` by the centralizer dimension of a nilpotent matrix (sum
of pairwise minima of its block sizes). Its centralizer group is
connected, being open in the commuting vector space. Hence passage to
the orbit preserves the number of components in each maximal dimension.
Explicitly this is the associated family for the product of general
linear groups, and a connected stabilizer fixes every component.
Subtracting dim End_A P leaves (1). The u,v and Jordan conditions give
disjoint locally closed strata. As in the component theorem, at the
maximal relative dimensions of interest every component is counted
on precisely one stratum. This proves the assertions.

## Which algebras agree with their cube quotient?

Now allow any nilpotence length. For the basic representative use
B=A/J³ and the preceding tensor list, so m here lands in J²/J³.
One additional list uses only the action of A on JP for free choices
of the top T. Write P=⊕Pᵢ^{tᵢ}, b=dim End_A P. On the ordinary
vertex Grassmannians of C⊆JP take the following conditions.

* Stability under a set of generators of J.
* J³P is **not** contained in C.
* For each top Jordan matrix N of size t as above, let Ñ be its
  lift acting on the multiplicity spaces. Form the map

      Hom_A(P,JP) → Hom_S(C,JP/C),    g ↦ g|C mod C.

  The domain is just the space of arbitrary images of the top
  generators in the radical at their vertices. Prescribe rank ρ
  and require that −Ñ|C mod C belong to the image, by an augmented
  rank condition.

For each component in this stratum enter **dim(component)−ρ−c** in
degree dim(P/C), with the same weighting convention as above. Indeed
the solution set of lifts of N is an affine space of dimension
`b−Σ tᵢ²−ρ` when consistent. Adding the top orbit and subtracting b
proves the entry formula. There is no extra graph variable here.

If the tensor list has a positive entry, both A and B are wild.
If it is strictly negative, equality of finite/tame/wild type holds
exactly when all additional entries are negative. In the remaining
case equality holds exactly when the additional list is nonpositive.
These rules characterize agreement by the radical multiplication
tensor of the quotient and ranks at subspaces missing the third layer
of the original projectives.

Indeed the complementary locus J³P⊆C is the entire calculation for B.
Its maps on P descend to P/J³P and every endomorphism there lifts.
The kernel Hom_A(P,J³P) adds just the difference of endomorphism
dimensions between the projectives. Nilpotence is again detected on the
top. Thus relative dimensions and top component counts add exactly
as prescribed. In the tame case the complete sequences of family
counts agree iff every additional entry is negative. If there are
additional zero entries, add their numbers to the coefficients c_d
of B **before** extracting the product exponents. This detects equality
also of any particular domestic bound or family growth condition.

## Sample evaluations

For one vertex, F=0 and r loops, fix a partition λ of t for N.
Refine by the Jordan type β of U in X=Tʳ. If the locus is nonempty
it is irreducible of dimension
`Σⱼ β′ⱼ(r λ′ⱼ−β′ⱼ)`, since it is obtained from the open of
injective Jordan-intertwining maps by forgetting the basis of the
source. Its dimension follows by subtracting the dimension of the
automorphisms of the source. Here L=ρ=0. For r=1 every resulting
entry is strictly negative. For r≥3 already t=1 and dim U=1 give
a positive entry. For r=2 the resulting number is

    −Σⱼ (β′ⱼ−λ′ⱼ)².

Thus equality occurs exactly once for each partition of t, at β=λ,
realized by the first copy, in degree 2t. We obtain the ordinary
partition product with variable z², hence exactly one family per
even dimension and none per odd dimension.

For two loops and dim F=1 let m have rank one as a bilinear form.
Take t=1 and ask for the contributions in degree three from modules
not killed by J². We must have V=0 and U a line, necessarily the
right kernel of m. Thus the base before the rank test is one point
and L=c=1. The rank is zero if the left and right kernels agree,
one otherwise. The entry is 0 for the presentation with only x²
nonzero among quadratic paths, and −1 for the one with only xy
nonzero. There are no further nonzero-square modules of dimension
three with larger top, since both lower layers must be nonzero.
Both presentations are string algebras, hence tame. The two-loop
calculation shows that there is no family in degree three killed
by J², and in particular no sum of independently varying families
there. Thus the first algebra has one three-dimensional family
and the second has none.

## Source and boundary

The problem is on p. 7 of [Ringel's survey](https://www.math.uni-bielefeld.de/~ringel/opus/beijing.pdf).
The local text is `references/derived/text/ringel-2002-combinatorial-representation-theory.txt`,
lines 295–325. The forward lookup for the exact title failed at both
providers, so there is no priority claim. These are explicit rank-stratum
formulas, not a bounded classification by small quivers or a list of
indecomposable modules. A class with a bounded tree test in a different
direction is [Atlas Claim 95](../../fd-atlas-problem-resolution/notes/2026-12-23-162942-tame-monomial-algebras-and-labelled-trees-on-ten-vertices.md).
