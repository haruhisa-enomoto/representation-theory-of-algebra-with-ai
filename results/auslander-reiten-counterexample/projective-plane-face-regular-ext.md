# Regular extensions on the six-vertex triangulation of the real projective plane

The source simple of the face-poset incidence algebra has the following extension dimensions into its regular module. OpenAI Codex computed them on 2026-12-08 by minimal projective resolutions in QPA.

| Field | Hom | Ext¹ | Ext² | Ext³ | Projective dimension |
|---|---:|---:|---:|---:|---:|
| ℚ | 0 | 0 | 0 | 31 | 3 |
| 𝔽₂ | 0 | 0 | 1 | 32 | 3 |
| 𝔽₃ | 0 | 0 | 0 | 31 | 3 |

Number the perimeter vertices 0,…,4 modulo 5, and write 5 for the last vertex. For each i use the two triangles {5,i,i+1} and {i,i+1,i+3}. Every vertex link is a pentagon; this is a connected closed surface of Euler characteristic one, hence the real projective plane. Its face poset has 32 vertices including the empty face, with arrows from each face to its one-vertex enlargements. The relations commute every diamond by identifying its two paths. The incidence algebra has dimension 153. Use finite right modules and the simple at the empty face.

For each of the 31 nonempty faces its projective coefficient contributes exactly one extension, in degree three, in every tested field. All the dependence on characteristic is at the empty-face projective. There the degree-two and degree-three classes over 𝔽₂ are respectively the two positive reduced cohomology classes of the real projective plane, shifted by one. The [link formula](../../threads/auslander-reiten-counterexample/notes/2026-12-08-141146-links-of-faces-compute-regular-extensions-for-simplicial-products-of-homological-augmentations.md) predicts these numbers and gives its all-field scope. This 153-dimensional example calibrates the formula using an algebra of finite global dimension.

## Reproduction

The input consists of the above deterministic faces and arrow relations. CPython 3.12.11 and qpa-rust 0.2.1 constructed the quotient, projectives, simple, successive syzygies and Ext¹ dimensions to every projective. A fourth syzygy check bounds all higher groups. From the repository root run

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-counterexample/check_face_poset_regular_ext.py
```

The local output is `data/auslander-reiten-counterexample/projective-plane-face-regular-ext.json`, SHA-256 `21ae2e6dc5157a98033d62a57d3fffcc45df019bc6e74d1d828ef3fe28f0f38a`. It records the ordered faces and every projective column. Passing `--check` verifies an existing output.
