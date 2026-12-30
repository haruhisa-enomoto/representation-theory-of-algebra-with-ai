# QPA checks for the Nakayama and doubled-line opposite extensions

Date: 2026-12-08T15:43:53+09:00
Agent: OpenAI Codex, five_dimensional_clock; canonical run by the lead.

Status: verified-computationally for n=2,3,4,5 over GF(2), GF(3) and ℚ, in degrees 0,…,2n+2 for each n. The proof in all degrees and over arbitrary fields is separate.

The default run tests four bound-quiver presentations at each of 12 field/size choices. It uses the source-faithful `qpa-rust` Python binding 0.2.1 and `import qpa`, after passing `uv run python tools/research_preflight.py --profile qpa`. All modules are right modules; the arrow matrices act on rows, and path words are written in traversal order. The cycle Nakayama algebra kills the length-n path at 0 and every path of length n+1. Each doubled line is constructed from its quadratic relations alone: nonreturning length-two paths vanish, the interior backtracks agree, and the root, both endpoints, or the far endpoint has its backtrack killed. Thus QPA also determines the dimensions without an artificially imposed cubic path bound.

| n | Degree range | Nakayama dimension | One-end line dimension | Both-end line dimension | Regular degrees of Y, root-cut line | Sole regular degree of S, both-end line |
|---|---|---|---|---|---|---|
| 2 | 0–6 | 5 | 5 | 4 | 1, 2 | 0 |
| 3 | 0–8 | 11 | 9 | 8 | 3, 4 | 1 |
| 4 | 0–10 | 19 | 13 | 12 | 5, 6 | 2 |
| 5 | 0–12 | 29 | 17 | 16 | 7, 8 | 3 |

The Y column displays positive groups only. Each listed group has dimension one. In the five-vertex both-end line, for example, S has one self-extension in every tested even degree 0,2,4,6,8,10,12. Its only tested regular class is in degree three, at the opposite projective. Nothing from a regular column is discarded by summing over vertices.

The script builds the actual quotient algebras, the explicit one-arrow modules on the doubled line, and the n all-ones uniserials on the cycle. It obtains standard simples, projectives and injectives from QPA. It checks the claimed boundary projective/injective isomorphisms, computes Hom via `hom_dimension_to`, and computes positive Ext with `ext1_dimensions` on successive `first_syzygy()` values. Finite projective dimensions of the marked nonprojectives are checked with QPA's `projective_dimension` method. Every Nakayama U_i is checked against all the U_j, all indecomposable projectives, and S. The simple on each doubled line is computed against every projective and every simple. In the root-cut case the assertions specifically compare its self and regular tables; the additional simple-target entries are recorded. On the root-cut and both-cut lines the opposite Y is computed against itself, the opposite-direction P, and every regular column. The far-cut line checks the exceptional scalar and its two terminal regular defects. The script computes dimensions and module isomorphisms; Yoneda products, formality, geometric interpretation and global classification are established in the proof notes.

The machine-readable JSON stores the nonzero [degree, dimension] pairs for each target, including degree zero. A missing degree within the case's `max_degree` has value zero. The result, 18,361 bytes, was reproduced by running the following from the repository root.

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-counterexample/opposite_extension_cyclic_and_linear_models.py --output data/auslander-reiten-counterexample/opposite-extension-cyclic-and-linear-models.json
```

Default JSON SHA-256 is `1a7d4702d8e5db16fac250ded683ec51c62d5ec77212eb1f2a51e01e087da00c`. The script accepts an output path. Only the output path is required; `--n` and `--fields` optionally select a different finite check.

The characteristic-free arguments are the [marked tilting complex](../../threads/auslander-reiten-counterexample/notes/2026-12-08-154353-the-marked-nakayama-star-is-derived-equivalent-to-the-khovanov-seidel-line.md) and the [two-ended line](../../threads/auslander-reiten-counterexample/notes/2026-12-08-154353-the-line-with-two-cut-endpoints-has-one-late-regular-class-and-exactly-polynomial-self-extensions.md).
