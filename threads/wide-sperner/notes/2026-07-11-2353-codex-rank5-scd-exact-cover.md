Date: 2026-07-11 23:53 JST
Agent: codex
Type: computation

# Exact rank-5 SCD criterion and the 183-case certificate census

Campaign subtask: derive the exact symmetric-chain-decomposition condition in
height 5 and test it on every existing owner-applet-certified five-simple
string case.  This follows the rank-4 flow theorem in
`2026-07-11-2324-codex-core-defect-and-rank4-flow.md`.  The result is a
bounded census theorem, not a resolution of the main conjecture.

## 1. Exact criterion (proved)

Let `P` be a bounded graded poset of height 5 with Whitney vector

    (1,a,b,b,a,1),  b >= a.

Call a saturated block **long** if it has the form

    x in P_1 <. y in P_2 <. z in P_3 <. w in P_4,

and **short** if it has the form `y in P_2 <. z in P_3`.

**Rank-5 SCD criterion.**  The following are equivalent.

1. `P` admits a symmetric chain decomposition.
2. Ranks 1 through 4 admit an exact cover by `a` pairwise vertex-disjoint
   long blocks and `b-a` pairwise vertex-disjoint short blocks.
3. The rank-2--rank-3 cover graph has a perfect matching `M`, with a marked
   subset `H subset M` of size `a`, such that the edges of `H` extend
   pairwise vertex-disjointly to long blocks covering every vertex of ranks
   1 and 4.

**Proof.**  In any height-5 SCD the unique chain beginning at rank 0 ends at
rank 5.  Removing its endpoints leaves one long block.  The remaining chains
which begin in rank 1 must end in rank 4, and there are `a-1` of them.  The
remaining rank-2 and rank-3 vertices must form `b-a` short chains.  This gives
(1) => (2), with the forced profile

    1 x length 6,  (a-1) x length 4,  (b-a) x length 2.       (1.1)

The middle edges of the long and short blocks form the marked perfect
matching in (3), so (2) => (3).  Conversely, the marked edges and their outer
extensions give the `a` long blocks; the unmarked edges of the perfect
matching give the `b-a` short blocks.  Attach the global bottom and top to
any one long block.  This is the SCD with profile (1.1), proving (3) => (1).
QED.

Equivalently, this is an exact-cover problem on the four nontrivial ranks.  A
compact binary formulation uses variables:

- `m_yz` for the perfect middle matching;
- `h_yz <= m_yz` for its marked edges;
- `l_xy` and `r_zw` for the left and right extensions.

Every outer vertex has one extension; every middle vertex has one `m` edge;
and at a middle endpoint the extension sum equals the incident `h` sum.  The
constraints force exactly the blocks in (3), without enumerating all
four-vertex paths.

## 2. Exact Peck/LGV condition is weaker (campaign-central distinction)

The symmetric-linkage theorem of
`2026-07-11-2348-codex-symmetric-linkage-peck-criterion.md` gives, for a
rank-symmetric height-5 poset, the exact Peck condition:

1. an `a`-path unit-capacity linkage from every vertex of `P_1`, through
   ranks 2 and 3, to every vertex of `P_4`; and
2. independently, a perfect matching from `P_2` to `P_3`.

The two linkage families need **not** be compatible.  Generic independent
cover-edge variables and the Lindstrom--Gessel--Viennot determinant identity
make their separate existence simultaneous at the linear-operator level.

The SCD criterion in section 1 is precisely the compatibility strengthening:
the `a` middle edges used by the outer linkage must extend to the perfect
middle matching.  Thus a future failure of this marked-matching exact cover
would obstruct SCD but would not by itself obstruct Peckness.  Conversely,
every SCD certificate below supplies both exact Peck linkages, in a compatible
form.  This distinction prevents a no-SCD result from being mistaken for a
counterexample to the campaign target.

## 3. Exact computational scope and method

Source corpus:
`data/wide-sperner/sb_zoo_sweep_v1.json`, restricted to all records with
`v=5` and `status=checked`.  This is exactly 183 connected
quadratic-monomial special-biserial/string presentations.  “All 183” means
complete coverage of that existing sampled corpus, not all five-simple
representation-finite algebras.

