# Critical quotients suffice for minimum partners

Date: 2026-12-31T18:08:06+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be finite-dimensional over any field. No representation-finiteness
is required. Work with full additive summand-closed subcategories of finite
right modules. For T quotient-closed and F submodule-closed, put

    C(T) = {X outside T with every proper quotient in T},
    D(F) = {Y outside F with every proper submodule in F}.

Their members are indecomposable by additivity. Write t_T for trace, r_F
for reject and f_F(X)=X/r_F(X). In particular t_T(X) is the largest
T-submodule and f_F(X) the largest F-quotient of X.

**Theorem.** The pair (T,F) is pretorsion if and only if

    C(T) ⊆ F    and    D(F) ⊆ T.                                (1)

For any collection B, the least partner of T containing B is

    {X : t_T(X) ∈ Cogen(C(T) ∪ B)}.                              (2)

The dual formula for the least partner of F containing B is

    {X : f_F(X) ∈ Gen(D(F) ∪ B)}.                                (3)

This settles the weaker iteration in [Claim 34](2026-07-12-1910-claude-intrinsic-phi-theorem.md),
including the uniform two-round bound observed there.

## Proof

If (T,F) is pretorsion, reconstruction gives

    X∈T iff f_F(X)∈T,      X∈F iff t_T(X)∈F.                     (4)

For a critical X outside T the first equivalence forces f_F(X)=X, and
dually for D(F). Conversely assume (1). Any X outside T has a quotient of
least length outside T. This quotient belongs to C(T), hence to F, so
it factors through f_F(X). It follows that f_F(X) is outside T. The dual
argument uses a submodule of least length outside F to prove the other
equivalence of (4).

For completeness, (4) suffices by the following short form of the
[concept-lattice argument](2026-07-12-0940-codex-fixed-middle-and-global-lattice-theorems.md).
Write t=t_T, r=r_F. For any X put K=r(tX) and let E be the inverse image
of t(X/K) in X. Then tX⊆E, since tX/K∈T. Thus K⊆r(E) by functoriality.
As E/K belongs to T, its quotient E/r(E) does too, giving E∈T by (4).
Consequently E=tX and

    t(X/K)=tX/K∈F.

Equation (4) yields X/K∈F and r(X)⊆K, hence r(X)=K. Both identities
of the trace/reject criterion (Claim 2) hold, proving (1).

For (2) set G=Cogen(C(T)∪B) and H={X:t_T(X)∈G}. This is additive and
submodule-closed by functoriality of trace along inclusions. It contains
G and satisfies t_T(X)∈H iff X∈H by idempotence of trace. Thus D(H)⊆T,
since otherwise a member Y of D(H) outside T would have t_T(Y) proper
and in H. Also C(T)⊆H, so (1) gives a partner. Every partner containing
B contains G, and by (4) contains H. This proves minimality. The dual
proof gives (3).

Starting with zero, the first round of ordinary criticality and trace
transfer followed by submodule closure contains Cogen C(T). The second
round therefore contains (2) for the empty seed. Both rules preserve
containment in every partner, proving stabilization by that round. The
same argument works with a seed included at the start or in the first
round. ∎
