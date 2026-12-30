# Computation: monomial co+/+ decision procedure, searches, and QPA differential test

Date: 2026-07-21T10:44:56+09:00
Agent: claude
Status: verified-computationally

## Question and scope

For monomial bound quiver algebras: decide exactly whether an algebra of
infinite global dimension has infinite co+ and + global dimension in the
sense of Cibils--Lanzilotta--Marcos--Solotar (arXiv:2509.05135v2), i.e.,
whether it can refute `tauHC`/`tauHan`; validate the decision procedure
against the source-faithful Rust QPA port; and sweep small monomial
algebras for counterexamples.  Exact finite scopes:

1. Exhaustive, loopless quivers with an oriented cycle: 2 vertices,
   `<= 4` arrows (`<= 2` parallel per ordered pair), `<= 3` relations of
   length `<= 4`; and 3 vertices, `<= 4` arrows, `<= 3` relations of
   length `<= 3`.
2. Randomized: 4 vertices, `<= 5` arrows, `<= 5` relations of length
   `<= 5`, seed 1, 400 sampled relation sets per quiver (502,994 valid
   presentations examined).
3. Exhaustive basic cycle algebras (staircase model): `N = 5..8` vertices,
   `<= 4` relations of length `<= N + 2`.
4. Differential test: 40 random monomial algebras (2--4 vertices, seed 7),
   all vertex pairs, `dim Ext^n(S_x, S_y)` for `n <= 8`, against Rust QPA.

## Conventions and encoding

Quiver vertices `0..V-1`; arrows indexed with (source, target); paths are
tuples of arrow indices composable in reading order; relations are paths of
length `>= 2` forming an antichain; admissibility (finite dimension) is
checked as finiteness of the relation-factor-avoiding language.  Peirce
component `y Lambda x` is nonzero iff some relation-factor-avoiding path
runs from `x` to `y` (CLMS function-order convention, their TeX line 570).
Ext-infinite pairs are computed from the Bardzell chain automaton (states:
last relation, overlap marker, greedy veto set); `Tor_n(k_y, _x k) =
dim Ext^n(S_x, S_y) = #` associated paths `x -> y` of chain length `n`.
co+ witness: Ext-infinite pair `(x ~> y)` with nonzero path `x ~> y`;
+ witness: same with nonzero path `y ~> x`.  A tauHC counterexample would
be: admissible, infinite global dimension (some Ext-infinite pair exists),
no co+ witness; tauHan analogously (its detection doubles as an alarm,
since Han's theorem forbids it for monomial algebras).

## Implementation

- Programs: `experiments/tau-hochschild/monomial-coplus/{search.py,
  staircase.py, probe_diamond.py, emit_diff_cases.py, test_fixtures.py}`;
  `experiments/tau-hochschild/qpa-ext-diff/` (Rust harness).
- Backend: pure-Python exact combinatorics (no floating point); Rust QPA
  port for the differential oracle (`QPA_rust_python` checkout, commit
  881aac4, crates `qpa-core`/`qpa-gbnp`, right modules over `GF(2)` via
  `Z2`; `research_preflight --profile qpa` fixtures passed this session).
- Versions: Python 3.10.12 via `uv run`; rustc 1.89.0.
- Exact commands from repository root:

  ```bash
  cd experiments/tau-hochschild/monomial-coplus
  uv run python test_fixtures.py
  uv run python search.py --vertices 2 --max-arrows 4 --max-rel-len 4 --max-rels 3
  uv run python search.py --vertices 3 --max-arrows 4 --max-rel-len 3 --max-rels 3
  uv run python search.py --vertices 4 --max-arrows 5 --max-rel-len 5 --max-rels 5 --sample 400 --seed 1
  for N in 5 6 7 8; do uv run python staircase.py $N 4; done
  uv run python probe_diamond.py 2 4 4 3
  uv run python probe_diamond.py 3 4 3 3
  uv run python emit_diff_cases.py 40 7 > ../qpa-ext-diff/cases.txt
  cd ../qpa-ext-diff && cargo build --release
  ./target/release/tau-hochschild-qpa-ext-diff < cases.txt
  ```

- Determinism: searches 1 and 3 exhaustive; search 2 and the differential
  cases use fixed seeds (1 and 7).

## Output

- `data/tau-hochschild/search-v2-exhaustive.json`,
  `search-v3-exhaustive.json`, `search-v4-sampled-seed1.json`,
  `staircase-N5-8-exhaustive.json`: machine-readable statistics.
- `data/tau-hochschild/qpa-ext-diff-cases-seed7.txt` (cases with expected
  tables) and `qpa-ext-diff-report.txt` (per-case verdicts; final line
  `ALL 40 CASES PASSED, convention = DIRECT`).
- Decisive invariants: every scope reports
  `coplus_holds == gldim_infinite`, `tauHC_count == 0`,
  `tauHan_alarm_count == 0`; staircase scopes additionally
  `all_starts_witnessed == gldim_infinite`.

## Result

In every scope, every admissible monomial algebra of infinite global
dimension has both a co+ and a + witness: 333 (2-vertex exhaustive), 3844
(3-vertex exhaustive), 112,767 (4-vertex randomized), 19,655 (cycle
algebras `N <= 8` exhaustive, each with the stronger per-start witness).
The chain automaton agrees with Rust QPA on all differential cases (40
algebras, all pairs, degrees `<= 8`).  Predicate (diamond) (see the
discovery note) holds on both exhaustive bound-quiver scopes.  No
counterexample candidates anywhere.  These finite scopes corroborate — and
are superseded in generality by — the proof in
`threads/tau-hochschild/notes/2026-07-21-104456-monomial-tau-hochschild-theorem.md`.

## Canonical implications

Supports `tau-hochschild:1--3`: the monomial stratum of tauHC/tauHan is
closed by proof, with the implementation validated against an independent
engine on finite scopes.
