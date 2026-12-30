Date: 2026-07-12 00:10 JST
Agent: codex
Type: computation

# Targeted n=6 risk extensions: 49/49 symmetric-linkage passes

This is a closed deterministic REFUTE subfamily in the owner-approved,
field-flexible representation-finite campaign. It is bounded evidence, not a
resolution of the main conjecture.

## Exact extension family

The five bases are cases `26185`, `37694`, `83877`, `134102`, and `158550`
from `data/wide-sperner/sb_zoo_sweep_v1.json`: the two largest/T1-stuck-risk
five-simple cases and the three recorded target-class normalized-matching
killers.

For each base, add vertex 6 and every single legal oriented arrow between
vertex 6 and an old vertex, retaining the base's nonzero quadratic
continuations. At the old endpoint, the new arrow is either unmatched or is
matched in turn to any still-free incident arrow. Every other composable pair
is a quadratic monomial zero relation. Require the special-biserial degree and
continuation-matching conditions and acyclicity of the allowed-continuation
digraph (the exact finite-dimensionality test for a quadratic monomial
presentation), then deduplicate under all six-vertex and parallel-arrow
permutations.

Exact generator counts:

| base | raw orientations | degree-legal | compatible continuation presentations | string/finite-dimensional | canonical cases |
|---:|---:|---:|---:|---:|---:|
| 26185 | 10 | 6 | 12 | 12 | 12 |
| 37694 | 10 | 4 | 6 | 6 | 6 |
| 83877 | 10 | 6 | 10 | 10 | 10 |
| 134102 | 10 | 6 | 11 | 11 | 11 |
| 158550 | 10 | 5 | 10 | 10 | 10 |
| **total** | **50** | **27** | **49** | **49** | **49** |

There were no canonical duplicates in the one-arrow family and no random
selection or cap.

## Applet and poset gates

Every presentation was posted to the owner's Kotlin FD-applet; `/rf-algebra`
and `/algebra-info` certified all **49/49** as representation-finite in the
applet's default field setting. For each accepted algebra the experiment
freshly fetched `/subcat/wide` and `/module/sbrick`, required the
semibrick-to-minimal-wide map to be a bijection, used semibrick cardinality as
rank, and checked:

- bounded rank range `0..6`;
- rank symmetry (and, additionally, unimodality);
- every wide lies on a saturated full-height inclusion chain from bottom to
  top through consecutive semibrick ranks.

All gates passed. Wide-poset sizes range from 830 to 2,832; there are 40
distinct Whitney vectors in the family.

## Symmetric-rank linkage verdict

For every accepted algebra and every `i=0,1,2`, an exact integral
vertex-capacitated max-flow found `|wide(A)_i|` pairwise vertex-disjoint
saturated paths from rank `i` to rank `6-i`. Thus all **49/49** cases satisfy
all symmetric-rank linkages. By the proved/agent symmetric-linkage criterion
in `2026-07-11-2348-codex-symmetric-linkage-peck-criterion.md`, every checked
wide poset is Peck. No linkage failed, so the stipulated exact `d_k` failure
battery was never triggered and no counterexample candidate arose.

The ordinary linkage min-cut has the forced endpoint value equal to the
target, hence zero numerical margin on every saturated pass. For a nontrivial
robustness diagnostic, the experiment also makes the endpoint vertices free
and computes the minimum **interior** vertex separator. The smallest slacks
(interior separator minus linkage target), excluding automatic `i=0`, occur
in two extensions of NMP-killer base `83877`:

| extension | exact presentation | Whitney | `i=1` | `i=2` |
|---:|---|---|---|---|
| 24 | add `h:6→1`, with new zero relations `ha,hb`; SHA-256 `3c5333365a32ea294c9b3fe6c17aa9e620363b741d7e8641a5262c8bd5e8e04b` | `[1,37,204,346,204,37,1]` | flow `37/37`, interior cut 204, slack **167** | flow `204/204`, interior cut 346, slack **142** |
| 26 | add `h:3→6`, with new zero relations `ch,eh`; SHA-256 `af47a5891018db002d6f9842d5b1e750a1c2701b786ac1ab8b19f5f2470810ef` | `[1,37,204,346,204,37,1]` | flow `37/37`, interior cut 204, slack **167** | flow `204/204`, interior cut 346, slack **142** |

Here base `83877` has arrows
`a:1→1,b:1→2,c:2→3,d:2→4,e:3→3,f:4→5,g:5→2` and relations
`aa,bc,df,ee,gd`. The paired JSON stores the full algebra bodies, exact flow
summaries, min-cut data, and hashes of decomposed path certificates for every
case.

## Artifacts and reproduction

- Experiment: `experiments/wide-sperner/n6_risk_extension_linkage.py`
- Data: `data/wide-sperner/n6_risk_extension_linkage_v1.json`
- Summary: `results/wide-sperner/n6_risk_extension_linkage_v1.md`
- Exact command:

      bash tools/uv-run python experiments/wide-sperner/n6_risk_extension_linkage.py

The finalized full run was a fresh applet rerun after adding a strict
re-post-and-semibrick/wide-bijection consistency gate for the applet's known
occasional stale endpoint payload. Recorded wall time: 36.066 seconds.

## Proposed ledger changes

- Add bounded verified-computational evidence: the complete 49-presentation
  one-arrow extension family of bases 26185, 37694, 83877, 134102, and 158550
  is applet-certified representation-finite and satisfies every symmetric-rank
  linkage (`i=0,1,2`), hence is Peck conditional only on the proved/agent
  symmetric-linkage criterion.
- Do not change the MAIN CONJECTURE's `open` status; this is a targeted bounded
  family.
