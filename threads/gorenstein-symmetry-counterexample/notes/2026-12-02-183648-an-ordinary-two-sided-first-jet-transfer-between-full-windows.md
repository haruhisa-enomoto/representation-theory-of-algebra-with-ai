# An ordinary first-jet transfer between two full Weyl windows

Date: 2026-12-02T18:36:48+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred.

There is a cyclic square-zero transfer over ℚ that advances the binary-form roots and kills every ordinary first jet at a specified pair of layers. The jet step carries all the positive-width arrows of its target. The construction needs a longer input window. Its first input layer has the wrong Euler sign for a finite regular side. This obstruction survives arbitrary changes of the other links preserving the indicated root sequence at this link.

## Passing from a window of depth 2d+1 to depth d

Use the graded algebra R over ℚ[u], with u central of degree one, a,g:L→V of degree zero and b,h:V→L of degree one. Its only extra equations are ba=u on L and ahg−gha=ua. This is the [two-arrow Weyl coefficient](2026-12-02-163118-additive-weyl-kronecker-boundary.md) with the optional quadratic equation and external parameter omitted. Set D equal to ah on V and ha on L. Thus [D,a]=0 and [D,g]=ua. Denote the ordinary directed window of homogeneous components on layers 0,…,l by B_l. Let P_i be the pair of right projectives at layer i in the long window B_(2d+1). At output layer j take the pair of cokernel rows of
```
P_(2j) ──(u,D)ᵗ──→ P_(2j+1)².
```
The initial arrow is monic. The reductions ba→u, gha→ahg−ua on words over ℚ[u] terminate (degree-lex with g>a) and their leading words have no overlaps. All path spaces are free over ℚ[u], so multiplication by u is injective.

A homogeneous f of width w in the output algebra acts on the source rows by uʷf, and on the doubled target rows by the matrix
```
                 ( uʷf              0 )
                 ( uʷ⁻¹[D,f]       uʷf ).
```
For width zero the lower-left entry means the actual quotient of [D,f] by u; the two displayed horizontal identities and the Leibniz rule ensure divisibility. Both entries have width 2w. The commutator rule makes the matrices multiplicative. Their product with the column (u,D)ᵗ is the column with entries u,D applied after uʷf. They therefore induce the full left B_d action on the ordinary cokernel bimodule Q. No further operation on the input layers is needed for b or h.

On a module normalized by u=id at every layer, the row projection (x,y)↦y−Dx identifies the ordinary cokernel with the original color space, and the cone has zero negative cohomology. Substituting in the matrix shows that the induced action is the original action of f. Thus Q returns every such normalized module on the shorter interval.

At any even input layer 2j followed by 2j+1, take a module supported just on these two layers. For any finite-dimensional space Y with endomorphism S, take initial color spaces Y², terminal color spaces Y, and a=id at each layer. Put
```
g_initial = ( S  0 ),      g_terminal=S,      u=b=(I,0),      h=(0,I).
            ( I  S )
```
Here h g_initial−g_terminal h=u, and all equations hold. The map (u,D)ᵗ at this pair is the identity on Y². At all the other sampled pairs it is a map between zero spaces. Hence Q annihilates the entire module in the derived category. For indecomposable S it is indecomposable, since its endomorphisms are exactly those of (Y,S).

## An ordinary return to the longer window

Take d≥3. The initial d+1 layers of the long window give the idempotent e and the subalgebra eB_(2d+1)e=B_d. Use induction along this corner as the return E, with ordinary bimodule B_(2d+1)e. On the normalized positive roots it produces their full long-window extensions in degree zero. On a jet supported at the initial pair it produces the very same jet, extended by zero.

Here are the resolution bounds for these two assertions. The relative bimodule resolution of R over ℚ[u] has generators given successively by the vertices, the four arrows and the two defining relations, the latter all of width one. It is the path-algebra differential on arrows followed by the sum over cuts of each relation. To see exactness, filter by the normal-word order. For the leading monomial algebra the pieces indexed by a word are the usual cuts between a left and a right normal word, with either a marked arrow or a marked relation. For a normal word the vertices and edges form an interval augmented by that word. For a word with one forbidden occurrence, the surviving cuts are the interior cuts of that occurrence, the marked-arrow terms run over all its letters, and its marked-relation term fills their sole cycle (the two end cuts are zero). For two or more forbidden occurrences there are no terms, since the leading words have no overlaps. This gives the exact augmented resolution; triangular reduction lifts it to R. Each term is projective as a right R-module since the left word spaces are free over ℚ[u]. The resolution is consequently right split and may be tensored with either of the indicated graded left modules.

The homogeneous extension of a normalized root to all nonnegative degrees is free over ℚ[u] on its degree-zero spaces. Its resulting graded projective resolution is generated in degrees 0,1. For a jet supported on degrees 0,1 the vertex modules over ℚ[u] have projective resolutions on generators in degrees at most two. Indeed they are sums of truncated u-strings supported there. The three terms of the relative resolution tensored with the jet therefore have graded projective resolutions over R generated in degrees at most three. This follows by inducing the ℚ[u]-resolutions at each vertex; all inducing modules are free over ℚ[u]. Totalization, or successive lifts of the finite resolution to projectives, gives a bounded projective resolution within the same generator-degree bound. Restrict either resolution to 0,…,d. Its projectives are the actual vertex projectives on that interval. Induction takes each back to the corresponding projective restricted to 0,…,2d+1, with the same path matrices in every differential. It therefore computes precisely the long-window module claimed above.

For the third link use the known ordinary horizontal reflection F on B_d, with its formulas on b,h. Its derived tensor advances the [normalized roots](2026-12-02-163118-additive-weyl-kronecker-boundary.md) of horizontal dimensions (n,n−1). Starting at B_d the circuit E, Q, F advances each of them in degree zero and kills the initial-pair jet. The three ordinary links are a single square-zero bimodule over the product of the three phase algebras.

## The earliest input column in the Euler test

Let K be the horizontal Kronecker algebra, C₀ its Cartan matrix with left projectives in columns, and H=C₀⁻ᵗ. An object constant across all layers with horizontal dimension vector r has Euler pairing rᵗHv into a class supported only at the initial layer with vector v. This holds for arbitrary later coefficients: the full Euler matrix is upper triangular, with first block column (H,0,…)ᵗ. The root vectors r span the horizontal plane and lie in arbitrarily late images at the long-window phase. The [necessary graded comparison for either finite regular side](2026-12-02-150432-when-a-return-across-one-hereditary-layer-forces-symmetry.md) must preserve Euler pairings from those roots into every test class through Q. On roots Q is the identity across the repeated layers, whereas its class on a pure initial input v is the pure initial output −v. Taking rᵗHv≠0 contradicts this comparison. Both regular injective dimensions of the constructed cyclic algebra are infinite. The argument depends only on these two actions of Q, not on the particular induction or reflection elsewhere in the cycle.

Two successive first-jet steps combined into one link would give a positive first column. There is a further obstruction even if a single ordinary realization has been found for their composite. Suppose it fixes the repeated horizontal plane and sends pure inputs at 0 and 1 to pure initial outputs with respective matrices I and −2I, as the composite does. If G₁₀ denotes the input Cartan block from 0 to 1, the next input Euler column paired with a repeated vector is H−HG₁₀ᵗH. Its equality with −2H forces G₁₀=3C₀. This matrix has zero entry from V to L. It cannot occur when the first transition carries b:V→L nontrivially on the given roots. For such two consecutive input columns, a finite-side construction must change either the column actions or their support. This calculation assumes no assertion about an ordinary realization of the composite.
