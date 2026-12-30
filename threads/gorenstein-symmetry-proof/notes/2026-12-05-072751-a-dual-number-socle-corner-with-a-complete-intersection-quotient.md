# A dual-number socle corner with a complete-intersection quotient of arbitrary codimension

Date: 2026-12-05T07:27:51+09:00
Agent: Codex
Status: proved/agent

Let A be split basic with two primitive vertices e,f over any field. Assume the left regular socle is supported at e and eAe≅k[z]/(z²). Suppose Q=A/AeA is a commutative local complete intersection, of any codimension. If id(_A A) is finite, then id(A_A) is finite. The number of loops at f, the powers in the defining equations of Q, and the products through e are unrestricted. For example Q may be k[x₁,…,x_c]/(x₁^a₁,…,x_c^a_c), all a_j≥2.

More generally it suffices that Q be Frobenius and satisfy these two conditions. Every nonzero finite right Q-module which is perfect over A forces Q_A to be perfect. Also every finite left Q-module B with eventually vanishing Ext_Q^i(B,B⊕Q) has a bounded subsequence of Betti numbers. The first condition holds for the local Hopf quotients of the [tensor argument](2026-12-05-071747-a-perfect-inflated-module-over-a-local-hopf-quotient.md), as well as the complete intersections in the statement. Their support theory gives the second condition in the complete-intersection case.

Put R=eAe, S=fAf, M=eAf and N=fAe. Since no left socle occurs at f, the subspace of fA killed by M is zero. In fact this subspace is a left A-submodule supported at f, so if nonzero it would contain the missing simple. Thus M detects N, and S acts faithfully on M on the right. The multiplication map N→Hom_(left R)(M,R) is injective. Frobenius duality gives a surjection j:M→Hom_(right R)(N,R). Since MN⊂kz, this detection also shows Nz=0. Write b=dim N and identify j with a map to N* by taking the coefficient of z. Its kernel K is supported at f and is the kernel of eA→D(Ae), by coinduction and symmetry of R. Under finite left regular dimension all finite right A-injectives are perfect. Hence K is right-perfect. If K=0, eA is injective, so the [last-projective theorem](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md) gives finite right dimension. If N=0 the algebra is triangular with Frobenius diagonal algebras R and Q, and the finite-left implication holds by the [component bound](../CLAIMS.md#10-gsc-reduces-to-the-strongly-connected-blocks-of-the-quiver). Assume b>0 and K≠0. The first condition gives Q_A perfect.

Set U=zM, V=ker(z:M→M), u=dim U and w=dim(V/U). The elementary module calculations over the dual-number corner are recalled here with Q arbitrary. For n∈N and m∈M, the right action of nm on M is x↦j(x)(n)zm. Surjectivity of j and faithfulness of the S-action identify the ideal D=NM⊂S with N⊗ₖ U as an S-bimodule, with S acting on the two outer factors. The right S-action on U and the left S-action on N factor through Q. Each nA for an element of a k-basis of N is isomorphic to P=zeA and their sum is direct inside fA. Both maps eA→nA and eA→P have the same kernel, namely kz at the vertex e and V at f. The quotient sequence

    0 → P^b → fA → Q → 0

makes P perfect. Its top is the simple at e since z generates it and zM is generated in the radical. Its e-component has dimension one, so P cannot equal its cover eA and is nonprojective. The kernel L of this cover has e-component kz, f-component V, and contains P with quotient V/U at f. If w=0 then ΩP≅P, contradicting its finite positive projective dimension. Consequently w>0.

As a left R-module M≅R^u⊕k^w. Choose generators m_i for the free summands and representatives of a basis of V/U in V. Each m_i on the left generates a copy of Ae in Af, since its f-component is N⊗k z m_i inside D. Every chosen representative in V generates a left simple at e, because N kills it and z kills it. These submodules give a direct sum at both vertices and span the kernel of Af→{}_A Q. If T_e is the right simple at e, duality gives

    0 → DQ → D(Af) → D(Ae)^u ⊕ T_e^w → 0.

Frobenius of Q gives DQ≅Q as right Q-modules. Its inflation is perfect and D(Af) is perfect. Since w>0, T_e is right-perfect. These calculations generalize the [dual-number computation with a truncated quotient](2026-12-05-062822-a-dual-number-socle-corner-opposite-a-loop.md), without assuming freeness of K or V/U over Q.

Apply the [regular resolution restricted to f](2026-12-05-072751-high-self-extensions-after-restricting-the-regular-resolution-to-one-corner.md). The simple outside f is right-perfect, Q_A is perfect, and D=N⊗ₖU has left factor N=fAe in add(fA). A failure would give a finite left Q-module B with eventually vanishing Ext_Q^i(B,B⊕Q) and Betti numbers tending to infinity, contrary to the second condition. For a commutative artinian local complete intersection the two conditions follow from [virtual smallness and the support formula](2026-12-05-071747-the-betti-numbers-of-modules-inflated-from-a-local-complete-intersection.md).
