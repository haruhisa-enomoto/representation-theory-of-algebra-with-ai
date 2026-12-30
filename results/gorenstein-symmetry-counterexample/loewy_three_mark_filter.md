# Nonsimple marks over monomial algebras of Loewy length at most three

All computations use exact coefficients in F₂ and QPA 0.2.1. The input H below is specified by the opposite algebra B, so its left modules are the right QPA modules. The two vertices are 0 and 1. Each quiver contains `a:0→1`, `b:1→0` and `x:0→0`. The four variants add, respectively, no arrows, `y:1→1`, `c:0→1`, or both extra arrows. For each quiver choose any nonempty subset of the composable length-two words as the surviving paths. Kill the other quadratic words and every cubic path. Counts concern presentations, allowing coincident isomorphism types.

At each presentation test every nonsimple brick V of dimension vector `(1,1)`, `(1,2)` or `(2,1)` over F₂. The loops at any two-dimensional fibre have square zero on these modules since they are nilpotent of dimension two, so they are individually conjugate to zero or a single Jordan block. Each vertex has at most one loop, allowing these simultaneous normalizations; the other arrow matrices run over every binary matrix. QPA checks the relations and computes the endomorphism dimension and isomorphism classes. Every vertex vector has positive entries in the specified search.

For a brick V, condition 2 in [the directed-duplicate construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-08-134539-the-comparison-for-directed-duplicates-of-a-reflexive-mark.md) determines the return uniquely up to isomorphism: `U≈Hom_H(V,H)` by ordinary degree zero, and μ is the usual evaluation. For each projective column P_j write `m_j=dim Hom(V,P_j)`. If some column with m_j>0 has finite injective dimension, finite injective dimension of Z would force both V and H to have finite injective dimension. The two finitistic dimensions of a finite monomial algebra are finite (alternatively use its syzygy finiteness), so then H is Gorenstein, and the radical last-projective-term argument excludes V. This allows a quick rejection using QPA-certified injective dimensions 0, 1 and 2. We also reject zero returns.

For the remaining columns the Ext¹ maps must satisfy `dim Ext¹(X,P_j)=m_j dim Ext¹(X,V)` for every syzygy X of V, including V itself. The same equality must hold for every indecomposable summand X occurring arbitrarily late in the syzygies of any simple. This follows by dimension shifting from finite injective dimension of the column of Z and the direct-sum decomposition of the actual comparison maps. QPA constructs syzygies, indecomposable decompositions, isomorphism tests and Ext groups. The script closes each finite syzygy graph and checks all relevant vertices; finiteness also follows from the monomial syzygy theorem. Graph paths of length at least the number of vertices necessarily include a cycle, and every vertex downstream from an actual cycle occurs at arbitrarily high degrees. These dimension tests are necessary only; a surviving record would require checking the comparison maps themselves.

The empty quadratic subset gives radical-square-zero algebras, which the [general return-pairing proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-08-141659-the-return-pairing-for-a-nonsimple-reflexive-duplicate.md) treats separately.

| Extra arrows | Presentations | Brick inputs | Passing return-support filter | Passing first Ext dimensions | Finite pd after syzygy closure | Infinite pd and failing full dimension tests |
|---|---:|---:|---:|---:|---:|---:|
| None | 31 | 94 | 81 | 33 | 14 | 19 |
| y | 255 | 1,022 | 1,014 | 122 | 0 | 122 |
| c | 255 | 2,298 | 2,234 | 175 | 62 | 113 |
| y,c | 4,095 | 49,146 | 48,594 | 982 | 0 | 982 |
| Total | 4,636 | 52,560 | 51,923 | 1,312 | 76 | 1,236 |

No candidate survives in this exact finite scope. The four presentation families were rerun over GF(2) from the repository root with the following command.

```sh
for shape in 0 1 2 3; do
    uv run python experiments/gorenstein-symmetry-counterexample/loewy_three_mark_filter.py "$shape"
done > data/gorenstein-symmetry-counterexample/loewy_three_mark_filter.jsonl
```

The output contains one deterministic JSON record per quiver and has SHA-256 `bf5aea86eabf5e78ead7f34e73f8e5b131450bb29ed8df7290077fcfa11071a0`. The status is verified-computationally on these four finite input families. [Program](../../experiments/gorenstein-symmetry-counterexample/loewy_three_mark_filter.py).
