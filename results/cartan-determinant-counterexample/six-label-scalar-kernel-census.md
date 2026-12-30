# Integer support census for the six-label table

Date: 2026-12-03. Agent: `/root/dg`. Status: verified-computationally, for the necessary integer support conditions specified below. The underlying mathematical obstructions are proved/agent, unaudited. The census tests all 2²⁵ binary kernel matrices on the split six-label table from the 𝔽₃ construction, assuming the [section of the complementary quotient](../../threads/cartan-determinant-counterexample/notes/2026-12-03-092250-small-asymmetric-kernels-at-the-scalar-vertex.md). None of the filters depends on the ground field. A surviving kernel is a remaining numerical possibility; its multiplication and global dimension are open.

| Successive necessary test | Labelled kernels | Orbits |
|---|---:|---:|
| (K D₀⁻¹)⁵=0 | 49,675 | 1,102 |
| Directed cycle on the four leaves, allowing loops | 41,208 | 901 |
| Projected commutator matching, allowing all nested actions | 12,444 | 282 |
| Joint nilpotence for the resulting components | 6,204 | 147 |
| Acyclicity of the forced bimodule top | 5,052 | 121 |
| Some pair of compatible action orders passes matching and joint nilpotence | 4,164 | 98 |
| Some such pair also has acyclic forced top | 3,924 | 93 |

Among the 93, only two orbits are [symmetric](../../threads/cartan-determinant-counterexample/notes/2026-12-03-092250-symmetric-return-ranks-on-the-six-label-cartan-table.md), of weights 4 and 5. One nonsymmetric orbit of weight 3 is eliminated by the two private heredity deletions and radical-cube-zero proof in the [sparse-kernel analysis](../../threads/cartan-determinant-counterexample/notes/2026-12-03-092250-small-asymmetric-kernels-at-the-scalar-vertex.md). After those three separate mathematical exclusions there are at most 90 orbits. No orbit has weight greater than 15. The JSON includes the least integer representative and one pair of action orders passing the three filters for each of the 93 orbits.

## Filter details

Use sites 0 through 4. The old projective is site 0. The four leaves may be relabelled arbitrarily, and transpose interchanges the two sides. Encode a matrix by bit 5i+j for entry (i,j). An order relation i→j in either thin space is encoded by the same bit. The dimension condition for projected cocenter surjectivity uses the following finite bipartite matching. On one side place a slot for each copy of a basis vector in Dᵢⱼ, i≠j, for which Kⱼᵢ=1. A slot may hit i if the left action j→i is allowed, and j if the right action i→j is allowed. The other side consists of the diagonal entries of K. Each slot lies in the span of these two diagonals, so the dimension of the commutator image is bounded by the maximum matching. The size-32 Boolean dynamic program tests if all diagonal entries can be matched. Radical diagonal coefficients act by zero on the one-dimensional arms. Suppressing other relations between the two coefficients can only increase this rank bound.

The graph on nonempty K entries joins cells linked by a possible thin action. Possible left actions require inclusion of source row support in target row support and a nonzero D corner; the right hand rule uses columns. Components of this graph split as D-bimodules under every actual law. If their matrices are K₁,…,K_r, all length-five products of K_i D₀⁻¹ must vanish over the integers. To obtain the common length bound, put V_j=Σ image(words of length j) on ℚ⁵, starting at V₀=ℚ⁵. These spaces decrease and V_{j+1}=Σ(K_i D₀⁻¹)V_j. Equality at one stage forces stabilization. Eventual vanishing from the square-zero relative bar result therefore implies V₅=0. Merging component parts preserves the condition, as a product of sums expands into mixed words.

A cell with no possible incoming action survives in the semisimple bimodule top T=K/(rad(D)K+Krad(D)). Right exactness gives surjections K^{⊗_D j}→T^{⊗_{D/rad D} j}. The former is degree-zero homology of the eventually zero derived tensor power. Thus the directed graph of T is acyclic, and the graph of necessarily surviving cells must also be acyclic.

The possible nonidentity actions on each thin factor form a strict partial order. A product of nonzero scalar actions around a cycle contradicts nilpotence, and a composite along two successive edges is still nonzero. The C++ enumerates the 4,231 labelled strict partial orders on five vertices by taking all subrelations of all 120 linear orders and keeping the transitively closed ones. Nonempty row sites are closed under any actual outgoing left action, and nonempty column sites are closed under outgoing right actions. Thus irrelevant empty sites can be omitted in the enumeration. Only maximal partial orders contained in the eligible relations need be tested: enlarging an order expands the commutator matching, merges components and deletes cells from the forced top. All three necessary conditions weaken under this enlargement. No algebraic consistency between a witness left order and witness right order is asserted.

## Reproduction

