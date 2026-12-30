# Two full triangular leaf actions in arbitrary dimensions

Date: 2026-11-23T11:28:34+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic E-finite algebra over an algebraically closed field of any characteristic. Consider a projective sign orthant with one common source e and two leaves i,j. Write H=iAe, K=jAe, d=dim H and b=dim K. Suppose that in some basis of each spoke its leaf endomorphisms contain every individual strictly lower triangular matrix unit. The common local ring and the two spaces of maps between the leaves are arbitrary.

Then the orthant has finite presilting type. In fact, if an indecomposable presilting uses both leaves with multiplicities m,n, then

    min(m,n)=1,       max(m,n)≤max(d,b),       x≤dm+bn,

where x is its common multiplicity. The result for a common target follows by opposition. Thus rank-three Demonet holds for any algebra satisfying the leaf hypothesis at every mixed orthant, using the usual rank-two result on its pure faces.

## Removing the common radical

On a space of dimension d≥2 the centralizer of all strictly lower matrix units consists of scalars and the line spanned by the unit in the last row and first column. Indeed commutation with the unit in row q and column p, q>p, forces column q and row p to vanish off their diagonal entries, and equates those two diagonal entries. The one-dimensional case has only scalars.

Choose a common radical element c acting nontrivially on the spokes. Its action at each leaf is therefore a multiple of the last-row first-column unit or zero. Independent radical elements at the two leaves realize these same operators. Their sum l and c satisfy lM=Mc and l²M=Mc²=0 on M=H⊕K. These equalities persist on every amplified differential space using diagonal copies of l and c. The common-image lemma gives one open orbit over the whole inverse image of the quotient open orbit. A blockwise lift of a decomposition downstairs would decompose the object upstairs. The space Mc is invariant under both end algebras and consists of whole last coordinate lines at the active leaves. Deleting them preserves the triangular hypothesis. Iteration leaves a scalar common action and preserves both leaf multiplicities. [Common-image lemma and lifting decompositions](2026-11-18-152605-equal-images-on-projective-homs-preserve-the-full-two-term-silting-fan.md#an-open-orbit-lifts-across-a-common-image).

## Deleting an extremal position

We now work with a two-label corner acting on M=H⊕K and a scalar common vertex. All Grassmannians of x-planes in Hᵐ⊕Kⁿ have an open orbit. This holds on every invariant subquotient as well. The leaf rings are triangular with scalar diagonal in the given bases: their radical contains all strictly lower units, so its invariant composition flag must be the common flag of those units. The order on positions from the two chains and the effective cross entries is therefore available. A maximal position q spans a submodule and deleting a minimal position p leaves a submodule. [Grassmannian descent and the order on positions](2026-11-23-111207-constant-rank-projective-maps-and-the-order-on-two-leaf-composition-series.md).

Write N=dm+bn. A generic differential of source size x≤N is determined, up to source bases, by its image plane. For x>N a common summand splits off. Suppose the leaf action contains independent individual matrix units from a set of positions into q, all distinct from q. Let T be the sum of their multiplicities, each m or n according to its label. If x≤T, a generic x-plane projects isomorphically to an x-dimensional subspace of these input coordinates. After quotienting by q, all lifts over such a plane are graphs into the copies of q. The indicated units, with independent rectangular multiplicity matrices, induce every graph map, by extending a linear map from the projected x-plane to the full sum of input coordinates. Their sums square to zero. Thus all these lifts form one orbit over the fixed quotient plane. Transitivity in each fibre over the quotient open orbit follows by transport. A decomposition of the general quotient plane lifts blockwise and gives a decomposition of the general original plane. This reduction deletes q and keeps m,n.

For a minimal p suppose there are independent units from p to positions of total multiplicity T′. If N−x≤T′, apply the preceding argument to the annihilator plane of dimension N−x and the contragredient group. The dual of p is maximal. This deletes p in the dual model, or equivalently restricts the original coefficient space to the submodule omitting p. Taking annihilators preserves direct sums and the multiplicities at the leaves. Both reductions leave all the individual strictly lower units at each leaf in the appropriate flag. This also proves the following more general recursive test without assuming full triangular actions: at any step one may use whatever independent units into a maximal position and out of a minimal position are present, whenever the two size ranges cover the sizes in question.

## Opposite colors and equal colors at the ends

Assume d,b≥2. Some interleaf map acts. Otherwise restrict each component to a two-dimensional subquotient and take m=n=1, x=2. The differential space has dimension eight. The common GL₂ and the two triangular leaf groups with scalar diagonal have total dimension at most eight and a common scalar acts trivially, so there is no open orbit.

First suppose there are a minimal position p and a maximal position q of opposite colors with p<q. Take p at K and q at H, interchanging the leaves as necessary. The order gives a nonzero map K→H, since some step on a path from p to q makes this change of color. The individual unit E(q,p) is available. To see this, take the last nonzero column of a nonzero cross map. If necessary precompose with a lower matrix unit to put that column alone at the first K position. If its first nonzero entry is above the last H position, postcompose with a lower unit to put it alone at the last position. Rescaling gives E(q,p).

The units into q from the other d−1 H positions and from p give T=(d−1)m+n. The units out of p to the other b−1 K positions and to q give T′=(b−1)n+m. Since T+T′=N, one of the deletions applies at every x.

If no such pair exists, the minimum and maximum are unique and have the same color. Indeed a unique extremum is comparable with every position, and two extrema of the same kind must have different colors. If two minima and two maxima exist, any cross entry places the minimum of its source color below the maximum of its target color. Write p,q for the unique minimum and maximum and suppose their color is H. Every K position lies strictly between them.

There is a map K→H nonzero on the last K position, because the first step on a path from that position to q must leave K. For each earlier K position t, precompose this map with the unit from t to the last position. Its output vector can be sent to q alone with a lower H unit if it has a nonzero earlier entry, and is already on q otherwise. This gives individual units from b−1 K positions into q. The same argument in the dual gives units from p to b−1 K positions, using p below the first K position. Together with the H units this gives

    T,T′ ≥ (d−1)m+(b−1)n.

Twice this number is at least N since d,b≥2. We can again delete one position at every size. The induction decreases the total number of positions, and the induced system retains coverage at all sizes.

## The base of the induction

If one coefficient space vanishes, a positive multiplicity of its leaf splits off. Suppose the K space is one-dimensional. It suffices to give generic decompositions using the diagonal leaf groups. For a subspace S⊆(H⊗U)⊕V, with dim U=m and dim V=n, let A₀ be its intersection with H⊗U and B₀ its projection there. Up to bases of V the gluing data are the flag A₀⊆B₀⊆H⊗U, the subspace S∩V, and unused coordinates of V. Indeed projection to V identifies B₀/A₀ with the corresponding quotient of the image in V. Complements of that image and the copies in S∩V give separate summands. For a general S, the partial flag in H⊗U is general at its dimensions, by equivariance for the full general linear group of H⊗U on the space of planes.

Filter H⊗U by the tails of H. One block lower unitriangular transformation sends both members of the flag to their associated graded subspaces. For each layer lift a basis of the smaller graded subspace in A₀, extend it by lifts in B₀, and complete to lifts for the whole layer. The resulting change has identity on each grade and every lower block is an allowed multiplicity matrix. In a general subspace of a fixed dimension all graded layers are full up to a single possibly partial layer and are zero afterwards, by maximal rank of projection onto prefixes. For the two flag members this leaves at most two proper subspaces of U. They admit a common adapted basis, including when they occur at the same layer. The flag and its gluing therefore split over the lines of that basis. Each such block uses one H leaf and at most d copies at the K leaf, the latter being the dimension of B₀/A₀ on that line. The extra simple summands have only one leaf. Enlarging the leaf group by the actual cross maps preserves these generic decompositions.

The argument with the leaves exchanged gives the other base. Every deletion preserved the separate multiplicities. The bound on x follows by ordinary scalar column dependence already in the original space. At fixed integral multiplicities the open orbit is unique. The bounds thus give finite mixed presilting type, as asserted.
