Date: 2026-07-16T18:01:45+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The rigid sliver forces a missing kernel (proved)

Continuing the budget skeleton (note 205530).  Two proved steps
squeeze the rigid sliver:

1. **No-splitting rank bound**: g: T_0 -> Q cannot split (Q notin
   add E), so the image of (Q,T_0) -> End(Q) lies in rad End(Q):
   rank <= [Q,Q] - 1.  With rank = [Q,T_0] - [Q,K] and the cover
   decomposition [Q,T_0] = [Q,T] + [Q,T_K]:

       [Q,T] + [Q,T_K] - [Q,K]  <=  [Q,Q] - 1.

   In the sliver ([Q,T] = [Q,Q]) this FORCES the strict kernel
   defect [Q,K] >= [Q,T_K] + 1.
2. **Kernel-in-E kills the sliver**: if K in add E, then u(K) is K's
   own multiplicity vector (uniqueness through H_EE), so T_K iso K
   and the defect [Q,K] - [Q,T_K] is ZERO — contradicting 1.  Hence
   in the sliver the cover kernel K has a summand OUTSIDE add E.

So the rigid budget lemma can only fail on a doubly-degenerate
configuration: a rigid missing quotient Q with Schur-degenerate
diagonal ([Q,T] = [Q,Q]) whose minimal-cover kernel is itself missing
with quantified Q-defect >= 1.  Note the Q/S coupling: Q fails on the
quotient side while K fails on the submodule side — the configuration
is squeezed between both closure directions, suggesting the final
collision should invoke the S-side gates (the mirror package's gate 1
at K's column against E), which the weak-OP framework provides.

Next: (a) impose the S-mirror numerics on K and test whether the
doubly-degenerate configuration survives on any control; (b) the
non-rigid case (Ext^1(Q,Q) != 0), where [X,Q] < [Q,Q] + [A,Q] and
the budget needs the connecting-map correction.

## Proposed ledger changes

- Record steps 1-2 at proved/agent; sliver = doubly-degenerate
  configuration; S-mirror collision is the designated next tool.