The [C++ enumeration](../../experiments/cartan-determinant-counterexample/six_label_scalar_kernel_census.cpp) and [Python runner](../../experiments/cartan-determinant-counterexample/six_label_scalar_kernel_census.py) produce `data/cartan-determinant-counterexample/six-label-scalar-kernel-census.json`. No QPA operations are invoked. The computation concerns only binary supports, finite sets and integer matrices. All products have length at most five, with individual factor entries bounded by five, so each entry has absolute value at most 5⁹, inside the signed 64-bit arithmetic. The backend used g++ 11.4.0 (Ubuntu 11.4.0-1ubuntu1~22.04.3), C++17 and Python 3.12.11 on Linux x86_64. No random seed or external data is used.

From the repository root:

```sh
uv run python experiments/cartan-determinant-counterexample/six_label_scalar_kernel_census.py --output data/cartan-determinant-counterexample/six-label-scalar-kernel-census.json
```

Expected SHA-256 of the JSON output: `9dcf32eeed99f793c77d2d2af532c8dfa92bb58b8da562b74a4e31c55bd2fd46`. The runner validates representative counts and total orbit sizes against the counters from the C++ enumeration. The internal partial-order count is checked against 4,231. The known weight-three and symmetric survivors provide low-weight checks. The source emits only the orbits passing the final filter plus cumulative counts.

## Simultaneous thin representations on every residue support

A second certificate realizes all 93 survivors by ordinary split algebras over **every field**. The realizations attain the exact vanishing HH₀(D,K)=0, the acyclic actual bimodule top, and the joint nilpotence of the Euler matrices of the components on the thin cells. Their global dimension is infinite.

Here are the construction and its verifiable inputs. For each of the 93 masks choose two strict partial orders P,Q on the five sites, the nonidentity action supports of U and W respectively, using the [coefficient verifier](../../experiments/cartan-determinant-counterexample/verify_six_label_thin_realizations.py). Set Q′=Qᵒᵖ, the action support on the dual W*. In the corner indexed by a→b (elements of D_ba), give a subspace of k² acting on U and W*. At each diagonal use the common scalar line k(1,1). If exactly one of P,Q′ contains a→b, use that coordinate axis. If neither contains it use zero. For corners in both use either k(1,1) or k², according to the `shared_off_diagonal` bitmask in `thin.json`. The five corner possibilities have bases consisting only of (1,0),(0,1),(1,1), or the empty basis.

These subspaces form a split basic matrix algebra H inside Mat₅(k)×Mat₅(k). The verifier checks every product of two basis elements in every composable triple of corners, using coordinatewise multiplication; every resulting integer vector lies in the prescribed corner in every characteristic. Each factor acts upper triangularly in a linear extension of its order, hence the off-diagonal terms span a nilpotent ideal, and the residue of H is k⁵. Each dimension dim H_ba is at most (D₀+K)_ba. Choose a k⁵-bimodule V with exactly the nonnegative residual dimensions, inflated to H on both sides, and put D=H⋉V with V²=0. This realizes C_D=D₀+K. The two matrix projections give genuine left D-modules U and W*, and dualizing the latter gives the right D-module W. The prescribed K cells span a D-subbimodule of U⊗W, as the verifier checks on every active coordinate action.

Form I=(U⊗W)/K, and F=D⋉I with I²=0, using the D-actions just constructed. The scalar vertex extension with corners k,F and arms U,W has WU=0, UW the quotient onto I; both actions of I on the arms vanish. The bimodule quotient and WU=0 give the Morita-context identities, so this is associative. It has the original full six-label Cartan table, a section of F→D, and precisely the chosen multiplication kernel.

For the exact coefficient trace, a functional on K modulo D-commutators is a scalar zᵢ per diagonal cell, with zero allowed at missing diagonals. An entry in D_ba projecting to (x,y) imposes xz_b=yz_a if K_ab is present. The filler acts as zero. Thus the equations are all of the form z_a=z_b or z_i=0. In every certificate every equality component contains a vertex forced to zero. The verifier also checks directly that the actual top graph is acyclic and all length-five Euler words of the actual action components vanish, including for the fourteen pairs of orders differing from the first census witness. The decomposition into components on coordinate cells is the indecomposable decomposition since every D-bimodule endomorphism preserves each one-dimensional cell and uses the same scalar on linked cells.

At the central site 0 the filler has dim V₀₀=2+K₀₀. All off-diagonal products in H have zero diagonal, and every radical element of H kills V. Hence these are primitive loops. In the full six-site algebra the additional products through the scalar site belong to the separate summand I and cannot contribute to V. The quotient onto the residue algebra plus any one chosen filler loop has a section given by the vertex idempotents and its square-zero lift. That quotient has a dual-number factor with a periodic simple, and its Yoneda extensions inject into those of the full algebra. All 93 laws therefore have infinite global dimension, with no resolution computation required.

The verifier produces `data/cartan-determinant-counterexample/six-label-thin-realizations.json`. The verifier uses the census witness directly for 79 supports and lists explicit replacement order pairs for the other 14. It determines the shared lines by starting at the common one-dimensional corners and closing under factors of shared two-step paths. The final multiplicative closure is checked directly, so no sufficiency assumption about this recipe is required. To regenerate from the repo root:

