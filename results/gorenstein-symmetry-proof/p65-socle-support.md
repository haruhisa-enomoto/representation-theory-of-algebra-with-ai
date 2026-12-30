# The socle criterion for a last projective, checked on eight GF(2) algebras

Date: 2026-08-01
Thread: gorenstein-symmetry-proof (stratum P-65, claim 73)
Status: verified-computationally, closed scope; 15 simple modules over
8 algebras, 0 violations

## What was computed

Lemma P65-3 predicts: if a f.g. RIGHT module has `pd = m >= 1`, the
last projective `Q_m` of its minimal resolution has no summand `e_i A`
whose simple left module `S_i` embeds in `_A A`.

For each algebra the script computes

- the socle support of the LEFT regular module (as the right regular
  module of the opposite algebra), i.e. the set of `i` with
  `S_i` embedded in `_A A`;
- for each simple right module, `pd` and the vertex support of the last
  projective;

and intersects the two.

## Exact scope

Eight `GF(2)` algebras, 15 simple right modules, syzygies followed to
depth 8 with a dimension cap of 200:

| algebra | left socle support | full? | finite pd found | violations |
| --- | --- | --- | --- | --- |
| `A2` hereditary | `{1}` | no | `pd S_1 = 1` | 0 |
| `A3` hereditary | `{1}` | no | `pd S_1 = pd S_2 = 1` | 0 |
| `A3`, `rad^2 = 0` | `{1,2}` | no | `pd S_1 = 2`, `pd S_2 = 1` | 0 |
| 2-cycle, `rad^2 = 0` | `{1,2}` | yes | none | 0 |
| 2-cycle, `rad^3 = 0` | `{1,2}` | yes | none | 0 |
| one loop, `x^2 = 0` | `{1}` | yes | none | 0 |
| two loops, `rad^2 = 0` | `{1}` | yes | none | 0 |
| `A2` with a loop | `{1,2}` | yes | none | 0 |

(Vertices printed one-indexed here, zero-indexed in the JSON.)

## Outcome

- 0 violations of Lemma P65-3 in 15 cases. Where a simple has finite
  projective dimension, the last projective sits at a vertex OUTSIDE
  the left socle support, exactly as the lemma requires.
- Every algebra with FULL left socle support produced no simple of
  finite projective dimension, which is what Theorem P65-4 predicts
  (`findim(A^op) = 0`).
- The run also corroborates the side convention: had the left/right
  socle been swapped, `A2` hereditary would have reported a clash at
  its only finite-pd simple.

## Reproduce

```text
uv run python experiments/gorenstein-symmetry-proof/p65-socle-support-and-finite-pd.py \
  --out data/gorenstein-symmetry-proof/p65-socle-support.json
```

Engine: the Rust QPA port through its Python binding (`qpa-rust`).
Runtime: seconds.
