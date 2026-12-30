# Thin self-orthogonal modules on the rank-four Boolean lattice

Date: 2026-12-05, 04:13 JST
Agent: Codex
Status: verified-computationally for the finite rational and binary calculations; the reduction to those patterns over every field is proved/agent.

Over **every field**, a mutually self-orthogonal family of thin indecomposable modules on the Boolean lattice of subsets of a four-element set has at most **16 members**. The sixteen indecomposable projectives attain equality. Here *thin* means that every vertex space has dimension zero or one. Thus an oversized family on this 16-point poset would have to contain a module with dimension at least two at some vertex. The calculation includes nonconvex supports and permits zero maps between nonzero vertex spaces.

## Reducing arbitrary fields to integer arrow matrices

Write X for a nonzero thin indecomposable. A cover arrow is active if its linear map is nonzero. The active graph is connected on the support, since its connected components give a direct-sum decomposition. With no active arrows X is a simple. Each square of the four-cube has either both of its two-edge directed paths active or neither. Make a cubical complex K from the supported vertices, the active edges and each square with all four edges active. It is a subcomplex of the boundary of the geometric four-cube, which is a three-sphere. Consequently H₁(K;ℤ) is torsion-free. Indeed, integral Alexander duality identifies reduced H²(K;ℤ) with reduced H₀ of the complement, which is free abelian. The integral universal coefficient sequence injects the torsion of the finitely generated H₁(K;ℤ) into this group.

Suppose Ext¹(X,X)=0. For any additive cellular one-cocycle u on K, multiply each nonzero arrow e by 1+εu(e) over k[ε]/(ε²), leaving every zero arrow zero. This satisfies all square relations. The resulting extension of X by X splits precisely when changing vertex splittings by scalars makes u a coboundary. Hence H¹(K;k)=0. Freeness now gives H₁(K;ℤ)=0. The original nonzero scalars form a multiplicative one-cocycle on K. Its class is in Hom(H₁(K;ℤ),kˣ)=0, so rescaling vertex bases makes every active arrow one.

Each possible self-orthogonal indecomposable thus has a unique zero-one pattern and scalar endomorphisms. Its support vector v, indexed by subsets of {0,1,2,3}, satisfies vᵀμv=1. The Boolean Möbius matrix μ has entry (−1)^{|t∖s|} at s⊆t and zero elsewhere. This is the Euler matrix on simple-multiplicity vectors by inversion of the projective Cartan matrix. For integer zero-one patterns the normalized bar complex computing Ext is obtained over every field from the same bounded complex of free abelian groups: use chains of strictly comparable elements and the vertex Hom spaces. Reduction modulo a prime can only lower differential ranks and therefore can only increase the dimensions of the cohomology groups. Any positively Ext-orthogonal collection in any characteristic gives the same collection over ℚ. Distinct patterns still give distinct modules.

## Exact search

Split the four-cube into its two three-cube layers. The twelve arrows of a layer are ordered by increasing initial vertex u=0,…,7 and then increasing coordinate j=0,1,2 available to add. There are 418 commuting active-edge patterns on one layer. The four-cube mask uses the lower layer in bits 0–11, the upper layer in bits 12–23 and the vertical arrow at u in bit 24+u. For vertical mask V, lower pattern L and upper pattern U, the remaining square at any arrow a→b of the three-cube has the single condition L(a,b)V(b)=V(a)U(a,b). This gives 2,043,308 edge patterns, including the empty pattern. Ignoring unsupported isolated vertices, 431,913 have Euler square one. Taking connected patterns of Euler square one and adding the sixteen one-vertex simples gives **1,821 candidates** in **162** orbits under permutations of the four coordinates (the group has order 24).

Over ℚ and independently over 𝔽₂ all 1,821 are self-orthogonal. The algebra is the path algebra of the upwards Hasse quiver modulo the difference of the two paths around every square. The QPA engine constructs its ordinary right modules and confirms its dimension 81. In a row for X, `ext1_dimensions` on X and its first three successive syzygies tests Ext¹ through Ext⁴. These suffice because the global dimension of the four-cube is four. The stabilizer of the source acts on the target patterns, so only target-orbit representatives are tested. Expansion under all coordinate permutations gives the full ordered adjacency matrix. The lists of passing representatives agree over the two fields. There are **257,681** unordered mutually compatible pairs of distinct modules.

On a compatible pair Hom dimension equals the Euler value. Form the directed graph with an arrow X→Y for distinct compatible terms with nonzero Hom. No pair has arrows both ways. To test whether a compatible collection can contain any directed cycle, start with all 1,821 vertices. For each surviving vertex X restrict the directed graph to the surviving vertices compatible with X, including X. Drop X if its strongly connected component there consists of X alone. Every directed cycle whose members are mutually compatible survives every round, since it belongs to the restricted neighborhood of each of its members. The successive simultaneous population counts are **1,821, 170, 12, 0**. Thus every compatible collection admits an ordering in which its Euler matrix is triangular with diagonal entries one. Its rank is the size of the collection and cannot exceed the dimension 16 of the vector space of dimension vectors. This proves the bound over ℚ and hence over all fields by the reduction above. The program also verifies the lower bound by checking the clique of principal upper filters.

## Reproduction

