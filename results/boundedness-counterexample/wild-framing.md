# Wild framing: failed lift and compatible replacement data

Date: 2026-09-13T18:05:30+09:00
Agent: /root
Status: verified-computationally over GF(7), at the exact scopes below

Realization status, 2026-09-13: excluded by the
[natural first-Ext bound](../../threads/boundedness-counterexample/notes/2026-09-13-183406-natural-first-ext-gates-and-hereditary-framing-exclusion.md).
The matching numerical data remain valid, but the required natural
maps cannot make the lifts self-orthogonal for any connecting bimodule.

## Commands and conventions

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boundedness-counterexample/wild-regular-framing.py
uv run python experiments/boundedness-counterexample/wild-framing-compatible-ext-data.py
```

Both programs use qpa-rust 0.1.0 through its Python binding, Python
3.12.11, and GF(7). Modules are right modules with row-action matrices;
paths are traversed left to right. GF(7) supplies the six distinct
framing parameters 0,...,5. These computations do not assert an
arbitrary-characteristic extension.

The code contains complete quivers, relations and module presentations.
The [proof note](../../threads/boundedness-counterexample/notes/2026-09-13-180530-wild-framing-top-ext-obstruction-and-matched-data.md)
gives the corresponding formulas and the realization gap.

## Fixed failed lift

Program:
[wild-regular-framing.py](../../experiments/boundedness-counterexample/wild-regular-framing.py).

Output: `data/boundedness-counterexample/wild-regular-framing.json`.
This records six modules V_i of dimension (6,6) over the three-arrow
Kronecker algebra, their radical submodules W_i, and all 36 Hom/Ext¹
pairs. Expected matrices are Hom(V_i,V_j)=J,
Ext¹(V_i,V_j)=37J, and Hom(V_i,W_j)=J−I.

The same program constructs a 55-dimensional five-simple triangular
algebra and six lifts of dimension (6,6,1,1,1). It checks their Hom
matrix is J and their Ext matrices through degree four are

    31J−I, 0, 6J+P, 37J−I+P,

where P reverses the six labels. In particular all six have nonzero
self-Ext¹ and self-Ext⁴. This is a rejected candidate, not a
Boundedness counterexample. Computing these degrees suffices for
rejection; no bounded Ext test is being used to assert all-degree
vanishing.

## Replacement source and matching Ext data

Program:
[wild-framing-compatible-ext-data.py](../../experiments/boundedness-counterexample/wild-framing-compatible-ext-data.py).

Output: `data/boundedness-counterexample/wild-framing-compatible-ext-data.json`.
The program verifies a different 14-dimensional, three-simple algebra
H', with simple projective dimensions 2,1,0, and six explicit thin
modules M_i. All 36 Hom, Ext¹ and Ext² pairs are checked against
I, 0 and J−I. The global-dimension certificate gives all-degree
individual self-orthogonality. Their sum is not self-orthogonal.

The program also rechecks the old special source's Ext matrices over
GF(7), because the old cached source computation was over GF(2).
This is a field-scope audit, not a byte-identity rerun.

For the six framing modules it verifies all Hom and Ext¹ pairs into
R_j=(k,k;1,j,0) and six explicit Z_j of dimension (9,2):

    Hom(V_i,R_j)=δ_ij,       Ext¹(V_i,R_j)=6+δ_ij,
    Hom(V_i,Z_j)=31−δ_ij,    Ext¹(V_i,Z_j)=1−δ_ij.

These dimensions match the proposed triangular mapping triangle in
degrees zero, one and two. No C–H' bimodule realizing the R_j and
Z_j simultaneously has been constructed, and no natural-map
isomorphism has been certified. The output explicitly records both
`connecting_bimodule_constructed: false` and
`boundedness_counterexample: false`.
The same output records two explicit maps P_2→P_0 whose evaluations
give nonzero first-arrow values and ratios 0,...,5, realizing the
degree-zero R_j heads. It does not realize the Ext¹ tails or their
coupling to those heads.

The output's later `realization_audit` field records this proved/agent
exclusion separately from the original computation date and matrices.
The lower bound is 37−7=30 on every first self-Ext. No algebra or
module computation was rerun solely to add that status field.

The replacement source was found by a deterministic-seed scratch
search on five rank-one vectors; the successful candidate occurred
at trial 62. The maintained artifact is the fixed-candidate verifier,
not a claim of exhaustive discovery.
