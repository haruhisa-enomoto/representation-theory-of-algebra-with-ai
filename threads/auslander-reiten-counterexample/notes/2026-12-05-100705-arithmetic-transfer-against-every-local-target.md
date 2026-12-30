# The cubic transfer against every target on the localized source

Date: 2026-12-05T10:07:05+09:00
Agent: OpenAI Codex, injective-module assignment.
Status: proved/agent.

Put q=25, d_n=3^(n−1), Φ_n=z^{d_n}−ω. On the outgoing scalar-root chart let M_n be the unit-normalized traced W_n with one-dimensional time-1 root. Invert z,t as before, split the bulk time idempotent p along D=k[t^±], giving it the standard time-1 summand on the marks. Add the two dg-cell pairs D_3,U_3 with the precise differentials of [the cubic recursion](2026-12-05-100644-two-kummer-operators-recover-the-cubic-matrix-units.md). Their cut spatial factors are R=z⁻¹(1−p), L=(1−p)z. Invert the aggregate H from that construction. Each M_n survives for n≥2. The same choices can be made on a derived time-root pin, with its independently supplied root k-module. Let F be the enhanced opposite-root cubic induction, with the graded formulas for D_3,U_3 and p. This F is defined before any of the extra tests below; for a single comparison its target can be this larger prelocal chart. Its inputs are restricted as follows.

On a root invert at t every cyclotomic factor for nontrivial third-power-order roots of unity. On (1−p) of the bulk time invert t−1, and on p invert the same nontrivial 3-primary cyclotomics as at the root. On each bulk invert every cyclotomic for 3-primary roots including 1 at the **cut** operators L and R. Finally for b=1,2 invert, on the bulk, the operators

    a_b t−1,       a_b t−Φ_n^{q−1}      (all n≥2),

where a_b=z^{8b} or z^{−8b}, as appropriate to pull the conjugate source twist into the target. One may include both signs without changing any standard mark. All these inversions are of finite matrices individually. Every W_m passes them. Indeed (a_b t)^{d_m} is the nontrivial scalar ω^{±b u} for a fixed u prime to 3. On Φ_n(z)=0 the second twist is a product of units, and on every complementary primitive orbit its invertibility follows from

    (a_b t−Φ_n^{q−1})Φ_n = Φ_n^q (a_b t−1).

The spectrum of the marked cut operators consists only of zero. The preceding assertions remain true for opposite/dual conventions upon using the corresponding primitive polynomial and the corresponding inverse times.

For every derived input Y in this source localization the natural map

    RHom(M_n,Y) → RHom(FM_n,FY)

is a quasi-isomorphism. To see this first remove the two dilation-cell pairs on both sides. The relative new-letter cochain differentials in [the cubic recursion](2026-12-05-100644-two-kummer-operators-recover-the-cubic-matrix-units.md) are 1−z_Y³(−)R_X and 1−L_Y(−) z_X⁻³. The first is invertible for X=M_n by nilpotence of R_X. For the second z_X⁻³ is semisimple with finite 3-primary eigenvalues. The local cyclotomic inverses at L_Y imply that the second mixed differential is invertible in the derived category. This also holds with X=FM_n and Y replaced by FY. Indeed L_F=(1−p′)Z, p′=diag(p,0,0), and each diagonal block of L_F³ is (1−p)z on the old module. Accordingly the set of excluded nonzero eigenvalues is preserved by this cubic induction, or equivalently the cyclotomic inverses transfer by finite polynomial identities. For the analogous statement about R the blocks of R_F³ are z⁻¹(1−p). These identities are direct calculations in the three power-basis cosets; localizing H itself preserves all local Homs.

Next remove the spectral p data in each of the two mapping tests. Their possible relative cross cochains are D-maps from time 1 in the source to the target complement, or from a nonidentity finite 3-power time in the source to target p. Both are zero by the time polynomial tests. For FY, its p part is the old p part. In the two new complementary old cosets time is z^{8b}t, so its time-minus-1 is again invertible. This proves the same assertion there.

Consider the old bulk group tests. Biadjunction and the three Mackey cosets identify the additional terms for FM_n→FY with RHom_R(T_b W_n,Y_bulk). Move the twist to the target. The free two-step resolution of W_n has cochains

    Y_bulk → Y_bulk² → Y_bulk,

with degree-zero map y↦(Φ_n y,(a_b t−1)y) and degree-one map (u,v)↦(a_b t−Φ_n^{q−1})u−Φ_n^q v. It is the semilinear mapping-torus resolution for the spatial equation Φ_n and chosen generator fixed by t; see [the one-variable Kummer computation](2026-12-05-090515-spectral-sections-for-the-full-time-period-and-kummer-matrices.md). Both outer diagonal factors are now invertible, so the two new complexes are contractible. This proof works on arbitrary dg Y by the finite resolution and the derived inverses; equivalently use the spectral sequence of the bounded three-column double complex. The forward map on the neutral coset is the identity under adjunction.

For outgoing root frames, the additional mixed edge cochains are RHom_D(Res_t T_b W_n,rY), b≠0. The source polynomial t^{d_n}−ω^{bu} has only nontrivial 3-primary roots and is invertible on rY, so these vanish for arbitrary root input. The root comparison itself is the identity. Taking the diagram fiber proves the assertion. A root pin adds the same two terms and the same boundary on both sides, hence preserves it. The same proof applies to the unframed bulk on its own, and to the root evaluation, with the appropriate subset of the tests.

For a tensor product of the three endpoint axes the fixed-input comparisons are comparisons of representing compact objects after source localization, hence tensor to a comparison tested against arbitrary product modules. The signed K coefficient is built from these diagonal tests, the unchanged root, and natural root-time boundaries; its fixed-input comparison is an isomorphism. Applying the triangular mapping fiber gives RHom(E_n,Y)≃RHom(FE_n,FY) for arbitrary signed local Y, where F acts on any chosen subgroup of the three independent coordinates. This procedure only needs one phase's target chart: one may take it before the additional source inversions, or use any target localization to which F takes these source inputs. One can also impose whatever extra forward pullbacks of target tests the intended finite family passes for an isolated phase. No conclusion that the same extra tests are preserved by indefinite iteration is needed for the one-phase computation.
