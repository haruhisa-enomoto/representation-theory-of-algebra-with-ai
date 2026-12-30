# One-turn doubled-line certificates

Date: 2026-11-27T20:13:59+09:00
Agent: OpenAI Codex, boundary discovery agent

The four arrows are a:x→y, b:y→x, c:y→z and d:z→y; the normal forms use traversal order. The common zero turn is db. Presentation weights and Cartan blocks use vertex order y,x,z. The computations below apply over algebraically closed fields of characteristic zero. Structural statements valid in arbitrary characteristic are identified in the linked proof notes.

| Computation | Exact outcome |
|---|---|
| Hub-generated faithful images | Eight complete tables and six missing pencils. These comprise ten residual images, two free images and two smaller excluded free quotients. Maximum surviving brick length 16. |
| Endpoint-generated rows with uniserial x-to-z ring | 38 tables, 22 complete and 16 excluded. Maximum surviving brick length 16. |
| Square-zero x corner and two cotangent generators at the endpoints | 20 tables, seven complete and 13 excluded. Maximum surviving brick length 12. |
| Square-zero z corner and two cotangent generators, with x corner of order at least three | Seven complete tables and two missing weights. The 30-dimensional missing-weight quotient excludes both starting-endpoint orders four and five for all middle relations. |
| Both endpoint squares nonzero, generated at x with two cotangent generators | Five fixed complete tables and two missing weights. The common-square parameter line has a 21-ray cover, and the independent-square family off r=1 a 27-ray cover. The 38-dimensional terminal-order-four family misses (−2,0,3) identically. Maximum surviving brick length 12. |
| Linear overlap coefficient | One 27-dimensional family over the full coefficient line. A 24-ray, 44-cone refinement has 156 tangent pairs and 13 distinct positive facet normals. None is the dimension of a faithful brick generated at x. |
| Quartic hub relation | The 30-dimensional family has 27 rays, 50 cones and 177 tangent pairs. The 29-dimensional restricted resonance has 25 rays and 46 cones. The unrestricted 34-dimensional resonance has a missing weight (0,−1,1); its unique minimal ideal has a 33-dimensional quotient with 29 rays, 54 cones and 191 pairs. |

The ordinary finite-table records include the covering cones, compatible ordered ray pairs, certificates for maximal minors and the largest primitive facet-normal length. Pencil records give the integral class, base-point seed, target width and interpolation grid. The parameter records retain evaluation points, selected rows and coefficient vectors of minor polynomials, in ascending degree. For a finite parameter family the selected minors have no common root on its specified parameter domain. For the terminal-order-four missing weight, 43 exact transverse pencils certify a degree-42 polynomial identity. The finite set of candidates and the geometric use of the certificates are proved in these notes:

- [Démonet for either vanishing turn and the five-arrow consequence](../../threads/brick-semibrick-bicompact/notes/2026-11-29-121523-demonet-for-the-doubled-line-with-one-vanishing-turn.md)
- [Hub-generated bricks when the turn db vanishes](../../threads/brick-semibrick-bicompact/notes/2026-11-27-201246-complete-hub-generated-bricks-with-one-zero-turn.md)
- [The projective at x on the doubled line with db=0](../../threads/brick-semibrick-bicompact/notes/2026-11-27-201246-faithful-projective-at-the-start-of-the-surviving-turn.md)
- [One square-zero endpoint on the doubled line](../../threads/brick-semibrick-bicompact/notes/2026-11-29-120715-one-square-zero-endpoint-on-the-doubled-line.md)
- [The first jet of the endpoint ring on the doubled line](../../threads/brick-semibrick-bicompact/notes/2026-11-27-201246-first-jet-obstruction-and-stretched-endpoint-ring.md)
- [Four arrows with db zero: free z-spokes and central endpoint products](../../threads/brick-semibrick-bicompact/notes/2026-11-27-201246-four-arrows-with-one-zero-turn.md)
- [The coefficient in the first mixed endpoint overlap](../../threads/brick-semibrick-bicompact/notes/2026-11-27-201246-no-faithful-endpoint-brick-in-linear-overlap-pencil.md)
- [A quartic relation with nonzero V² coefficient](../../threads/brick-semibrick-bicompact/notes/2026-11-27-201246-one-quartic-hub-relation-with-a-pure-v-square.md)

## Reproduction

The replay ran under Linux x86-64 with Python 3.12.11, qpa-rust 0.2.1, python-flint 0.9.0, NumPy 2.5.1 and SymPy 1.14.0. The row computations use QPA right matrix modules and annihilators over Q. Modular searches nominate candidate weights and cones; the verification uses rational multiplication or the displayed integral polynomial normal forms. All seeds appear in the programs or in their output. From the repository root, run

```bash
set -o pipefail
uv run python tools/research_preflight.py --profile qpa
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_residual_endpoint_tables.py | gzip -n > data/brick-semibrick-bicompact/one-turn-hub-images.json.gz
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_uniserial_projective_rows.py | gzip -n > data/brick-semibrick-bicompact/one-turn-uniserial-endpoint-rows.json.gz
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_squarezero_start_rows.py | gzip -n > data/brick-semibrick-bicompact/one-turn-squarezero-start-rows.json.gz
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_squarezero_terminal_rows.py | gzip -n > data/brick-semibrick-bicompact/one-turn-squarezero-terminal-rows.json.gz
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_one_turn_remaining_rows.py | gzip -n > data/brick-semibrick-bicompact/one-turn-remaining-endpoint-rows.json.gz
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_endpoint_overlap_parameter.py | gzip -n > data/brick-semibrick-bicompact/one-turn-endpoint-overlap.json.gz
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_quartic_hub_relation.py | gzip -n > data/brick-semibrick-bicompact/one-turn-quartic-hub-relation.json.gz
```

The data files stay in the untracked repository data directory. The digests below cover the compressed bytes produced by `gzip -n`.

| Certificate | SHA-256 |
|---|---|
| one-turn-hub-images.json.gz | `5717e559ee4b5d0c21b74718089ccd96375b58dc2ef80e2c7c8e3a4bc823ced5` |
| one-turn-uniserial-endpoint-rows.json.gz | `42f4212869057c5cc15fcf5c90e69855fe1c37ac1a09332ab1d270344fc911d1` |
| one-turn-squarezero-start-rows.json.gz | `c49eeb57f6691d9b50b701e304ba2c66b6d8c2e513a0beaee78113575cd50b52` |
| one-turn-endpoint-overlap.json.gz | `a82df33295ee165e4be1e65e075615087323afe0575482363a735a0b8a099c31` |
| one-turn-quartic-hub-relation.json.gz | `edc680cdbfea4b31c87bc6224d248a189d6ee966d94fdbadb7447f105e3a7e89` |
| one-turn-squarezero-terminal-rows.json.gz | `ce475b49943e61f3fd3c57bc3f55b63078a52c692533dc0f624b4e3b44b78375` |
| one-turn-remaining-endpoint-rows.json.gz | `e01a3bd0758256e146049703bb45cb4d45ec8632accee232faab8a3cf5e6ede3` |
