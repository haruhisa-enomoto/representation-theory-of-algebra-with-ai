# A finite-global-dimension counterexample to finite-pd Boundedness

Date: 2026-12-02T21:24:56+09:00
Agent: /root/geometry (construction), /root/negative (rational certificate), /root (research record)
Status: refuted; proof of the new construction at proved/agent, without independent audit or owner check.

Over any field of characteristic zero there is a split basic algebra A with 3,392 simple modules, of global dimension at most 423, and a finite right A-module M with at least 3,393 pairwise nonisomorphic indecomposable summands and Ext^i_A(M,M)=0 for all i>0. The data below specify A and M over Q. Replacing M by its basic version preserves all three assertions. The [positive-characteristic proof](2026-12-02-213437-finite-intervals-in-positive-characteristic.md) gives existence over every remaining field.

## Finite intervals of a graded algebra

Let R be a finite-dimensional nonnegatively graded algebra with R_0=k^n and primitive idempotents e_1,...,e_n in degree zero. Use graded right modules and degree-zero morphisms. Write V⟨t⟩ for the graded translate which places V_d in degree d+t.

For N≥1 define an ordinary algebra A_N with idempotents indexed by (i,a), 1≤i≤n and 0≤a<N. Its blocks and multiplication are

    e_(i,a) A_N e_(j,b) = e_i R_(b-a) e_j,

with negative homogeneous components zero and composition induced by multiplication in R. Thus the diagonal blocks at a single level form k^n, and the radical consists of the blocks strictly increasing the level. In particular n(A_N)=nN. A graded R-module supported in these levels is an ordinary right A_N-module, and conversely an A_N-module extends by zero to such a graded module. Indeed all intermediate levels of a product with endpoints in the interval lie in that interval. This equivalence preserves direct sums, isomorphisms and indecomposability.

For X,Y supported in the interval there are isomorphisms for every i≥0,

    Ext^i_(A_N)(X,Y) ≅ Ext^i_(gr R)(X,Y).                  (1)

Take a graded minimal projective resolution of X. All generators lie in nonnegative degrees, since the original X has this property and R is nonnegatively graded. Restriction to the interval is exact degree by degree, and it sends a projective e_j R⟨a⟩ with a≥0 to e_(j,a) A_N if a<N and to zero otherwise. On each such projective Hom into Y is precisely Y_a e_j both before and after restriction. Thus the two Hom complexes are isomorphic. Moreover minimal differentials have entries in R_{>0}, so the minimal generator degree of a nonzero syzygy rises by at least one. After restriction the resolution has zero terms in all homological degrees ≥N. This also proves gl.dim A_N≤N−1, by applying it to the simples.

Suppose V is a finite graded R-module whose underlying module is self-orthogonal. For any integers a,b and i>0,

    Ext^i_(gr R)(V⟨a⟩,V⟨b⟩)=0.                            (2)

The ungraded Hom complex from a graded projective resolution of V to V decomposes by internal degree. All its terms have finite-dimensional homogeneous decompositions and its differential preserves the internal degree. Each graded Ext in (2) is one component of the vanishing ungraded Ext. Equations (1) and (2) therefore give all positive Ext vanishings for any sum of translates supported in the interval.

Here is the counting step. Suppose V contains s graded indecomposables, pairwise nonisomorphic even up to internal shift. Normalize their minimum degrees to zero and take w to be an upper bound for their maximum degrees after normalization. One may translate each of them by t=0,...,N−1−w. Forgetting the interval and extending by zero recovers the graded object. Different original shift orbits still give different types, and shifts of one nonzero object differ in minimum support. Hence these translates give at least s(N−w) summand types. If s>n this exceeds nN for large N. A single common bound for all supports suffices.

## Literature scope

Enomoto, arXiv:2301.13498v2, states unrestricted Boundedness. Chang and Tang, arXiv:2608.20722v2, attain equality in the full-rank pretilting example in their main theorem. Triangular algebras made out of the degree components have a precedent in Chen, arXiv:0903.3295v1 (the Beilinson algebra). The argument here uses intervals of growing length and counts translates of a graded ARC witness. Forward-citation checks for Enomoto and Chang–Tang on 2026-12-02 completed on Semantic Scholar and OpenAlex, returning respectively ten and two distinct citing works. These checks and the accompanying local and Hexagon searches did not identify an earlier finite-pd excess result.

## Canonical implications

The finite-pd restriction and the presilting upper bound fail already over Q and C. The ordinary counterexample algebra has finite global dimension and an acyclic quiver. The earlier positive claims retain their stated hypotheses.
