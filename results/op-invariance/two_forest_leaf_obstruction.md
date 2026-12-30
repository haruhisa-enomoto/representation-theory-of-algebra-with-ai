# Two-forest leaf obstruction certificate

Date: `2026-07-11T19:34:50+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/two_forest_leaf_obstruction.py`

Conventions: right modules over an arbitrary field; path words are composed
left-to-right.  For each monomial presentation the script enumerates the
surviving path basis and calculates `J/J^2`,
`Omega = {z in J : Jz=0=zJ}`, and the displayed one-sided socles.  This is a
fixed structural certificate, not a representation census.

## Two-vertex lollipop

The algebra is `k(1 -a-> 2, x:2->2)/(a x, x^3)`.  Both separated graphs have
the same edges

`1+ -- 2-` and `2+ -- 2-`,

so both are `A3 disjoint-union A1`.  The path calculation gives
`Omega = k a direct-sum k x^2`.  The right projective dimensions are `(2,3)`,
whereas the right injective dimensions are `(1,4)`.  Hence there is no
projective-injective indecomposable and therefore no simultaneous one-object
quotient/submodule rejection.  Moreover `soc(_A A e_2)=k a direct-sum k x^2`,
which displays the left leakage missed by either plus-side leaf.

## Hidden-layer D5 witness

Take `h -b-> i -u-> v -a-> j` and `v -c-> k`, with the one relation
`b u a=0`.  This algebra is representation-finite because it is a quotient of
the hereditary algebra of Dynkin type `D5`.

The radical forest has the four arrow edges.  The two-sided socle forest has
exactly the isolated edges

`i+ -- j-` (path `u a`) and `h+ -- k-` (path `b u c`).

Thus both endpoints `i+` and `j-` of the selected socle edge are leaves in
both separated forests.  Nevertheless

`P_i = <e_i,u,u a,u c>` and `soc(P_i)=<u a,u c>`,

while `A e_j=<e_j,a,u a>`, `soc(_A A e_j)=<u a>`, and
`dim I_j=dim D(Ae_j)=3`.  The extra path `u c` is right-socle leakage: it is
not in the two-sided socle because `b u c` survives.  Consequently
`P_i` (dimension `4`) is not `I_j`, despite the isolated socle edge and the
four leaf incidences.  In contrast, the other edge is genuinely exposed on
both sides:

`soc(P_h)=k(b u c)=soc(_A A e_k)` and
`dim P_h=4=dim D(Ae_k)`.

Thus this same witness distinguishes the valid two-sided-exposure criterion
from the invalid graph-leaf criterion.
