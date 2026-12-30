Date: 2026-07-16T17:33:01+09:00
Agent: codex
Type: proof
Strand: representation-directed AR transport
Campaign: representation-directed graded OP

# Boolean--mesh Yoneda splice and the lower D4 source tails

## Scope and status

This closes the three lower *virtual-state* cancellations left open in claim
103 and assembles their residues with the top sign presentation into one exact
integral source complex.  It does not yet construct a filtered subcomplex of
the actual Q/S gate complexes or a chain map to the reserved target wall
square.  Thus graded OP remains open.

The calculation is for the fixed inward hereditary D4 mechanism control of
claims 99--103; it is not an indecomposable-count sweep.

## Equivariant lower-tail cancellation

Use the arm involution

    (2,3)(6,7)(10,11)

on closure-state masks.  The signed first-wave tails in the three lower
bidegrees admit the following involution-equivariant positive/negative
pairings:

- `(4,4)`: `3647->4082`, `3199->3574`, `3263->3578`, with the fixed negative
  residue `4081=Omega-{1,2,3}`;
- `(5,4)`: `3327->3582`, `1535->4085`, `2559->4089`, `3711->4086`,
  `3775->4090`, with the fixed negative residue `4083=Omega-{2,3}`;
- `(4,5)`: there is no positive term, and the fixed negative residue is a
  second occurrence of `4083=Omega-{2,3}`.

Each displayed source has coefficient `+1`, each target and residue has
coefficient `-1`, the pairs partition all nonresidual terms, and the pair set
is invariant under the arm involution.  This is a signed-state cancellation
certificate, not yet a categorical contracting homotopy.

At `(5,5)`, claim 103 already identified the unminimalized top presentation

    Omega-{9} -> (Omega-{3}) + (Omega-{2})

as the diagonal inclusion of the trivial lattice `T` into the two-point
permutation lattice `P`; its cokernel is the sign lattice.

## Boolean--mesh Yoneda splice lemma

Let `R` be any commutative ring, let `T=R` have the trivial action of the
two-element arm involution, let `P=R^2` have the permutation action, and let
`Sign=R` have the sign action.  Then the equivariant sequence

    0 -> T --d0--> T^2 --d1--> P --d2--> Sign -> 0

with

    d0 = [1;1],
    d1 = [[1,-1],[1,-1]],
    d2 = [1,-1]

is exact.  Indeed, `ker d1=R(1,1)=im d0`, and
`im d1=R(1,1)=ker d2`; `d2` is surjective.  These identities hold over every
commutative ring, so in particular after base change to every field.

Moreover

    d1 = [1;1] [1,-1].

Thus this four-term sequence is the Yoneda splice of the Boolean/Koszul row

    0 -> T --[1;1]--> T^2 --[1,-1]--> T -> 0

with the mesh-wall row

    0 -> T --[1;1]--> P --[1,-1]--> Sign -> 0.

This factorization is the exact algebraic meaning of “totalize before
minimalization”: the Boolean difference of the two lower occurrences first
lands in the fixed top state, and the mesh diagonal then carries that state
into the two end-wall occurrences.  Over `Z`, prematurely replacing the top
row by its sign cokernel makes the middle equivariant map impossible, since
`Hom_{Z[C2]}(T,Sign)=0`.  In characteristic two the trivial and sign actions
coincide, but the integral splice still base-changes to the correct exact
sequence.

For the D4 tails, the bottom residue, the two occurrence-labelled middle
residues, and the unminimalized top presentation instantiate precisely this
sequence.  Hence all four source bidegrees form one compatible integral
Boolean--mesh resolution at virtual-state level.

## Why literal mask matching is the wrong next step

Every mask in all four signed source tails contains both vertices `4=P_1` and
`5`, the distinguished hammock anchor.  Therefore the source factor
`(1+x)(1+z)` is not obtained by literally toggling these two vertices.  It is
the Euler characteristic of the signed tail/Koszul resolution above.  Claim
103's target wall square, by contrast, literally toggles vertices 4 and 5.

Consequently the remaining D4 problem is a Stokes-type comparison: identify
the relative Boolean/gate differential on the target selection square and
construct a filtered chain map from the Yoneda-spliced source resolution to
it.  A termwise identification of source and target masks cannot be the map.
Nor may one impose the ordinary exact Boolean differential on the target
without deriving it from the Q/S gate complex; doing so would test a straw
complex rather than OP.

## Reproducible certificate

- Script: `experiments/op-invariance/d4_occurrence_ladder_diagonal.py`
- Command: `uv run python experiments/op-invariance/d4_occurrence_ladder_diagonal.py`
- Data: `data/op-invariance/d4_occurrence_ladder_diagonal.json`, key
  `nonminimal_source_koszul_resolution`
- Summary: `results/op-invariance/d4_occurrence_ladder_diagonal.md`

The script checks the complete signed partitions, arm equivariance, the
matrix factorization and exactness over `Z`, and the fact that every source
tail mask contains vertices 4 and 5.

## Proposed ledger changes

- Add claim 104: the general Boolean--mesh Yoneda splice lemma and its exact,
  arm-equivariant D4 virtual-state realization are `proved/agent`; the concrete
  mask cancellations and matrix identities are `verified-computationally`.
- Replace the open “lower D4 source square” gate in O12/O14 by the sharper open
  gate: derive the target relative Boolean differential and construct the
  filtered chain map from this source resolution to the explicit target wall
  square.
- Record the no-go for termwise mask matching and for top-first integral
  equivariant minimalization.
