Date: 2026-08-09T09:21:02+09:00
Agent: Claude (Opus 5)
Type: computation

# Two new closed OP classes: cluster-tilted Dynkin rank <= 7 and Brauer trees

## Owner authorization and purpose

The owner directed two class-closing censuses on 2026-08-09 so the paper can
state "all algebras in class X have been checked": (A) cluster-tilted
algebras of Dynkin type, extended on request from rank <= 6 to rank <= 7;
(B) Brauer tree algebras with at most 5 edges and exceptional multiplicity
at most 3.  Both classes are disjoint from the paper's proved classes except
in degenerate cases: the computed cluster-tilted quivers all have oriented
cycles, and Brauer tree algebras are symmetric.

## Results

Both classes are closed with zero mismatches.  Primary records:

- `results/op-invariance/cluster_tilted_dynkin_op_census.md` and the paired
  `data/op-invariance/cluster_tilted_dynkin_op_census{,_rank_le7}.json`;
- `results/op-invariance/brauer_tree_op_census.md` and the paired
  `data/op-invariance/brauer_tree_op_census.json`.

Cluster-tilted, rank <= 7 (A2..A7, D4..D7, E6, E7): 1070 quivers up to
isomorphism = 242 acyclic (hereditary, representation-directed, claim 14)
+ 58 self-opposite (OP trivial; the algebra is determined by its quiver)
+ 385 opposite pairs, all 385 representatives verified.  Certificates:
n = number of positive roots on every computed case; the BMR relation rule
validated against both recorded E6 cage presentations; 69/69 profile
agreement with the independent full-redundancy run-1 on rank <= 6, which
itself verified all 258 rank <= 6 cases with independently built opposite
algebras.  315 of 385 verified polynomials are non-palindromic.  Largest
case n = 63 with 64,108,128 closed sets.

Brauer trees, e <= 5, m <= 3: 99 marked planar trees up to
orientation-preserving isomorphism = 75 mirror-symmetric (A ~= A^op, OP
forced) + 12 chiral mirror pairs, all 12 representatives verified.
Certificates: QPA symmetric-algebra flag, n = e(em+1), anchor on the audited
three-edge Brauer line.  Chirality first appears at e = 4 and only through
the exceptional vertex.  All 12 verified polynomials are non-palindromic.
Largest case n = 80 with 88,878,247 closed sets.

Field scope: GF(2) for both.  For Brauer trees a string-combinatorics
field-independence lemma is expected to lift the scope to every field but is
not yet written; for cluster-tilted algebras no such transfer applies.

## Method and process notes

Construction: cluster-tilted algebras via Fomin--Zelevinsky mutation classes
plus the Buan--Marsh--Reiten full-cycle antipath relations; Brauer trees via
QPA's Brauer-configuration constructor.  Pipeline: Rust QPA port
(`import qpa`), AR-knitting, Horn extraction, Rust `op_profile`.  This is
the first census run entirely on the Rust port; per-case times are roughly
two orders of magnitude below the July GAP-backed censuses.

The first launches recomputed both members of every opposite pair, computed
an independent opposite algebra per case, and did not skip theorem-covered
cases; the owner stopped them and directed adoption of the July census
techniques.  The rerun strategy: skip self-opposite and (cluster-tilted
only) representation-directed cases by theorem, compute one representative
per opposite/mirror pair, take R_Q and R_S from a single knitting run, keep
independent opposite builds only as sampled engine checks, and support
resume.  Speedup roughly 10x; the interrupted first-run artifacts are parked
in `data/op-invariance/partial-run1/` and agree with the rerun wherever they
overlap.

One convention pitfall is recorded in the Brauer summary: QPA's
truncated-vertex convention sends the one-edge multiplicity-one tree to the
semisimple algebra `k`; the case is mirror-symmetric, so the class statement
is convention-independent.

## Canonical implications

- New claim `op-invariance:31` records the two class verifications.
- Claim 30's "outside the censuses" tally is superseded on the
  cluster-tilted side: the 35 + 45 cluster-tilted E6 cage quotients remain
  separate evidence (they are quotients of cluster-tilted algebras, not
  cluster-tilted algebras), but the two E6 cage cores themselves are now
  members of a closed class.
- No theorem or campaign status changes; the thread stays parked.
