Date: 2026-07-16T18:23:16+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The budget lemma as image-charge negativity (Green's final form)

With the defect Laplacian theorem (182154), the dichotomy's branch
(b) and the budget lemma acquire their final geometric form:

    Schur(A, Q) = delta_A(Q) = the mesh Green's function of the
    Dirichlet-E problem, evaluated at (source Q, observation A).

    BUDGET LEMMA (Green's form): if Q = X/A is a first-missing
    quotient (X in E) with feasible trace u(Q) >= 0, then the
    Dirichlet Green's function is NEGATIVE at (A, Q).

Mechanism (the reflection principle): in the FREE problem (E empty)
the Green's function is the true Hom matrix H >= 0 — positivity is
exactly HK = I with H the Hom pairing.  Imposing the Dirichlet
condition at E subtracts image charges: paths from A to Q that cross
the boundary are cancelled by reflected negative charges.  The exact
sequence 0 -> A -> X -> Q -> 0 wires A's free-space connection to Q
THROUGH the boundary member X (the epi pi and its kernel inclusion
are the through-X paths), so the image charge at X overshoots: the
Dirichlet value at (A, Q) goes strictly negative — UNLESS the trace
u(Q) already fails feasibility (branch (a)), the two branches being
the two ways the overshoot can register.  The singleton theorem's
top-socle collision is the one-boundary-point instance ([S_s, S_t]
paths forced through the single Dirichlet point X).

Making the reflection principle rigorous = expanding K_FF^{-1} by
boundary-renormalized mesh paths (Iyama ladder/theta-expansion of
H-columns, absorbed 2026-07-12, IS such an expansion for the free
problem; the Dirichlet version truncates ladders at E).  Concrete
next steps: (i) write delta_A(Q) as free term minus through-E
correction via the block inversion formula
K_FF^{-1} = (H - H_{F,E}H_EE^{-1}H_{E,F})|-arranged, i.e.
delta_A(Q) = [A,Q] - H_{A,E}H_EE^{-1}H_{E,Q} — the through-E term is
EXACTLY the E-ladder sum; (ii) show the exact sequence forces the
through-E term to overcount [A,Q] by the pi-class when all
intermediate quotients lie in E (first-missing hypothesis = the
ladder from A to Q through X saturates); (iii) tube/folding controls.

## Proposed ledger changes

- Record the Green's form of the budget lemma and the reflection
  program (i)-(iii) as gate A's endgame formulation.
