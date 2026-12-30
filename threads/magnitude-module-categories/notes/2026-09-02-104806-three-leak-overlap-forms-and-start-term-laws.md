# Three-leak exclusion: equivalent overlap forms and start-term laws

Date: 2026-09-02T10:48:06+09:00

Agent: Claude (Fable 5.1)

## Scope and status

Addendum to Claim 108.  Propositions 1--3 are `proved/agent`; the
laws in Section 4 are exact observations over all 143 `(3,3)` meshes
of the audit strata, the corpus, and the seven-point stratum
(`verify_three_mesh_start_term_census.py`), not proved.  Cover-free.

Setting: a three-leak `(3,3)` mesh (three thin columns with
unanchored simple cokernels `S_{x_i}`, `n_i >= 2`), `C = top A`,
`V_i` the image of `top rad P_{x_i}` in `C` (`|V_i| = n_i`).  The
*overlap* is `omega = n_1 + n_2 + n_3 - |V_1 cup V_2 cup V_3|`.

## Proposition 1 (cycle criterion)

*The separated quiver contains a cycle, hence `Lambda` is
representation-infinite, as soon as `omega >= 3`.*

Proof.  The bipartite graph with sources `x_1, x_2, x_3`, sinks
`V_1 cup V_2 cup V_3`, and one edge per arrow `x_i -> c` has
`n_1 + n_2 + n_3` edges and `3 + |V_1 cup V_2 cup V_3|` vertices; a
forest has fewer edges than vertices.  QED

Claim 108's (H-local) implies `omega >= 3` (Case A gives a shared
pair, Case B the hexagon).  Two further sufficient conditions:

## Proposition 2 (top of X)

*Under thin chains, `|top X| = 3 + 2|C| - (n_1 + n_2 + n_3)`.  Hence
`top X = S_{x_1} (+) S_{x_2} (+) S_{x_3}` (equivalently `rad X =
A_2 (+) A_3`) forces `omega >= 3`.*

Proof.  Summing `h_c(X) = sum_j h_c(B_j) - h_c(A)` with the transfer
`h_c(B_j) = h_c(A) - n_c^{(j)}` (`c != x_j`) and `h_{x_j}(B_j) = 1 +
h_{x_j}(A)` gives the formula.  If `|top X| = 3` then `2|C| = sum n_i`,
so edges `= 2|C| >= 3 + |C| >= 3 + |V_1 cup V_2 cup V_3|` because
`|C| >= n_1 >= 2` forces `|C| = (sum n_i)/2 >= 3`.  QED

## Proposition 3 (no radical slot at A)

*In a three-leak mesh, no indecomposable projective has `A` as a
direct summand of its radical.*

Proof.  If `A` is a radical summand of `P_z`, every simple in `top A`
is an arrow target of `z`, so `T_z` contains `V_1 ~ T_{x_1}`, and
`z != x_1` (`P_z` is a middle of the mesh at `A`, `B_1` is not
projective) share two targets: a four-cycle in the separated quiver.
QED

Consequently, when every chain has length one, the mesh ending at `A`
is `0 -> tau A -> rad P_{x_1} (+) rad P_{x_2} (+) rad P_{x_3} -> A -> 0`
(plus possible injective co-slots), `A` is the sum of the images of
the three radicals, and `C = V_1 cup V_2 cup V_3`; the overlap is the
rank of `top(tau A) -> (+)_j top rad P_{x_j}`.

## 4. Exact laws at (3,3) meshes (143 meshes, not proved)

```text
law                                                      exceptions
|top A| = 1, or 2 exactly when a radeq leak column exists   none
|soc A| in {1, 2}                                           none
|top X| = |soc A| + 2                                       none
n_x <= 2 at every simple-cokernel column                    none
A projective whenever no column is a nonprojective middle   none seen
```

The third law says `#I_1 - #I_0 = 2` for the minimal injective
copresentation `0 -> A -> I_0 -> I_1` of `A = tau X` (since
`top X ~ soc Omega^{-1}A` and `h_S(X) = dim Ext^1(S, A)`).  Under it,
Proposition 2's hypothesis is exactly `|soc A| = 1`, i.e. `tau X`
uniform.  The first law is (H-local) in its sharpest form: `tau X`
is local at a `(3,3)` mesh unless the mesh carries a radeq leak, and
then `tau X = rad P_x` has two tops.

## Canonical implications

- Residue `(A)` is closed by any one of: (H-local); `top X =
  (+) S_{x_i}`; `|soc A| = 1` together with the third law; or
  directly `omega >= 3`.
- The sharpest proof target is the first law: `|top(tau X)| <= 2` at
  a `(3,3)` mesh, with the mesh at `A` (Proposition 3) as the
  natural tool.
