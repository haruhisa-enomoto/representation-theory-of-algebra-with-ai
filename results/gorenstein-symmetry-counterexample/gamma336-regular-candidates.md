# Regular-dimension tests on the 336-dimensional presentation

Date: 2026-11-18T10:30:36+09:00
Agent: Codex /root
Status: verified-computationally over Q for the stated finite inputs.

The QPA quotients use traversal products in the opposite of Appendix A.
The calculation checks the reflected images of all 97 relations for the
original algebra, the graded Cartan determinants of its 30 nonempty proper
vertex corners, and 63 modifications of the mixed relations. QPA 0.2.1
computes quotient bases and tests relation images. SymPy 1.14.0 computes
integer polynomial determinants. The run used Python 3.12.11 and deterministic
rational arithmetic.

## Inputs

Use L,R,T from the [reflection argument](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md).
Write the s-relations with all terms on the left. Choose one site set from
{1}, {2}, {3}, {4}, {1,2}, {3,4}, {1,4}, {2,3}, {1,2,3,4}.
At every chosen site, make one of the following seven changes. The table
names coincide with the machine-readable output.

| Edit | Add to the u-relation | Add to the v-relation |
|---|---|---|
| ut | R(u,t) | 0 |
| vt | R(v,t) | 0 |
| ut-vt | R(u,t) | −R(v,t) |
| tu+tv | R(u,t) | R(v,t) |
| vH | R(v,H) | 0 |
| uE | 0 | R(u,E) |
| vE | R(v,E) | 0 |

For each input the program counts basis paths by endpoints and number of
return arrows. Substituting z² for the return variable gives the determinant
for the path-length grading because the two matrices differ by diagonal
conjugation. At z=1 it checks each Cartan entry against QPA. The output
records complete polynomial matrices and determinant coefficients.

## Results

The 63 modified presentations have dimensions from 228 through 336.
Of these, 61 have a graded Cartan determinant with constant term one
and leading coefficient of absolute value greater than one. The remaining
two have determinant one. The program checks the anti-involution with
s↦2t−s for edit uE at site 4, and with s↦t−s for edit tu+tv at all four
sites. The unmodified algebra has determinant one and the checked reflection
s↦2t−s. Every nonempty proper vertex corner of the original algebra has
nonunit leading coefficient. The [mathematical note](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md)
gives the graded obstruction and transports the source's unbounded family
through the original reflection.

## Reproduction

Run from the repository root. The [source manifest](../openai-homological-counterexample-audit/gamma336-verification.md)
also documents the input presentation and its provenance.

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/verify_gamma336.py \
  --max-m 2 --output data/openai-homological-counterexample-audit/gamma336-verification.json
uv run python experiments/gorenstein-symmetry-counterexample/check_gamma336_regular_candidates.py \
  --output data/gorenstein-symmetry-counterexample/gamma336-regular-candidates.json
```

The last command creates the local certificate
`data/gorenstein-symmetry-counterexample/gamma336-regular-candidates.json`.
It records input and program hashes, package versions, all edit terms, and
the reflection shift for each passing determinant.
