Date: 2026-07-16T13:37:35+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The obstruction-compensation ledger (general node identity)

Extending the defect identity to arbitrary `V notin E` (not only
violations): with `g_V: E_V -> V` the minimal right `add E`-approximation,
image the trace `t_V` (so `[X, t_V] = [X, V]` for `X in E`), kernel
`N_V = (N_V)_E (+) N'_V`, lifting obstruction `delta` (through `g_V` onto
`t_V`) and co-trace defect `c_Z := [Z, V] - [Z, t_V] >= 0`:

    m_(E_V) = u_V + m_((N_V)_E) + sum_W u_W,       (W | N'_V)
    D(V)_Z  = -(delta_Z + c_Z) - D(N'_V)_Z.

Under the Schur hypothesis all `D(.)_Z <= 0`, so writing `|D| = -D >= 0`:

    |D(V)|_Z + |D(N'_V)|_Z' -bookkeeping:  |D(V)|_Z =
        (delta + c)_Z - |D(N'_V)|_Z   with both sides >= 0.

So down the kernel tree (each node's non-`E` kernel summands are its
children) the nonnegative quantity `|D|` at each node equals the node's
own obstruction mass `(delta + c)` minus the children's total `|D|`: an
**obstruction-compensation ledger**.  The Schur hypothesis is exactly the
solvability of this ledger with all entries nonnegative; a violation
seeds the tree with `delta_Y >= 1` at its own coordinate.  The knitting
converse therefore reduces to showing the ledger is NOT globally
solvable when a violation exists — a positivity/flow argument on the
kernel tree (whose depth is bounded in a representation-finite category:
kernels of minimal approximations cannot recur forever without entering
`add E` or repeating, and repetition forces strict inequalities to
accumulate).  This is now a self-contained combinatorial-flow statement
with all local identities proved; the remaining work is the
tree-termination/flow-imbalance argument, plus the parallel valid-mesh
reciprocity gate.

## Proposed ledger changes

- Record the general node identity at `proved/agent`; the knitting gap
  is the ledger-infeasibility (flow) argument on the kernel tree.
