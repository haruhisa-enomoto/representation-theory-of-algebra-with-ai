# The ordinary-equality tensor candidate

Date: 2026-09-10T12:35:02+09:00
Agent: /root
Status: first approximation verified-computationally over F_5; its ordinary-level consequence is proved/agent

The [proof](../../threads/homological-implications/notes/2026-09-10-123502-ordinary-algebra-delooping-is-not-tensor-additive.md)
gives the 4-, 10-, and 40-dimensional presentations and the extension
to every characteristic-five field. The computation uses qpa-rust
0.1.0 through `import qpa`, finite right modules, and paths traversed
from left to right. No particular engine commit is required.

Build and verify the first approximation:

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/homological-implications/verify_ordinary_tensor_candidate.py --build-first --first-only --certificate data/homological-implications/ordinary-tensor-candidate/first-certificate.json --output data/homological-implications/ordinary-tensor-candidate/first-verification.json
```

To verify the saved matrices without rebuilding, omit `--build-first`.
The certificate records the arrow matrices and map matrices of
Ω²Y→D_0, with dimensions (0,3,1,9)→(0,6,2,26). Its target lies
in Z_3 and restricts to a free rank-one dual-number module at b_s.
Its source restricts to the nonprojective simple. All 31 Hom-basis
factorizations must pass. The verification output explicitly records
`complete_derived_obstruction: false`.

The [direct transpose construction](../../threads/homological-implications/notes/2026-09-10-132041-direct-transpose-units-and-source-restriction.md)
rebuilds the same first approximation and passes the complete verification:

```sh
uv run python experiments/homological-implications/verify_ordinary_tensor_candidate.py --build-first --construction transpose --first-only --certificate data/homological-implications/ordinary-tensor-candidate/transpose-first-certificate.json --output data/homological-implications/ordinary-tensor-candidate/transpose-first-verification.json
```

The verifier also records `source_restriction_is_projective: true` for D_0.
This restriction retains the whole first algebra at the B-source vertex s,
including both a_s and b_s. A completed three-map obstruction may use this
test even when the b_s corner alone is nonprojective. Neither output contains
a completed second or third approximation.

The transpose output additionally checks that the restricted first map factors
through an injective. A second sufficient condition for a three-map obstruction
is that all three restricted maps do so, with noninjective restricted source.
This uses the stronger theorem in the linked construction note.

The second stable unit is now constructed and saved. Its source and target
have vectors (0,3,1,43) and (0,300,21,676). It is zero at b_s, and all
24 maps from its source to P_(a_s) are also zero there. Together with the
construction proof, this establishes the second stage's injective-factor
condition. The corner-check program checks the saved modules, map, source
and those vanishing statements; it explicitly does not independently certify
the unit's universal property. The completed reduction and its periodic endpoint are recorded below.

Regenerate the second unit, then run the smaller corner check:

```sh
uv run python experiments/homological-implications/verify_ordinary_tensor_candidate.py --build-second-unit --certificate data/homological-implications/ordinary-tensor-candidate/first-certificate.json --output data/homological-implications/ordinary-tensor-candidate/second-unit.json
uv run python experiments/homological-implications/verify_ordinary_tensor_candidate.py --certificate data/homological-implications/ordinary-tensor-candidate/first-certificate.json --check-second-unit-corner data/homological-implications/ordinary-tensor-candidate/second-unit.json --output data/homological-implications/ordinary-tensor-candidate/second-unit-corner-check.json
```

The checked unit was initially produced by the same maintained library from
scratch orchestration and copied to this data path without rebuilding it.

Produced local data:

- `data/homological-implications/ordinary-tensor-candidate/first-certificate.json`
- `data/homological-implications/ordinary-tensor-candidate/first-verification.json`
- `data/homological-implications/ordinary-tensor-candidate/transpose-first-certificate.json`
- `data/homological-implications/ordinary-tensor-candidate/transpose-first-verification.json`
- `data/homological-implications/ordinary-tensor-candidate/second-unit.json`
- `data/homological-implications/ordinary-tensor-candidate/second-unit-corner-check.json`

This certifies dell(A tensor B)>2 while dell A=dell B=1. It does
not certify a counterexample to allocation 45, which concerns ddell.
The reduced second target and the terminal third unit are now saved; the
third unit is invertible and fails the obstruction test.


The [endpoint note](../../threads/homological-implications/notes/2026-09-10-142527-split-type-reduction-and-periodic-tensor-endpoint.md)
proves the split-type reduction and records its exact boundary. Additional
local outputs are `data/homological-implications/ordinary-tensor-candidate/two-approximations.json`
and `data/homological-implications/ordinary-tensor-candidate/terminal-check.json`.
The first contains f_0 and f_1 with second target (0,3,2,46). The second
checks its periodic cokernel (0,0,1,3) and invertible third unit. It explicitly
sets both `complete_derived_obstruction` and `derived_level_two_certificate`
to false. It does not independently certify approximation universality.

Regeneration and the smaller saved-map check:

```sh
uv run python experiments/homological-implications/verify_ordinary_tensor_candidate.py --certificate data/homological-implications/ordinary-tensor-candidate/first-certificate.json --build-second-reduced data/homological-implications/ordinary-tensor-candidate/second-unit.json --output data/homological-implications/ordinary-tensor-candidate/two-approximations.json
uv run python experiments/homological-implications/verify_ordinary_tensor_candidate.py --certificate data/homological-implications/ordinary-tensor-candidate/two-approximations.json --check-terminal --output data/homological-implications/ordinary-tensor-candidate/terminal-check.json
```

The existing two-map file was copied from completed scratch construction;
the maintained terminal check passed. The maintained regeneration combines
the same projective reduction and the tested small-type routine, avoiding
the failed global minimalization on the unreduced target.
