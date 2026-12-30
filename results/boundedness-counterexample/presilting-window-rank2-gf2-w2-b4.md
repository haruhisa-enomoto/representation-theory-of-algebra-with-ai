# Computation: small presilting complexes in the three-term window over the sixteen rank-two finite-global-dimension orbits

Date: 2026-09-02T07:15:12+09:00
Agent: claude
Status: verified-computationally

## Question and scope

Does any of the sixteen finite-global-dimension orbit representatives of the
paired relation-plane Loewy-four family (`boundedness-counterexample:37`)
admit a basic presilting object in `K^b(proj-A)` with three pairwise
non-isomorphic indecomposable summands, all of whose indecomposable summands
are minimal complexes of projectives with at most four indecomposable
projective summands in total, supported in a window of length three?  Such an
object would be an oversized presilting object and hence, by
`boundedness-counterexample:41`, a finite-projective-dimension Boundedness
counterexample.

Exact scope, for each of the 16 orbits, over `GF(2)`:

- every summand-type sequence (shape) of length `L` in `{1,2,3}` whose terms
  are nonempty multisets of `{P_0,P_1}` with at most 4 members in total; there
  are 90 shapes;
- for each shape, every differential with entries in the radical Hom spaces
  between the chosen projectives, satisfying `d^1 d^0 = 0`, reduced by the
  isomorphism-preserving row and column transvections among summands of equal
  type (for three-term shapes, row operations on the first term, column
  operations on the middle term applied to `d^0` only, and column operations
  on the last term applied to `d^1` when the middle term has no repeated
  type);
- split-off stalk summands pruned; indecomposability and rigidity decided by
  the engine; rigid indecomposables deduplicated up to isomorphism;
- every rigid indecomposable placed at every offset inside the window
  `[0,2]`, and the exact compatibility graph computed.

Candidate totals over the 16 orbits: 184,768 differentials after symmetry
reduction, 66,168 of them indecomposable and tested for rigidity.  Per-orbit
counts are in the machine-readable output.

## Conventions and encoding

- `A` is the `GF(2)` quotient of the path algebra on `a,b:v0->v1`,
  `c,d:v1->v0` by the two relation planes of the orbit representative and all
  paths of length four; right modules; `P_i=e_iA` in QPA vertex order.
- A complex `X^0 -> X^1 -> ... -> X^N` of projective right `A`-modules
  supported in `[0,N]` is encoded as a right module over the tensor algebra
  `B=A (x) R_N`, where `R_N` is the radical-square-zero line algebra
  `w0 -> w1 -> ... -> wN`, built with QPA's tensor product of algebras; the
  vertex `v_w_j` carries `(X^j)e_v`, the arrows `a_wj` act as `A` does on
  `X^j`, and the arrows `v_ej` act as the `v`-component of `d^j`.  QPA's
  constructor re-verifies all relations of `B`.
- By Chang--Tang (arXiv:2608.20722v1, TeX lines 369--570),
  `Ext_B^r(X,Y)=Hom_{K^b(proj-A)}(X,Y[r])` for `r>=1` and every complex `X` of
  projectives, and `pd_B X<=N`.  Rigidity and compatibility are therefore
  the vanishing of `Ext_B^1` and `Ext_B^2`, computed as `Ext^1` of the
  syzygy chain; for `N=2` no further degree can be nonzero.
- The engine model was cross-checked on the minimal projective resolution of
  the simple of projective dimension two in orbit 4: `Ext_B^{1,2,3}(X,X)`
  agrees with `Ext_A^{1,2,3}(S,S)=(0,2,0)`, and `pd_B X=2`.  A window-one run
  at multiplicity bound 4 returned clique number 2, as forced by
  Adachi--Iyama--Reiten's two-term theory.

## Implementation

- Program: `experiments/boundedness-counterexample/presilting-window-rank2-python-qpa.py`
- Backend and version: `qpa` Python binding of the Rust QPA port, package
  `qpa-rust` 0.1.0, port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`
- Exact command from repository root (one process per orbit, run in
  parallel):

```bash
uv run python tools/research_preflight.py --profile qpa
for k in 4 5 6 7 12 13 14 15 21 22 24 25 44 46 51 52; do
  uv run python experiments/boundedness-counterexample/presilting-window-rank2-python-qpa.py \
    --orbits $k --window 2 --multiplicity-bound 4 \
    --output data/boundedness-counterexample/presilting-window/w2-b4-orbit$k.json
done
```

- Deterministic; no seeds.  Wall time about 460--600 s per orbit.

## Output

- Machine-readable artifacts: `data/boundedness-counterexample/presilting-window/w2-b4-orbit<k>.json`
  (per orbit: shapes with candidate, indecomposable, and rigid counts; every
  rigid type with its differentials, ranks, homology dimension vectors, and
  `B`-module dimension vector; placed objects; compatible edges with the
  determinant of the two Grothendieck classes; maximum cliques) and the
  merged file `data/boundedness-counterexample/presilting-window-rank2-gf2-w2-b4.json`.
- Decisive invariants: in every orbit, rigid types 6, placed objects 14,
  compatible edges 11, maximum clique 2, `counterexample: false`.

## Result

In every one of the 16 orbits the rigid indecomposable complexes in scope are
exactly the two projective stalks and four two-term complexes with shapes
`[P_0]->[P_1,P_1]`, `[P_1]->[P_0,P_0]`, `[P_0,P_0]->[P_1]`, and
`[P_1,P_1]->[P_0]`.  No complex with support of length three is rigid and
indecomposable at this presentation size.  Placing the six types at all
offsets in `[0,2]` gives 14 objects with 11 compatible pairs, every edge
between objects whose Grothendieck classes span `Z^2`, and clique number 2.

By `boundedness-counterexample:47`, a rank-two counterexample supported in
`[0,2]` must contain a rigid indecomposable with support exactly `[0,2]`, so
the absence of such objects already closes this stratum; the compatibility
graph confirms it.  The scope is limited to at most four projective summands
per indecomposable: objects with larger presentations, in particular the
summands of three-term silting complexes reached by mutation, are outside it.
