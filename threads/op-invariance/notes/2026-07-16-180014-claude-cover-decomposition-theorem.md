Date: 2026-07-16T18:00:14+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Cover decomposition theorem + the rigid-case budget skeleton

## THEOREM (cover decomposition) — proved

E passing unimodularity and gate 1; Q in Gen(E) outside add E; minimal
right add-E-approximation 0 -> K -> T_0 -> Q -> 0.  Then the
multiplicity vector m of T_0 satisfies m = u(K) + u(Q):

    T_0  iso  T_K + T      (fake trace of K  plus  fake trace of Q).

Proof: cover exactness (note 201510) gives H_{E,T_0} = H_{E,K} +
H_{E,Q}; apply H_EE^{-1} (unimodularity) and match multiplicities
(H_EE m = H_{E,T_0} determines m uniquely).  Gate 1 at the columns of
K and Q makes both summands genuine nonneg-integral add-E objects. QED

## Rigid-case budget skeleton (partial)

If Ext^1(Q,Q) = 0, the four-term sequence gives [X,Q] = [Q,Q] + [A,Q]
exactly, so BUDGET <=> [Q,T] < [Q,Q] (Schur(Q,Q) >= 0 already gives
<=).  Splitting collision for the equality case: rank of
(Q,T_0) -> (Q,Q) is >= [Q,T_0] - [Q,K] = [Q,T] + [Q,T_K] - [Q,K];
if ALSO [Q,K] = [Q,T_K], the rank is >= [Q,Q], hence surjective, so
id_Q lifts through g and Q is a retract of T_0 in add E —
contradiction.  Remaining sliver: rigid Q with [Q,T] = [Q,Q] and
[Q,K] > [Q,T_K] strictly (defect of K's fake trace at Q); plus the
non-rigid case.  Both inherit the new leverage that T_0 = T_K + T
splits g into components g|_T: T -> Q and g|_{T_K}: T_K -> Q whose
joint image is Q and whose kernels partition K's counts.

## Proposed ledger changes

- Record the cover decomposition THEOREM at proved/agent; budget
  lemma reduced (rigid case) to the [Q,T] = [Q,Q] equality sliver.
