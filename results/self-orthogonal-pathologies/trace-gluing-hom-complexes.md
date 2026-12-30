# Exact Hom complexes in the two-branch trace gluing

Date: 2026-12-05T21:01:02+09:00
Agent: Claude Fable 5.2
Status: verified-computationally over ℚ for the finite lists of modules stated below

The [note](../../threads/self-orthogonal-pathologies/notes/2026-12-05-210102-a-common-top-kronecker-slopes-and-an-exact-check-of-the-trace-gluing.md) reads the trace gluing of this thread through Kronecker points and slopes. This computation checks its Hom complexes on the marked pencil and on the centered intervals. It concerns the glued dg category only. It does not check the tilting equivalence with an ordinary algebra or any global dimension.

## The glued dg quiver

Left modules are covariant diagrams, and a word g₂g₁ means g₁ first. A seed is a quiver with quadratic relations ρ=Σc·g₂g₁. Its dg model has the arrows in degree 0 and one generator of degree −1 for each relation. The glued dg quiver has

- two copies S and T of this model;
- for each of two branches, generators p_v, p_g, p_ρ from S to T in degrees 0, −1, −2, one for each vertex, arrow and relation, with the differential of the diagonal bimodule resolution, twisted on the second branch by the automorphism σ;
- for the trace cell, generators θ_v, θ_g, θ_ρ from S to T in degrees −1, 0, 1, in the direction opposite to g and ρ, with dθ_v equal to the dual differential plus c₁(v)p¹_v−c₂(v)p²_v.

Here c₁ and c₂ are the indicator functions of the two trace vertices. Dropping the θ generators gives the dg model of the ordinary algebra (seed)⊗(Kronecker quiver), with its second arrow twisted by σ.

For strict modules Z,W in degree zero, RHom(Z,W) is computed by the complex of derivations: C⁰ is the product of Hom(Z(v),W(v)) over the vertices and of Hom(Z(s(g)),W(t(g))) over the generators of degree 1, and Cⁿ is the same product over the generators of degree 1−n. Every word acting on such a module has degree zero, so the differential involves no signs beyond the coefficients of d.

The two seeds.

- **Pencil.** Vertices s,u,v; arrows a_l:s→u for 1≤l≤r and b,c:u→v; relations (c−l·b)a_l=0; σ scales a_l by l+1. Mark i has one-dimensional spaces, a_i=b=1, c=i and the other a_l zero. The branch maps are 1 and (i+1 at s, 1 at u and v). The traces are taken at s and u.
- **Intervals.** Vertices s,0,1,2; arrows z,h,x from level i to level i+1 and m:s→0; relations hz=zh, xz=zx, hx−xh=zx between levels 0 and 2, and hm=0; no twist. The interval [−n,n] has spaces of dimension 1 at s and 2n+1 at the levels, h=diag(−n,…,n), x the shift, z the identity, and m the middle basis vector. The branch maps are 1 and 1/(2n+1). The traces are taken at s and 0.

## Exactness

The program checks d²=0 on every generator as an identity of formal words with the Leibniz signs. It solves for the matrices θ_g and checks all module equations in exact rational arithmetic. Ranks of the differentials are computed modulo the prime 2147483629; they are lower bounds for the rational ranks. Three cases give exact rational dimensions.

- No modular cohomology in positive degrees. Descending induction from the top degree, using rank Dₙ+rank Dₙ₋₁≤dim Cⁿ, shows that every rational rank equals the modular one.
- A diagonal pair with modular cohomology (1,1,0,0) and Euler characteristic zero. The identity gives H⁰≥1.
- Cochain spaces of dimension at most 400. The ranks are recomputed over ℚ.

Every pair in this run falls under one of the three cases. The program also tests D²=0 modulo the prime on random vectors.

## Results

Entries are the dimensions of H⁰,H¹,H²,H³ of RHom(row, column).

| Family | Without the trace cell | With the trace cell |
|---|---|---|
| Pencil, 7 marks | diagonal 1100, all other pairs 0000 | 1000 for all 49 ordered pairs |
| Pencil, 3 marks, σ trivial | not computed | diagonal 1000, all other pairs 1011 |
| Intervals, 0≤n≤6 | diagonal 1100, all other pairs 0000 | 1000 for all 49 ordered pairs |
| Intervals, 0≤n≤6, second branch map 1 | not computed | no lift for n≥1; the pair (0,0) gives 1000 |

The Euler characteristic of the glued complex is 1 for every pair. The glued pencil quiver with 7 marks has 7, 33, 35, 14 generators in degrees 1, 0, −1, −2. The glued interval quiver has 4, 29, 26, 8. The largest cochain space has dimension 4,097.

Reproduce from the repository root. The run took 37 seconds.

```sh
uv run python experiments/self-orthogonal-pathologies/trace_gluing_hom_complexes.py --pencil 7 --intervals 6 --output data/self-orthogonal-pathologies/trace-gluing-hom-complexes.json
```

The run used Python 3.12.11 and NumPy 2.5.1. The JSON records, for every ordered pair, the cochain dimensions, the ranks, the cohomology and which exactness case applies. Its SHA-256 is fbb987f59c0cefc6fef338d62f5a94cd8e091b1d1d972009eb18f507911aba25.

## Seed tables with QPA

A second [program](../../experiments/self-orthogonal-pathologies/orthogonal_sphere_seed_tables.py) computes Hom and Ext between the seed modules with QPA over ℚ, for right modules. Entries are the dimensions of Hom, Ext¹, Ext², Ext³, and also Ext⁴ in the last row.

| Algebra | Dimension | Modules | Diagonal | Other ordered pairs |
|---|---:|---|---|---|
| Pencil seed, 7 marks | 19 | the 7 marks | 1000 | 0010 |
| Three levels of [h,x]=x | 15 | intervals, 0≤n≤5 | 1100 | 0000 |
| The same with the marked vector | 22 | marked intervals, 0≤n≤5 | 1000 | 0010 |
| Four levels of the enveloping algebra of sl₂ | 56 | simple modules of dimensions 1,…,5 | 10010 | 00000 |

```sh
uv run python experiments/self-orthogonal-pathologies/orthogonal_sphere_seed_tables.py --marks 7 --intervals 5 --sl2 5 --output data/self-orthogonal-pathologies/orthogonal-sphere-seed-tables.json
```

The run used qpa-rust 0.2.1 and took 10 seconds. The SHA-256 of the JSON is 7d3a8be09c7151463d66986022198dbd3b0669bd8c41e69597e7f942feaefbef.
