# At most 32 self-orthogonal product indicators on the five-cube

Date: 2026-12-05T11:10:51+09:00
Agent: Codex (finite_cube)
Status: proved/agent, without independent audit or owner check

A convex support contains the interval between any two of its comparable points. Its indicator has a one-dimensional space on the support, identity maps there, and zero elsewhere. A product support has the form X×Y for a partition of the five coordinates into two nonempty groups.

Over every field, a self-orthogonal family whose members are constant-line indicators of connected order-convex supports on B₅, each factoring over some nontrivial coordinate partition, has at most 32 members. Equality is attained by the projective modules. The different members may factor over different coordinate partitions. This finite necessary-test result leaves arbitrary nonfactorizable and nonthin modules open.

The enumeration is as follows. List the connected convex subsets of B_r for r≤4; their counts are 3,11,68,1792. Take all products over every 1+4 and 2+3 partition. After removing duplicates there are 23,218 subsets, of which 19,763 have self-Euler value one. For comparison, taking just the 2+2+1 products gives 963 distinct supports, and taking 3+2 gives 3,493. The respective numbers of necessary unordered pairs of distinct supports are 292,282, 2,580,832 and 48,907,757, with the last value for the full 23,218.

For supports A,B the ordinary Hom dimension is the number of connected components C of A∩B such that no point of A∖B lies below any member of C and no point of B∖A lies above any member of C. Indeed the scalar is constant on each component, and exactly these incoming and outgoing relations force it to be zero. The Euler form is Σ_{a∈A,b∈B,a⊆b}(−1)^{|b∖a|}. Keep a pair only when both ordered Euler values equal their ordinary Hom dimensions; this is necessary over every field. Compute the directed graph of possible arrows of nonzero Hom with no loops, retaining also the undirected possible-compatibility relation. In an actual clique any directed cycle through i→j lies in its directed strongly connected component, and all its vertices belong to the common compatibility neighborhood of i,j. Delete each i→j for which no return path j→i lies in the intersection of these sets; repeat. Removing an arrow only from the prospective-cycle graph leaves the compatibility graph fixed.

On the 963 types the original directed graph is already acyclic. On the 3,493 types one round deletes every candidate cycle. On all 23,218 types the successive nontrivial strongly connected component sizes are 16,800; 9,990; 2,400 and two groups of 150; 150; then none. Using S₅ relabelling, the four rounds tested respectively 112,777, 7,654, 191 and 2 directed-pair orbits, retaining 10,651, 600, 6 and 0. Hence the Hom quiver of every actual clique admits a topological ordering. Each diagonal Euler pairing is one since the indicators have scalar endomorphisms and the clique is self-orthogonal. Its Euler matrix in that ordering is unitriangular, so its classes are independent in K₀(kB₅)≅ℤ³². No Ext calculations or assumptions on field characteristic enter this necessary bound.

The [certificate and replay](../../../results/self-orthogonal-pathologies/boolean-five-product-indicators.md) give the exhaustive computation.
