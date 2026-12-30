# Projection across a disjoint collection of exceptional curves

Date: 2026-12-05T05:04:51+09:00
Agent: Codex subagent categorical_transfer
Status: proved/agent

Work in a proper enhanced idempotent-complete triangulated category with finite-rank numerical Euler pairing. Suppose Q consists of finitely many pairwise completely orthogonal scalar exceptional objects, U is an autoequivalence, and for every pair a,b among the U-translates of these objects one has RHom(a,b)=0 iff RHom(b,a)=0. Put W=thick(Q), and let R_W be the coevaluation projection to the left orthogonal of W, with H=R_W U. For a semisimple family E of orthogonal exceptional objects denote by R_E this projection. Then the actual two eventual adjunction tests for H and its right adjoint are both satisfied iff the complete U-orbits of Q, up to isomorphism and shifts, are finitely many pairwise completely orthogonal objects.

For the image computation suppose C={}^⊥E with E a finite semisimple family as above, and let q be one new scalar exceptional. Divide E into E_d (orthogonal to q) and E_m (not orthogonal). Then

    thick(R_q C) = {}^⊥(E_d ∪ {q}).

All outputs are orthogonal to q by the projector and to E_d by its triangle. Apply R_q to the triangle R_E q→q→⊕ DHom(q,e)⊗e (Hom is the full derived complex). The middle term vanishes, so R_q R_E q is the shifted sum of the R_q e for e∈E_m with nonzero graded multiplicities, and each R_q e belongs to thick(R_q C). This uses symmetric vanishing (the survivor test may be taken in either direction). Every object y orthogonal to E_d and q satisfies R_q y=y, and it belongs to thick(C,E_m) by its R_E triangle. These facts prove the reverse inclusion. A disjoint family of q's can be projected successively since the individual projections commute.

If D is the ambient category and C_n=thick(H^n D), then C_n={}^⊥E_n, with E_0 empty and

    E_(n+1) = Q ∪ { Ue : e∈E_n and RHom(Ue,q)=0 for every q∈Q }.

All these are mutually completely orthogonal exceptional collections. Any right orthogonal C_n^⊥=thick(E_n), since E_n is semisimple exceptional and its coevaluation triangle exists. Therefore the decreasing C_n give increasing thick(E_n), and in a semisimple category inclusions identify actual indecomposables up to shifts. Thus |E_n| increases at each strict step and is bounded by the numerical Euler rank. Once C_n=C_(n+1), exactness ensures stabilization forever. Denote the stable collection E and its complement C.

For x, all outgoing maps Hom(x,y[i])→Hom(Hx,Hy[i]) are invertible precisely when Ux is left-orthogonal to W. Necessity follows by testing y=U^{-1}q; sufficiency follows by applying RHom(Ux,−) to the projector triangle for Uy, with R_W Ux=Ux. Thus the late outgoing comparison is equivalent to UC⊂{}^⊥W. Under the latter, H(C)=U(C) is thick and generates C, so UC=C. Equivalently UE=E up to shifts/permutation. This forces the displayed orbit condition, since E contains Q. Conversely if the full orbit O of Q is finite and semisimple, the recurrence eventually includes all of O. For an orbit entry U^j q, take its most recent predecessor in Q (the orbit is periodic), so the intervening entries are disjoint from every member of Q. Applying the recurrence carries that predecessor to the entry in finitely many steps. Thus E=O and UC=C.

For the two-sided comparison intrinsically, the opposite tensor is D H^R D under field duality of finite-dimensional algebra models, or simply regard H^R as a functor between opposite categories. H^R=U^{-1}L_W, where L_W(y)=cone(⊕ RHom(q,y)⊗q→y). On the opposite category L_W is the same coevaluation projection. Commute U^{-1} past the projection so its family is U^{-1}Q and its equivalence is U^{-1}; the full unordered orbit is the same. The ordinary or proper dg square-zero criterion therefore gives symmetry of the actual regular duals, and the finite case is exactly as stated.

Geometrically for a smooth projective surface and q_i=i_*L_i with L_i a line bundle on a smooth rational (-1)-curve, q_i is exceptional by RHom on a Cartier divisor and N=O(-1). Take initially disjoint curves and U any automorphism followed by a line twist and a shift. Distinct curves meeting each other have nonzero Euler characteristic in both directions, namely minus intersection (up to shift). Distinct lines on the same curve have Euler characteristic one in both directions. Disjoint curves have vanishing Hom in both directions. The abstract theorem applies. The orthogonal exceptionals encountered have disjoint supports and their number is bounded by ρ(X)−1 by the Hodge index theorem (independent negative classes). This includes simultaneous blowdowns of distinct points and compositions Lπ*Rπ_* U by the blowup formula. If the orbits return on their supports, the criterion also tests the individual line degrees on each return.
