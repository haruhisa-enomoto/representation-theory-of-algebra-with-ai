# Primitive injective resolutions for the rank-one Cartan example over GF(3)

Date: 2026-12-04T23:58:28+09:00
Agent: Codex and Codex subagent cubic_rows
Status: verified-computationally for the four primitive injectives of this algebra over GF(3).

The algebra has vertices B,N. In path traversal order the arrows are aᵢ:B→N for i=1,2 and bᵢⱼ:N→B for i=1,2 and j=1,2,3. Impose the relations

    aᵢ bₗⱼ=0 (i≠l),          a₁ b₁ⱼ=a₂ b₂ⱼ,
    bᵢ₃ a₁=bᵢ₂ a₂,            bᵢ₃ a₂=bᵢ₁ a₂+bᵢ₂ a₁,
    bᵢⱼ aₘ bₗₕ=0.

They hold by composition in the endomorphism presentation. They leave at most 2 vertex paths, 8 arrows, 11 independent length-two paths and 4 independent length-three paths, accounting for the full dimension 25. The right projective dimension vectors in vertex order B,N are (4,6) and (6,9). The calculation takes each first syzygy through its last projective and checks the top and dimension vector there and at every preceding stage. Each pair in the table is the multiplicity vector in the corresponding projective term, from degree zero onward.

| Side | Injective | Projective terms |
| --- | --- | --- |
| right | B | (3,0), (8,0), (0,4) |
| right | N | (4,0), (10,0), (0,5) |
| left | B | (0,4), (5,0) |
| left | N | (0,8), (10,3), (4,0) |

The deterministic calculation uses qpa-rust 0.2.1 under Python 3.12.11. It treats left modules as right modules over the opposite bound algebra. Run from the repository root with the following commands.

```bash
uv run python tools/research_preflight.py --profile qpa
mkdir -p data/gorenstein-symmetry-proof
uv run python experiments/gorenstein-symmetry-proof/rank-one-cartan-grade-two-gf3.py > data/gorenstein-symmetry-proof/rank-one-cartan-grade-two-gf3.json
```

The JSON lists the dimension vectors, tops and projectivity flags for all eleven stages. Its SHA-256 is `b91b6608413dc0d792c7b95439fc61f9f3eecf4aaf295a8545c7e6c278b7df68`. The assertion over arbitrary fields has a separate algebraic proof. [The 25-dimensional algebra and its second regular Ext](../../threads/gorenstein-symmetry-proof/notes/2026-12-04-235746-a-regular-dimension-two-algebra-with-a-rank-one-cartan-matrix.md)
