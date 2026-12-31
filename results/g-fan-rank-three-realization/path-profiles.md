# Decisions on the remaining September rank-three subdivisions

Date: 2026-12-31T20:25:02+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: verified-computationally for the finite incidence comparisons.
The deductions from them are proved/agent with the dependencies below.

## Scope and reproduction

Use the [September subdivision diagnostic](subdivision-probe.md) and
[coordinate-wall comparison](coordinate-walls.md), in this order.
Their local inputs to this comparison are under
`data/g-fan-rank-three-realization/`. The SHA-256 digests in this run were

* `subdivision-probe.json` — `8f92cfd4add1c826120644d4e23dbf11cde30146fd851ff3103f3fedd6b5f5db`
* `coordinate-walls.json` — `4103776fdb00082526b12f5497319bb1b754353c92119d9c8d0bcdec8527b2d3`

From the repository root with Python 3.12.11, standard library only, run

```sh
uv run python experiments/g-fan-rank-three-realization/path_profiles.py
uv run python experiments/g-fan-rank-three-realization/path_profiles.py --verify
```

Generation and verification both passed during construction with the
same script and an explicit `--output` in scratch. The local output is
`data/g-fan-rank-three-realization/path-profiles.json`. The construction
run at 2026-12-31T20:21:02+09:00 gave 155,800 bytes and SHA-256
`5c3c4fc2c50698ec25340c157481d12ecbf506db0e830dd1ace75f86a8b53b80`.
Regeneration changes timestamps and hence file digests. Verification
recomputes the deterministic results, including the input hashes.
The earlier coordinate-wall file must correspond to the actual
subdivision file. Use Python with assertions enabled.

## Certificates

Each record uses the zero-based operation index in the original 1,710.
The 351 records from the coordinate-wall file agree as a set with the
nonconvex cases satisfying positivity and the wall-normal test. The
178 records with no previous decision break down as follows.

| Certificate | Operations | Deduction |
| --- | ---: | --- |
| `realized` without u,v | 104 | [Short paths and the optional extra path](../../threads/g-fan-rank-three-realization/notes/2026-12-31-200809-opposite-pairings-and-short-path-realizations.md) |
| `realized` with u or v | 25 | [Length-four path, §1](../../threads/g-fan-rank-three-realization/notes/2026-12-31-201555-two-orthant-paths-and-dual-number-gluing.md) |
| `chains` | 15 | [Balanced products, §§2–3](../../threads/g-fan-rank-three-realization/notes/2026-12-31-201555-two-orthant-paths-and-dual-number-gluing.md) |
| `two_vertex` | 10 | [Column and row constructions](../../threads/g-fan-rank-three-realization/notes/2026-12-31-201919-columns-and-rows-of-a-two-vertex-algebra.md) |
| `linked` | 8 | [Linked subdivisions](../../threads/g-fan-rank-three-realization/notes/2026-12-31-202148-two-linked-changes-of-the-corner-chain.md) |
| `pairing` | 8 | [One-ray obstruction, §1](../../threads/g-fan-rank-three-realization/notes/2026-12-31-200809-opposite-pairings-and-short-path-realizations.md) |
| `two_ray` | 8 | [Two-ray obstruction](../../threads/g-fan-rank-three-realization/notes/2026-12-31-201555-two-ray-corner-pairing.md) |

The one-ray obstruction excludes operations 250, 255, 337, 342, 928,
933, 1539 and 1545. The two-ray obstruction excludes 1362, 1368, 1626,
1632, 1660, 1666, 1691 and 1697. The two booleans record the incompatible
edge tests of the respective proofs.

In the first three construction rows, `labels` is in lexicographic
ordered-pair order, recorded in `pair_order`. A template entry
`[s,i,j,k,word]` uses coordinates `(s x_i,−s x_j,−s x_k)`. In the
short-path construction a sixth entry marks the optional modification.
The corresponding `turn` is the sign, anchor and second branch, or null.
The list `high` records products through the common radical loop.
For `two_vertex` and `linked`, `order` gives i,j,k in the proof,
`sign` specifies the overall sign, and `mode` specifies the algebra.
The reverse rows none, simple, short and double mean zero, simple,
(1,1) and reverse basic. In the linked construction `size` is d.

The script checks the conditions in the construction rules and compares
every maximal cone in all six mixed orthants using integer vectors.
The pure orthants are the distinguished cones, unchanged by the original
operations. Both negative tests pass on all 61 source fans and all 76
convex catalog matches. No new construction matches the 36 excluded
convex cases passing the basic tests. No positive certificate conflicts
with a negative one on any of the 351 nonconvex candidates, including the
previously decided cases. No algebra or module computation or field
sampling is involved.

## Full list

Together with the earlier 58 constructions and 115 exclusions, there
are 220 realizations over every field and 131 exclusions over every field
among the 351 nonconvex candidates. Including the 76 convex matches,
the 36 convex exclusions and the 1,247 failures of necessary conditions
in the original comparison gives **296 realizable and 1,414 impossible**
among the 1,710 operations. These counts are for labelled operations
on the specified 61 representatives preserving the distinguished cones.
They make no assertion of inequivalence or classification of arbitrary
complete rank-three fans.