Run these commands from the repository root.

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/self-orthogonal-pathologies/boolean_four_thin_rigid.py --output data/self-orthogonal-pathologies/boolean-four-thin-rigid-Q.json
uv run python experiments/self-orthogonal-pathologies/boolean_four_thin_rigid.py --prime 2 --output data/self-orthogonal-pathologies/boolean-four-thin-rigid-F2.json
```

The exact algebra engine was qpa-rust 0.2.1. NumPy 2.5.1 handles integer support vectors and Boolean arrays, and SciPy 1.18.1 supplies strongly connected components. The enumeration is deterministic. Both JSON files contain the ordered patterns, their self-orthogonal indices and the passing target representatives for each source orbit. The indices refer to the lexicographically sorted (support mask, edge mask) pairs. There are 74,269 passing source-orbit/target-stabilizer-orbit pairs.

| Local machine-readable output | SHA-256 |
|---|---|
| data/self-orthogonal-pathologies/boolean-four-thin-rigid-Q.json | 9329f399d1d88739f3a00dea8beab3f9431ff958e48d63422a7cfae65586aa71 |
| data/self-orthogonal-pathologies/boolean-four-thin-rigid-F2.json | 20a2728c269333f52e415f8e0b61dd808c2c45b18e69c4e96b53e2426af921e7 |

## Adding Auslander–Reiten translates

Over every field of characteristic zero or two, the same bound of **16** holds if the family may mix thin modules with the first and second Auslander–Reiten translates of thin self-orthogonal indecomposables in **either** direction. The rational and binary calculations each cover **5,173** distinct self-orthogonal indecomposable types, including **3,352** additional types. Modules of any dimension vector outside this specified collection are outside this calculation.

For each of the 162 thin orbits compute τ, τ⁻¹, τ² and τ⁻² via QPA's `d_tr` and `tr_d`. Discard zero modules and nonpositive Euler squares. Test higher Ext explicitly as before. Every nonzero translate here is indecomposable. Each translate permutes equivariantly with the four axes, and on the nonzero indecomposable classes where it is defined the reverse translate recovers the source. Thus its stabilizer is that of the thin input, and one isomorphism with a representative of a previously retained full orbit removes exactly a duplicate orbit. QPA compares actual modules of the same dimension vector. In the order 0,1,−1,2,−2, the cumulative counts of distinct self-orthogonal modules are 1,821, 3,031, 4,159, 4,666 and 5,173, in 162, 265, 359, 407 and 455 orbits. Among the 5,173 modules, 32 have endomorphism dimension two and the others have scalar endomorphisms. There are 1,223,313 distinct unordered compatible pairs; 152 pairs have maps in both directions. Idempotent vertices stay split over field extensions. The projective presentations defining the two translates stay minimal under extension of the coefficient field (all entries in their differentials are radical). Nonzero translates of geometrically indecomposable thin modules remain geometrically indecomposable. Ordered Hom and Ext commute with scalar extension, so each prime-field calculation applies over all extensions of that field.

With the added modules the vertex deletion procedure stabilizes on 177 vertices, with populations 5,173, 1,653, 959, 663, 639, 255, 177 and 177. To test the diagonal blocks of an arbitrary compatible family's Hom matrix, consider any strongly connected component of its directed nonzero-Hom graph. A component with at least two vertices survives this deletion and is a clique for mutual compatibility. On the surviving vertices initialize a symmetric relation by mutual compatibility, including all diagonals. For a related pair i,j restrict the nonzero-Hom graph to vertices related to both i and j. Remove the pair if i and j have different strongly connected components there. Every pair in the original component survives all rounds, since all its connecting paths can stay inside that component. The numbers of related distinct unordered pairs after successive rounds are 828, 360 and 360. Enumerating all cliques of the resulting relation and taking the integer determinants of their Euler submatrices gives the following counts.

| Size | Determinant 1 | Determinant 2 |
|---|---:|---:|
| 1 | 145 | 32 |
| 2 | 360 | 0 |
| 3 | 296 | 0 |
| 4 | 88 | 0 |

No larger clique occurs in this last relation. Every possible strongly connected diagonal block is therefore nonsingular, including the singletons removed earlier. The entire Euler matrix of a compatible family is block triangular by its strong components and is nonsingular. The 16-dimensional rank bound and the 16 projectives give the assertion.

```sh
uv run python experiments/self-orthogonal-pathologies/boolean_four_thin_rigid.py --include-ar-translates --output data/self-orthogonal-pathologies/boolean-four-thin-translates-Q.json
uv run python experiments/self-orthogonal-pathologies/boolean_four_thin_rigid.py --prime 2 --include-ar-translates --output data/self-orthogonal-pathologies/boolean-four-thin-translates-F2.json
```

The software versions are those above, with SymPy 1.14.0 for the determinants. In each JSON file the additional label pair is the index of a thin source pattern and its translate exponent. The two fields give identical labels and passing ordered-pair representatives.

| Local machine-readable output | SHA-256 |
|---|---|
| data/self-orthogonal-pathologies/boolean-four-thin-translates-Q.json | 9eb16980ec7e1df0d894c7ddd38dae711e3c661ac7f352e30162b62971cf8236 |
| data/self-orthogonal-pathologies/boolean-four-thin-translates-F2.json | e5217c529c34e924e8770f0377f53693b0c46a7b1c1f60f755f55c58aab03ea7 |
