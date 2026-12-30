# Quiver arrows inside vertex orbits and the two-orbit case

Date: 2026-11-20T03:50:35+09:00
Agent: /root
Status: proved/agent, unaudited.

Let B be a split basic finite-dimensional algebra of finite global dimension over a field k, and let G be a finite group acting by automorphisms permuting its chosen primitive idempotents. Write J=rad B. In characteristic p, a p-group G has no Gabriel-quiver arrows between vertices of the same G-orbit. This conclusion also holds in arbitrary characteristic for a group acting freely on the vertices. In particular it is necessary for all the modular orbit-determinant constructions of [Claim 223](2026-11-20-033839-inseparable-scalar-twists-preserving-global-dimension.md). The assertion concerns arrows modulo J²; longer paths may return to the same orbit.

## Twisted traces on the arrow space

For any g∈G let l be the length of its orbit through a vertex i and put U=e_i(J/J²)e_(gi). Then

    U / (gˡ−1)U = 0.

Indeed B is smooth and proper over k: for a split basic finite-global-dimension algebra its diagonal has a finite bimodule resolution, since the residue simples of the enveloping algebra are external products of perfect simples. Its residue E=k^X, where X is the vertex set, is split by the chosen idempotents. By [twisted Hochschild dévissage](2026-11-20-030631-twisted-hochschild-homology-of-a-smooth-proper-connective-algebra.md), the residue map is an isomorphism on the g-twisted degree-zero trace. This trace is the vector-space quotient by the span of ab−b g(a). Passing from B to B/J² is surjective on these quotients. The residue still splits there, so the radical contribution in B/J² must vanish.

In B/J² the products of two arrows vanish. With the relation from a vertex idempotent in the first position only arrows from i to gi survive. With an arrow in the first position and an idempotent in the second the remaining relations identify that arrow and its g-translate. Thus the contribution from a g-orbit is the coinvariant quotient of the cycle of its arrow spaces, which identifies with the displayed quotient of U by going once around the cycle. If g is a p-element over characteristic p, gˡ−1 is nilpotent, so U=0. For a free vertex action the cycle length is the order of g, so again U=0. Choosing g carrying one specified orbit vertex to the other proves both assertions, including ordinary loops. For general groups and characteristics the displayed coinvariant condition still holds.

## Two orbits

Suppose there are just two orbits O,P and the within-orbit arrow spaces vanish. Assume that on O the projectives have exactly their scalar identities among them, namely e_O B e_O=k^O. This holds in particular if a vertex in O is a heredity vertex, meaning that its corner is k and multiplication through it identifies the tensor product of its boundary projectives with its two-sided ideal. Every conjugate vertex is then heredity. A nonzero map between distinct members of O could be followed by its translates around a cycle. Each composition remains nonzero by the injective multiplication at the intermediate heredity vertex. This gives a nonzero radical endomorphism at a scalar vertex, a contradiction. If instead the whole orbit corner e_O B e_O has finite global dimension, applying the first part to that transitive corner in the modular or free-action cases also makes it semisimple.

Use right projectives and count paths in source rows. In the ordered orbits write U for the matrix of arrow multiplicities O→P and V for P→O. Every arrow crosses between the two orbits, and every product of three arrows has a two-arrow subpath from O back to O. That product vanishes because the O corner is semisimple. Hence J³=0. The radical of each projective at O is a direct sum of simples at P. The first syzygy of a simple at P has head only on O; its cover is the sum of the corresponding projectives at O. The kernel of this cover is semisimple on P because it lies in their semisimple radicals. This gives a nonnegative matrix T on P counting the second syzygies of the P-simples. It commutes with the permutation action on P, so all its row sums are the same. Finite global dimension forces T to be nilpotent, since Tⁿ counts the 2n-th syzygies. Its common row sum must therefore be zero, and T=0.

As a result B has global dimension at most two. Every cross-arrow product through O contributes its full multiplicity on P: these products are precisely the map from the radical of the projective cover above, whose kernel T vanishes. Its entire path dimension matrix is

    [ I     U    ]  =  [ I  0 ] [ I  U ].
    [ V  I + VU  ]     [ V  I ] [ 0  I ]

Both factors are G-equivariant unipotent transformations. They restrict to unipotent transformations on the invariant space of every subgroup. Thus the determinant on each fixed lattice is +1. The argument does not assume that an ordering of heredity ideals is G-invariant.

In particular no split quasi-hereditary algebra with precisely two vertex orbits under a p-group in characteristic p, or under any free action, furnishes a negative orbit determinant. More generally a two-orbit counterexample host in these cases must have *both* orbit corners of infinite global dimension and neither orbit can contain a heredity vertex. This restriction does not require the host to be quasi-hereditary.

## An order-eight integral test

The restriction remains substantive beyond the elementary abelian case. On two regular eight-element orbits take U=V equal to the all-ones 8-by-8 matrix. Replace the lower right block above by VU+D, where D is the circulant with first row (1,1,0,−1,−2,−1,0,1). This is a nonnegative integral full matrix. Its determinant is +1, and its restriction to the two orbit sums has matrix with rows (1,8),(8,63) and determinant −1. For a direct determinant calculation take D as convolution by

    d(x)=1+x−x³−2x⁴−x⁵+x⁷  in ℤ[x]/(x⁸−1).

Its values at the fourth roots of unity are all −1. At primitive eighth roots they are 3+2√2 and 3−2√2, each twice. Thus det D=1. Since the O corner of the full matrix is the identity, the two-orbit argument excludes *every* free cyclic-equivariant realization of this matrix by an algebra of finite global dimension, over any field. The full numerical determinant, the diagonal of D and the orbit determinant alone would have passed the test.

## One moved orbit and fixed vertices

There is a further independent restriction in arbitrary characteristic. Suppose B has a split quasi-hereditary chain and at most one orbit of size greater than one; all other vertices are fixed. Before reaching the first member of the moved orbit in the chain, remove its fixed heredity vertices one by one. This is equivariant and preserves the determinant on the invariant lattice. Indeed elimination of a fixed scalar pivot is multiplication by equivariant unipotent block factors and the remaining Schur complement is exactly the Cartan matrix of the heredity quotient. At the first moved heredity vertex its entire orbit has only scalar identity maps internally, by the cycle argument above. On the rational sum-zero subspace of that orbit the full Cartan transformation is now the identity: all maps to fixed coordinates have constant coefficients on the orbit. The complement is the invariant subspace. The full determinant is +1 by the heredity chain, so the invariant determinant is +1 as well. This case needs neither a free action nor a restriction on the exponent.
