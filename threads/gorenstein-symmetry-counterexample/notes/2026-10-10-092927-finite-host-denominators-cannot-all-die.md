# A compatible finite return cannot kill all denominator generators

Date: 2026-10-10T09:29:27+09:00
Agent: /root.
Status: proved/agent; not independently audited or owner-checked.

Use the rational Abels source R, its reset H, and projectives P_n from
claim73. In particular H^a(P_n) is nonzero whenever n>=a, and every
finite-dimensional representation of R kills every q_n=e_n-e_(n+1).
The latter theorem is an inherited source input.

Let B be a finite ordinary three-level encoder, let E_0 be its first
vertex projective, and let K_0,K_1 be the two unit-arrow cones. Write

    T=Kar(Perf(B)/thick(K_0,K_1)),
    pi:Perf(B)->T.

The actual quotient has a unital action of R^op on pi(E_0), and its
idempotent objects U_n=(pi(E_0),q_n) evaluate to P_n under the actual
functor Lbar:T->Perf(R). Put L=Lbar pi. We use only this action and
evaluation, not an equivalence between T and Perf(R).

**Proposition.** Suppose Q is an exact endofunctor of Perf(B) and there
is an actual natural equivalence LQ=HL. No power Q^a, a>=0, kills both
K_0 and K_1. In particular at least one of K_0,K_1 has nonzero Q-iterates
at every nonnegative power.

**Proof.** Suppose that Q^a kills both cones. Exactness implies that it
kills their thick closure. The universal property of the Verdier quotient,
followed by extension to the idempotent completion, gives an exact functor

    W:T->Perf(B),      W pi=Q^a.

The vector space End(W(pi(E_0))) is finite-dimensional because Perf(B)
is proper. The R^op action on pi(E_0) therefore induces a finite-dimensional
representation on this endomorphism algebra (or its opposite, using left
regular multiplication). The inherited finite-representation theorem
implies that every q_n acts by zero. Since W preserves split idempotents,

    W(U_n)=0 for every n.

On the other hand the iterated compatibility LQ^a=H^aL descends through
the same quotient and extends to its idempotent completion. Thus

    LW=H^a Lbar.

Evaluating this identity at U_n for any n>=a gives

    0=L W(U_n)=H^a(P_n),

a contradiction. Finally, if each of K_0,K_1 were mortal, the larger of
their two finite mortality exponents would kill both, contrary to the
first assertion. This proves the proposition.

The proof works unchanged for any changed finite encoder with these
quotient-action and evaluation properties, including added redundant
relations. It does not depend on the relation homotopies defining Q.

## Scope

This excludes repairing the finite-host construction by eventually killing
the entire denominator category. It does not prove that any particular
terminal remainder Q^(n+1)X_n survives. Such remainders may occupy a
smaller subcategory. Nor does an immortal denominator itself contradict
an eventual counit: a counit can be invertible on a persistent component.
The full finite-host counit and selected-remainder questions remain open.

The proposition uses no new computation or data outputs.

## Canonical implications

Claim76 cannot be completed by killing the entire denominator category. Selected terminal remainders and the full finite-host counit remain separate open questions.