```sh
uv run python experiments/cartan-determinant-counterexample/verify_six_label_thin_realizations.py data/cartan-determinant-counterexample/six-label-scalar-kernel-census.json --output data/cartan-determinant-counterexample/six-label-thin-realizations.json
```

Expected SHA-256 of the thin realization certificate: `dd8fa09fb5879b0014df1db7cec3fdabe1d47e3f8317cca0a585fa424caf0138`.

## Residual cuts from deleting one vertex with a loopless square-zero corner

Suppose a split finite-global-dimension algebra has a loopless radical-square-zero corner after deleting a single vertex. Its Cartan determinant is one by the [loopless corner theorem](../../threads/cartan-determinant-counterexample/notes/2026-12-03-093611-one-vertex-complement-of-a-loopless-radical-square-zero-corner.md). To apply this theorem to D, tentatively omit each vertex and test that all retained diagonal dimensions are one and that there is no triple of distinct retained indices i,j,k with dimensions Dᵢⱼ,Dⱼₖ,Dᵢₖ all nonzero. These conditions guarantee every product of two radical elements of the retained corner is zero. Before applying the test one may successively remove forced scalar leaves with a unique neighbor and one-dimensional arms in both directions, as in the preceding sparse-kernel proof. We tested all such choices and report the shortest certificate per orbit. Each forced pivot is a scalar Schur complement and preserves determinant −1. No nonpositive diagonal occurred in the reported cuts.

Nine orbits satisfy the test before any pivot: 2210, 3492, 3501, 82226, 90426, 91451, 101775, 116136, and 116141. Three additional orbits 224, 2246 and 2274 satisfy it after removing 3 and 4. This excludes 12 orbits representing 432 labelled masks. Both symmetric orbits and the previously excluded weight-three orbit occur in this set. The separate four-label obstruction at mask 2402 adds one orbit of size 24. The resulting union excludes 13 of 93 orbits and 456 of 3,924 labelled masks, leaving **80 orbits, or 3,468 labelled masks**, after these particular criteria. The 93 constructed laws themselves all remain singular by their explicit filler loops regardless of this additional cut.

Run `uv run python experiments/cartan-determinant-counterexample/six_label_scalar_corner_cuts.py data/cartan-determinant-counterexample/six-label-scalar-kernel-census.json --output data/cartan-determinant-counterexample/six-label-scalar-corner-cuts.json`. Expected SHA-256 of the corner certificate is `499cc854fa1e24da35d2369ba4ac7950bdbbfebc23af350047c61686ffb3fcb7`.

The [corner test](../../experiments/cartan-determinant-counterexample/six_label_scalar_corner_cuts.py) writes `data/cartan-determinant-counterexample/six-label-scalar-corner-cuts.json`. The general exclusion follows from the [loopless corner theorem](../../threads/cartan-determinant-counterexample/notes/2026-12-03-093611-one-vertex-complement-of-a-loopless-radical-square-zero-corner.md). For mask 2246 there is also a [direct three-label proof](../../threads/cartan-determinant-counterexample/notes/2026-12-03-093611-an-elementary-exclusion-of-a-three-label-negative-unit.md). The [four-label calculation](../../threads/cartan-determinant-counterexample/notes/2026-12-03-093611-all-multiplications-on-a-four-label-negative-table.md) excludes mask 2402 after one leaf deletion.

## A single loop in the retained radical-square-zero corner

Omitting one vertex of D gives another sign test when every closed path of the retained corner is a power of one loop. The finite-global-dimension hypothesis on D in this calculation is the same section hypothesis used in the preceding cuts. Exactly one retained diagonal has dimension two, all the others have dimension one, and all off-diagonal spaces incident with that first site have dimension at most one. Its local radical therefore annihilates those spaces. We check that the off-diagonal support is acyclic and that no two composable arrows on three distinct vertices have a nonzero endpoint corner. Every radical product in the retained corner is then zero. The [one-loop theorem](../../threads/cartan-determinant-counterexample/notes/2026-12-03-100228-the-first-additional-cycle-in-a-one-loop-corner.md) gives the contradiction to determinant −1.

The test removes twelve additional orbits of size 48, in each case by omitting the center with no preliminary leaf deletion. The remaining **68 orbits represent 2,892 labelled masks**. These are the survivors of these necessary conditions on a section, among the 93 input orbits; no finite-global-dimension realization is known. The certificate lists the kernel mask, multiplicity, matrix, omitted vertex, loop site and topological order for each exclusion. The calculation uses exact integer comparisons on the input matrices with Python 3.12.11.

```sh
uv run python experiments/cartan-determinant-counterexample/six_label_scalar_corner_cuts.py data/cartan-determinant-counterexample/six-label-scalar-kernel-census.json --after-loopless data/cartan-determinant-counterexample/six-label-scalar-corner-cuts.json --output data/cartan-determinant-counterexample/six-label-scalar-one-loop-cuts.json
```

The SHA-256 of the new JSON certificate is `4a43d46e78eec7caccb8c85ff7f00b8f79c0d42b35ffda0dc628eedc774a73cd`.
