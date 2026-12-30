Date: 2026-07-16T19:36:10+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: mesh-reciprocity

# Discovery: R_Q is orientation-invariant; hereditary reciprocity
# reframed as one tau-slide identity per BGP reflection

## Corrected knitting builder (fence lifted)

Rewrote the AR-knitting with true reverse-topological slice processing
and a positive-root self-check: A3-in/out 6/6, A4-mixed/zigzag 10/10,
D4 subspace/source/mixed 12/12, A5-mixed 15/15 — all unimodular with
H = K^{-1} >= 0.  (Old builder: only linear chains and pure subspace
orientations were correct; all prior "A3_in"-labeled runs used a
5-vertex truncation — matrix-level evidence retained, labels void.)

## The discovery (machine-first, trusted builds)

    R_Q(kQ) appears to depend ONLY on the underlying Dynkin diagram,
    not on the orientation of Q — and is palindromic.

Verified: all three D4 orientations give R_Q = (1,4,9,16,23,28,30,
28,23,16,9,4,1); both nonlinear A4 orientations give (1,4,9,15,20,
22,20,15,9,4,1); A3 x 3 orientations agree; R_Q = R_S in every case.

Since R_S(kQ) = R_Q(kQ^op) (duality, grade-preserving) and Q^op is
another orientation of the same tree:

    ORIENTATION-INVARIANCE  ==>  reciprocity for ALL representation-
    finite hereditary algebras.

## The mechanism: BGP reflection = tau-window slide

For a sink s of Q: ind kQ and ind k(sigma_s Q) are windows of the
same ZDelta differing by ONE tau-step on the s-orbit: Gamma' =
(Gamma minus omega) + z_new, where omega = S_s = simple projective
(unit COLUMN, the toggle vertex) and z_new = the appended injective-
end vertex (unit ROW).  Both proved decompositions apply over the
COMMON window Gamma_cap = Gamma minus omega:

    R_Q(Gamma)  = (1+q) #[Q_{Gamma_cap} ^ D1_omega]        (toggle)
    R_Q(Gamma') = q R_Q(Gamma_cap) + #[Q_{Gamma_cap} ^ C1_{z'} ^ C2_{z'}]
                                                           (z-peel)

so single-reflection invariance is ONE identity over Gamma_cap
relating the Green's continuations of the SAME tau-orbit from its two
ends — the reversal symmetry localized to one orbit, where the u-mesh
recursion (proved) propagates data along exactly that orbit.  This is
strictly more structured than the raw cross-identity: the reciprocity
content per step is now a single-orbit boundary matching.

Status: orientation-invariance = new conjecture (3-way verified on
D4, 2-way on A4); implies hereditary reciprocity; the per-reflection
identity is the new sharpest target, with the u-mesh recursion as the
designated tool.  Palindromicity: holds on all corrected builds
(supported again; directed-general status still open — Pi(A_3) is
non-palindromic but non-directed).

## Proposed ledger changes

- Record the corrected builder, the orientation-invariance conjecture
  (+ its implication), and the tau-slide reduction of the reflection
  step.