For every case the experiment freshly:

1. reconstructs the stored bound quiver in the owner's Kotlin FD-applet;
2. calls `/rf-algebra` and requires `Representation-finite` in
   `/algebra-info`;
3. obtains `/subcat/wide` and `/module/sbrick` from the applet;
4. verifies the semibrick-to-minimal-wide bijection and uses
   `rk(W)=|S(W)|`;
5. orders wides only by exact inclusion of their indecomposable-member sets;
6. solves the compact binary model with GLPK 5.0;
7. ignores the optimizer's logical verdict and checks the returned blocks
   directly in pure Python: ranks, every cover inclusion, vertex
   disjointness, the middle perfect matching, the symmetric endpoints, the
   profile (1.1), and the full partition.

The three normalized-matching failures from
`2026-07-11-2318-codex-n45-exact-sperner-census.md` were solved first.  The
remaining cases were ordered by decreasing T1-stuck deviant-core count,
deviant-core count, and wide-poset size.

After the solve, the `--verify-only` command invoked no optimizer: it freshly
reconstructed every algebra through the owner applet, checked a canonical
SHA-256 digest of the ranked wide-member data, and independently rechecked
all stored certificates.

## 4. Verdict

Every one of the 183 cases admits an explicit SCD:

| scope | SCD certificates | failures |
|---|---:|---:|
| existing five-simple certified string corpus | 183/183 | 0 |

The three target-class NMP killers have the independently reproduced
profiles:

| case | Whitney vector | SCD profile |
|---:|---|---|
| 83877 | `(1,35,148,148,35,1)` | `1x6 + 34x4 + 113x2` |
| 134102 | `(1,38,167,167,38,1)` | `1x6 + 37x4 + 129x2` |
| 158550 | `(1,39,170,170,39,1)` | `1x6 + 38x4 + 131x2` |

The largest case is 37694, with 704 wides and Whitney vector
`(1,62,289,289,62,1)`.  Its certificate has profile
`1x6 + 61x4 + 227x2`.  The compact model has 4,448 binary variables and
2,779 constraints; this was also the slowest solve at 24.67 seconds.

Full solve: 183/183 certificates checked during generation, 188.44 seconds.
The separate optimizer-free fresh-appet rerun checked 183/183 certificates
again in 6.84 seconds.  There is no no-SCD route obstruction in this corpus.

## 5. Artifacts and reproduction

- Experiment:
  `experiments/wide-sperner/n5_scd_exact_cover_census.py`
- Data/certificates:
  `data/wide-sperner/n5_scd_exact_cover_census_v1.json`
- Summary:
  `results/wide-sperner/n5_scd_exact_cover_census_v1.md`
- Exact solve:
  `bash tools/uv-run python experiments/wide-sperner/n5_scd_exact_cover_census.py`
- Optimizer-free independent verification:
  `bash tools/uv-run python experiments/wide-sperner/n5_scd_exact_cover_census.py --verify-only`

Conventions printed in the JSON: owner Kotlin FD-applet algebra data only;
wide subcategories ordered by inclusion; rank is semibrick cardinality;
certificate indices use the canonical lexicographic ordering of applet
wide-member sets.  The recorded field is the applet default.

## Proposed ledger changes

- New `proved/agent` lemma: the exact marked-perfect-matching criterion for
  an SCD of a bounded height-5 poset with Whitney vector
  `(1,a,b,b,a,1)` (section 1).
- Cross-reference the exact height-5 Peck/LGV condition: the outer
  rank-1--rank-4 linkage and middle perfect matching may be chosen
  independently; SCD asks that they be compatible (section 2).
- New `verified-computationally` evidence: all 183 existing owner-applet-
  certified five-simple representation-finite string cases admit explicit,
  independently reverified SCDs, including all three NMP failures and all
  1,714 stored rank-2 T1-stuck deviant cores in this scope.
- No change to the MAIN CONJECTURE's `open` status; bounded corpus evidence
  does not resolve the campaign.
