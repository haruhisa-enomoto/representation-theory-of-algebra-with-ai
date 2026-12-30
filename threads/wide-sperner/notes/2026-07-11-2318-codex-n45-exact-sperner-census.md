Date: 2026-07-11 23:18 JST
Agent: codex
Type: computation

# Exact n=4,5 strong-Sperner census: 837/837 pass; three new NMP-killers

Campaign task: independently rerun every exact Greene--Kleitman `d_k` on the
complete **existing** 654-case `n=4` plus 183-case `n=5` representation-finite
string corpus, prioritizing algebras with many T1-stuck/deviant cores.  This is
the REFUTE arm of the owner-approved, field-flexible representation-finite
campaign.  It is bounded evidence, not campaign completion.

## Exact scope and pipeline

Source corpus:
`data/wide-sperner/sb_zoo_sweep_v1.json`, restricted to its applet-certified
`status=checked` cases with `v in {4,5}`.  This is exactly 654 + 183 cases.  The
generator's sampling/class restrictions remain those stated in
`results/wide-sperner/sb_zoo_sweep_v1.md`: connected quadratic-monomial
special-biserial/string presentations, sampled from its finite-dimensional
pool.  Thus “complete” here means complete coverage of this existing corpus,
not all representation-finite algebras on 4 or 5 simples.

Algebra data were freshly obtained only from the owner's Kotlin FD-applet:

1. reconstruct the stored bound-quiver body;
2. `POST /algebra`, `GET /rf-algebra`, and require
   `Representation-finite` in `GET /algebra-info`;
3. fetch `GET /subcat/wide`;
4. form the wide poset by exact inclusion of the applet's indecomposable-member
   sets (poset combinatorics only from this point onward).

For every case and every `k`, `subcat.sperner.strongly_sperner_report` computed
`d_k` by exact min-cost flow and independently cross-checked it as
`width(P x C_k)` by Hopcroft--Karp.  All products were within the checker's
cross-check cutoff: the largest poset had 704 wides and hence maximum product
size `704*6 = 4224 < 6000`.  Every fresh Whitney vector and full `d_k` list also
agreed with the earlier zoo record.  Inclusion rank was graded in all cases;
the source deviant-core census had independently gated the
semibrick-to-wide bijection and the rank convention `rk=|semibrick|`.

Processing order was decreasing in: T1-stuck deviant count; rank-one stuck
count (the full-brick risk class); doubly-deviant count; all deviant count;
wide-poset size.  Consequently the hardest known structural cases were tested
first.  The rerun covered all 2,327 stored stuck deviant cores, including all
613 rank-one stuck cores, across 466/837 cases with at least one stuck deviant
core.  The maximum per-case stuck count was 64 (case 26185, `n=5`, 436 wides);
the largest poset was case 37694 (`n=5`, 704 wides, 58 stuck cores).  Both pass.
The maximum rank-one stuck/full-brick count was 8 (case 9864, `n=4`, 180
wides); it passes.

## Exact strong-Sperner verdict

Every case passes, with no applet/checker error and no source disagreement:

| simples | cases | exact passes | failures |
|---:|---:|---:|---:|
| 4 | 654 | 654 | 0 |
| 5 | 183 | 183 | 0 |
| all | 837 | 837 | 0 |

For example, the two leading risk cases have:

- case 26185: Whitney `[1,39,178,178,39,1]`,
  `d_k=[178,356,395,434,435,436]`;
- case 37694: Whitney `[1,62,289,289,62,1]`,
  `d_k=[289,578,640,702,703,704]`.

All 837 full vectors are in the paired JSON.

## Sharpest near-failure diagnostic: normalized matching

There is no nonzero numerical `d_k` reserve among passing graded posets:
rank levels give the lower bound, so passing forces `d_k` to equal the sum of
the `k` largest Whitney numbers.  I therefore computed two exact adjacent-rank
stress invariants, distinct from the strong-Sperner verdict:

- normalized-matching max flow, with source capacity `|P_{i+1}|` at each
  element of `P_i` and sink capacity `|P_i|` at each element of `P_{i+1}`;
- ordinary maximum matching, asking only to saturate the smaller adjacent
  rank.

Exactly three algebras fail normalized matching, all at ranks 1--2, while all
837 admit ordinary matchings saturating the smaller side at every adjacent
rank.  These are new small algebraic NMP-killers (analogous as route-killers,
not in size, to the recorded `Psi(D4)` obstruction):

| case | sizes | max flow / target | exact deficit fraction | min-cut witness |
|---:|---:|---:|---:|---:|
| 83877 | 35--148 | 5172 / 5180 | 2/1295 | `|A|=1`, `|N(A)|=4`; `148 > 35*4` |
| 134102 | 38--167 | 6339 / 6346 | 7/6346 | `|A|=3`, `|N(A)|=13`; `167*3 > 38*13` |
| 158550 | 39--170 | 6627 / 6630 | 1/2210 | `|A|=3`, `|N(A)|=13`; `170*3 > 39*13` |

All three nevertheless strongly-Sperner-saturate:

- 83877: Whitney `[1,35,148,148,35,1]`,
  `d_k=[148,296,331,366,367,368]`;
- 134102: Whitney `[1,38,167,167,38,1]`,
  `d_k=[167,334,372,410,411,412]`;
- 158550: Whitney `[1,39,170,170,39,1]`,
  `d_k=[170,340,379,418,419,420]`.

The paired JSON stores each NMP algebra body, the exact cut vertex IDs, and the
corresponding wide member sets `A` and `N(A)`.  The experiment reconstructs and
rechecks the full neighbor set from the applet on rerun.

Interpretation: normalized matching is not merely killed by the Coxeter anchor
`Psi(D4)`; it already fails inside this non-hereditary representation-finite
string corpus.  Ordinary adjacent Hall matching survives everywhere, so the
separating obstruction is genuinely the normalized/fractional demand rather
than a raw lack of rank-to-rank matchings.  This reinforces the campaign's
choice of profile/merge mechanisms over NMP, but does not itself approach a
counterexample to strong Sperner.

## Artifacts and verification

- Experiment:
  `experiments/wide-sperner/n45_exact_sperner_census_v2.py`
- Data:
  `data/wide-sperner/n45_exact_sperner_census_v2.json`
- Summary:
  `results/wide-sperner/n45_exact_sperner_census_v2.md`
- Exact command:
  `bash tools/uv-run python experiments/wide-sperner/n45_exact_sperner_census_v2.py`
- Recorded full-run wall time: 73.21 seconds.
- Checker regression audit (all seven tests, including 40 seeded random posets
  cross-checked against brute force):
  `bash tools/uv-run python -c 'import runpy; d=runpy.run_path("lib/python/subcat/test_sperner.py"); names=sorted(k for k,v in d.items() if k.startswith("test_") and callable(v)); [d[k]() for k in names]; print(f"PASS {len(names)} tests: {names}")'`

## Proposed ledger changes

- MAIN CONJECTURE evidence: add `verified-computationally` on the exact existing
  654 (`n=4`) + 183 (`n=5`) representation-finite string corpus, with every
  `d_k` independently cross-checked; 837/837 pass, no failures.
- Add a computation row or NMP dead-end evidence: normalized matching fails on
  exactly 3/837 cases in this corpus, with exact min-cut certificates above;
  ordinary adjacent matching passes on all 837.
- Do not alter the conjecture's `open` status; this bounded corpus does not
  complete the campaign.
