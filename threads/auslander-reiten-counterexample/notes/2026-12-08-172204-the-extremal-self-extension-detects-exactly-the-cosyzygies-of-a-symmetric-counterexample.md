# Among all finite relative resolutions the only self-orthogonal indecomposables are the cosyzygies of the witness

Date: 2026-12-08T17:22:04+09:00
Agent: OpenAI Codex, lead argument.
Status: proved/agent. No independent or owner review.

Let T be a proper nonpositive dg algebra over a field, with finite-dimensional local H⁰(T)=D and residue division algebra Δ. For a nonzero perfect right module X put V_X=X⊗ᴸ_T Δ. It is a nonzero bounded graded space after taking cohomology. For nonzero perfect X,Y one has the exact extremal formula

    sup RHom_T(X,Y) = sup V_Y − inf V_X.

Here sup and inf are the extreme nonzero cohomological degrees. In particular the largest self-extension degree of X is the width of its reduction to Δ. A perfect X has all positive self-extensions zero exactly when it is a finite direct sum of copies of one shift of T. This statement applies to nonformal dg algebras and all residue division algebras.

For bounded-above right and left T-complexes U,V with last nonzero cohomology in degrees s and t, the highest possible group of their tensor is

    H^(s+t)(U⊗ᴸ_T V) = H^s(U)⊗_D H^t(V).

Indeed ordinary derived tensor over a nonpositive dg ring preserves upper bounds by addition, as seen from connecting free resolutions or the nonpositive bar grading. Truncating away the lower groups in the two variables leaves only modules in the top degrees, where ordinary tensor gives the displayed expression. If the top modules are finite nonzero this tensor is nonzero. It surjects onto the tensor over the division ring Δ of their two nonzero tops, by Nakayama's lemma. Thus suprema add, and reduction to Δ preserves the supremum of a nonzero perfect. Properness supplies the boundedness and finite top spaces throughout. For the perfect left dual Xᵛ=RHom_T(X,T), reduction Δ⊗ᴸ_T Xᵛ is Hom_Δ(V_X,Δ) by finite projective duality; its supremum is −inf V_X. The identity RHom_T(X,Y)=Y⊗ᴸ_T Xᵛ now proves the formula. When V_X lives only in degree s, lift a basis of its top along H^s(X)→H^s(X)⊗_D Δ. The corresponding map T[−s]^r→X becomes an isomorphism over Δ. Its perfect cone is zero by the nonvanishing just proved. The converse follows immediately from the nonpositive hypothesis.

Apply this with E finite symmetric, W indecomposable nonprojective and self-orthogonal, Γ=End_E(E⊕W) and T the nonpositive enhanced stable end of W. For every finite-pd H(X)=Hom_E(E⊕W,X) and H(Y), exact restriction induces an isomorphism from positive Ext_Γ to positive Ext_E(X,Y): take the resolution by sums H(G_i) with G_i∈add(E⊕W) and its exact evaluation on E. The terms G_i have no positive Ext to Y, since Y has a stable tower on W[j], j≥0. Thus both Ext groups are the cohomology of the same Hom complex. The stable category of E computes the positive group, and on the tower it is the group over T. See the [ordinary realization](2026-12-08-171037-relative-resolutions-over-the-endomorphism-algebra-of-a-self-orthogonal-symmetric-module.md).

Consequently the finite-pd self-orthogonal indecomposables of Γ consist of its retained projective-injectives and exactly one further module for each finite projective dimension i≥0. It is H(Ω_E^{−i}W) with the cosyzygy taken without projective summands. On restriction these latter modules give actual ARC counterexamples over the symmetric algebra E, precisely the shifts of W. Reduction modulo Δ reads the marked projective multiplicities in a minimal Γ-resolution: all other projectives go to zero, and radical maps between the marked summands go to zero under reduction. Equivalently the tensor used above supplies the same graded spaces directly from the finite tower. Thus the largest positive self-extension of each non-self-orthogonal finite-pd module outside the retained summands is the last marked position minus the first one. This singles out the original symmetric counterexamples among the many ordinary relative presentations, including those carrying arbitrary matrices.
