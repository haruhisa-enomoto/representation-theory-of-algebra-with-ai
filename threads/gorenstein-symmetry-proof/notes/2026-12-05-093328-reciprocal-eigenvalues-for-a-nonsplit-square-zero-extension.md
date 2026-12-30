# Reciprocal eigenvalues for a nonsplit square-zero extension

Date: 2026-12-05T09:33:28+09:00
Agent: Codex (constructing agent: finite_tor)
Status: proved/agent

Let I²=0 in a finite-dimensional algebra A over any field and put E=A/I. If I is projective on the left over E and is free of rank d≥2 over E on the right, both regular injective dimensions of A are infinite. No condition on either finitistic dimension or on the extension class enters. The argument also gives a reciprocal eigenvalue test for arbitrary faithful, left-projective coefficients.

Work first with split basic E and primitive e_i, lifted to A. Let C_ij=dim e_i E e_j. On the left decompose I e_j=⊕_i(E e_i)^{L_ij}. For a right E-module Y with composition row [Y], the module Y⊗_E I has row [Y]L. The matrix of dimensions of the spaces e_i I e_j is C L. The row r=1ᵀC of the regular E-module is strictly positive and satisfies rL=dr since I_E=E^d. The nonnegative matrix L has a nonzero w≥0 with Lw=dw by Perron–Frobenius (the positive left eigenvector implies its spectral radius is d).

For a finite right A-module X let H_q=Tor_q^A(X,E); H_0=X/XI. The exact sequence of the ideal gives

    H_(q+1)=H_q⊗_E I  (q≥1),       0→H_1→H_0⊗_E I→XI→0.

Indeed X⊗_A^L I=(X⊗_A^L E)⊗_E^L I and I is flat on the left. If X is A-perfect then H_1 is killed by a power of this exact functor. Let w be any (possibly complex) eigenvector of L for λ≠0. Then [H_1]w=0 and [XI]w=λ[H_0]w.

Right faithfulness of I gives Ann_r^A(I)=I. For X=D(Ae_j), X/XI=D(Ie_j) via the restriction of the dual: the annihilator of XI inside Ae_j consists precisely of the a such that Ia=0. Similarly XI=D(Ee_j). If id(_A A) is finite, all these right X are perfect. Applying the preceding identity for each j gives

    wᵀC = λ wᵀ C L.

In particular any λ≠0 with wᵀC≠0 forces 1/λ to be an eigenvalue of L. For the Perron vector at d the row wᵀC is nonzero by C's positive diagonal. The rational number 1/d is not an algebraic integer, contradicting integrality of L. This argument only used right faithfulness up to the last specialization at d.

For an arbitrary base, extending the ground field to its algebraic closure preserves each finite projective resolution of a regular dual, the right freeness and the opposite projectivity. Pass there to a full basic idempotent e. The corner I'=eIe remains left-projective over E'=eEe, and is faithful on the right by Morita equivalence. Indeed I=EeI and hence eI b=0 for b∈eEe implies I b=0. For the basic primitive labels let q_i>0 be the original multiplicities of the right indecomposable projectives in E. Under the equivalence the original regular becomes the right module ⊕(e_iE')^{q_i}. Tensoring it with I' multiplies its multiplicity by d, because this is the image of E⊗_E I≅E^d. Therefore the strictly positive row qᵀC plays the role of r, the same contradiction applies, and Morita equivalence also preserves the dual-regular perfection test. Finally Ω_A E=I≅E^d as right modules. If id(A_A) were finite then Ext_A^p(E,A)=0 for all p>0 by this repeated syzygy. Syzygy is fully faithful on the stable endomorphisms of such a module (lift via projective covers and use Ext¹(E,A)=0). The nonzero finite stable endomorphism space of E cannot have the same dimension as that of E^d. Nonzero follows since E is nonprojective, by its nonzero minimal syzygy I and nilpotence of I. This excludes the other finite side.

## An opposite coefficient of projective dimension at most one

Suppose E split basic, I_E=E^d and pd(_E I)≤1. Let L be the *signed* left-projective multiplicity matrix, subtracting the first from the zeroth projectives in resolutions of I e_j. We still have C L=(dim e_i I e_j)_ij. If L has a nonnegative nonzero eigenvector w at d, the same conclusion holds. For any right E-module Y,

    [Y⊗_E I] = [Y]L + [Tor₁^E(Y,I)].

For A-perfect X let u_q=[H_q] and t_q=[Tor₁^E(H_q,I)]. The two-column hyper-Tor spectral sequence for (X⊗_A^L E)⊗_E^L I has no differentials. Combining it with the ideal sequence gives u_(q+1)=u_q L+t_q+t_(q−1) for q≥1. Hence u_(q+1)w≥d u_qw; eventual vanishing yields u_qw=0 for q≥1 and t_0w=0 by the q=1 identity. The degree-zero multiplication sequence now gives [XI]w=d[H_0]w. Applying this to all right injectives yields the same impossibility wᵀC=d wᵀC L.

There is a second test in dimension one which needs no signed-matrix positivity. Suppose the derived tensor −⊗_E^L I kills no nonzero ordinary finite right E-module embedding in a module of finite projective dimension over E. If A-perfect X had a deepest nonzero H_b with b≥1, H_b would embed in the cokernel of the differential entering degree −b of its reduced bounded projective resolution. That cokernel has finite E-projective dimension by exactness below. The terms H_b⊗I and Tor₁(H_b,I) vanish by the two-column spectral sequence and the vanishing of H_(b+1),H_(b+2). This contradicts the test. Thus H_q=0 for q≥1 for all A-perfect X. In particular, under finite left regular dimension take X=DA. Then X/XI=DI, XI=DE, and the multiplication map DI⊗_E I→DE is an isomorphism. The same spectral sequence at q=1 gives Tor₁^E(DI,I)=0. Dualizing gives the right homothety Eᵒᵖ→RHom_{E-left}(I,I) as an isomorphism on graded endomorphisms. Indeed the ordinary map evaluates f⊗i on a lifting e∈E by f(i e), and positive self-Ext is dual to the positive Tor just shown to vanish. The functor I⊗_E^L− on left per E is fully faithful by the generator test and takes values in per E by finite left projective dimension. It has signed multiplicity matrix L and preserves the Euler matrix C of left projectives; thus Lᵀ C L=C.

Here r=1ᵀC satisfies rL=dr. To see the contradiction even for singular C, over ℚ decompose V into the eventual image U of L and its generalized zero eigenspace N. The isometry identity kills N on either side of C after sufficiently many iterations. Thus r restricts nontrivially to U and belongs to the image of U→U*, x↦C(x,−). On this image L* is a quotient of L⁻¹ on U, since C(x,Ly)=C(L⁻¹x,y). Since rL=dr, 1/d must again be an eigenvalue of the integral matrix L. This excludes finite left dimension under the derived tensor test. The test holds, for instance, if I is a classical generator of per E on the left: annihilation by Y⊗^L_E− would then annihilate E. In applying this last test over a general field one may impose its split basic form after a specified scalar extension.
