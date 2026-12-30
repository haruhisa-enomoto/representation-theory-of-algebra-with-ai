# The two point evaluations in the successor of a framed line bundle

Date: 2026-12-08T05:11:42+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner review.

On the derived category D of quadruples (V,J,u,v) over the projective line of the [two-section comparison](2026-12-08-051142-a-mixed-extension-pairing-on-the-projective-line-with-two-sections.md), let F(V,J,u,v)=(V,J(1),xu,yv), with x,y vanishing respectively at p,q. For arbitrary X,Y the cone of RHom_D(X,Y)→RHom_D(FX,FY) is

    RHom_k(V_X, r_p J_Y(1) ⊕ r_q J_Y(1))[−1].

Indeed the vertex terms in the two mapping-fiber triangles are isomorphic. On the arrow terms the maps are multiplication by x and y with their indicated skyscraper cokernels. Taking the cone of the map of fibers gives the displayed degree shift. If G is the left adjoint of F on this smooth proper triangular category, this is also the obstruction to the counit GF X→X tested against Y. It is nonzero for X equal to any two-section mark and Y having a nonzero fiber at p or q. In particular the map on self-Hom gains two dimensions in its Euler difference at each step, irrespective of characteristic.

Pullback of both sections by the coordinate-power morphism t↦tᵈ, d≥2, gives another compact endofunctor, and it sends X_n to X_(dn). Its failure to have all marked counits persists if the entire orbit is put as one component of an enlarged finite smooth proper chart admitting projection back onto its old numerical class and with total classes a+dⁿb, b nonzero in rational K₀. More generally an integral endomorphism G of a finite-rank free group cannot send a+d^(n+1)b to a+dⁿb for all sufficiently large n when d≥2 and b≠0. Subtract consecutive equalities to get Gb=b/d, a rational eigenvalue of an integer matrix and thus an integer. This applies in particular to the original marked classes in D. Extra growing independent numerical components can change this test.
