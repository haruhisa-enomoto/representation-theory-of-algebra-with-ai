# Positive total slope at a two-ended vertex

Date: 2026-12-29T16:46:22+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Over ℂ continue with the minimum model, z≥0 on t and h=z−d≤0 on f for a positive rational length d, and nonempty finite active lists P,U of the [common stage argument](2026-12-29-164622-the-largest-common-stage-and-the-sign-of-projected-coordinates.md). Normalize d to be integral by scaling all three weights. In working with total bimodule degrees make a simultaneous Morita change so that d becomes ordinary vector-space dimension. Namely take one projective generator with multiplicities d_i, transform each left module by Hom from this generator and each right module by the dual transformation, and use both changes on bimodules. This identifies the balanced tensor products, inclusions of stages, their quotients, and independent left and right HN filtrations. Equivalently replace the base and the target by matching full matrix corners using the idempotents with these multiplicities. Total slope means degree z on the left minus degree z on the dual of the right, divided by vector-space dimension after this change. It obeys the balanced tensor inequality proved in the [total slope argument](2026-12-29-161257-filtration-by-total-bimodule-slope-and-transfer-at-shifted-weights.md) using Claim 423. The hypothesis of strict separation by z is not required for that inequality.

## A finite maximum and what it fixes

There is a largest genuine stage S such that S/B has strictly positive minimum total slope. It acts on every active label, and restriction to B preserves HN filtrations, semistability and stability for the slope z/d. Every equal-slope subobject of a semistable restriction is S-stable. In particular every stable factor of an active label lifts to S, and all Hom on each semistable category of S agree with Hom over B.

Indeed for any such stage take a sufficiently long positive label L with action of the stage and an epimorphism L→P₀ onto a positive active label. Its kernel K has minimum slope at least zero. For K'⊆K, subtract z[P₀]=0 from z[L/K']≥0. Thus the defect

    (S/B)⊗_B K → P₀

vanishes by total slope, as P₀ is semistable of slope zero. The kernel is stable under the stage and P₀ acquires its action. For negative U₀ of slope one use the opposite weights d−z, which on bimodules have the same total degree after reversal. Hence every stage in question lies in the finite largest common stage of the preceding note. Sums preserve strict positivity and the genuine signs by quotient and extension closure, proving existence. The other assertions are the tensor-inequality consequences of the total-weights note, in particular for every S-module X the HN filtration as a B-module is S-stable. No positive lower bound on the total slope independent of z is asserted.

## A vanishing at every slope

For T∈t and V∈f over S one has

    μ_min(T)>μ_max(V)  implies  Hom_S(τT,V)=Hom_S(T,τ⁻V)=0.       (1)

Indeed T⊗D V has strictly positive minimum total slope. The image of any tensor into F/S therefore has the same strict inequality and both genuine signs. Its preimage modulo B has all three properties, so the enlargement is trivial. Use the tensor formula of 2026-12-12-215101. All minimum and maximum slopes in (1) may be computed over B or S by the first paragraph.

Every B-covered class g_s=z−s d is also covered over S by extension of projectives, by the two-term transfer of the total-weights note. This holds for the entire range of real s, without supposing these weights separate the cut. More precisely it holds also for small changes of the whole line since strict minimum total slope on the finite bimodule S/B is an open condition. For the basic presilting at such a covered g_s write M_s,N_s for H⁰ and H⁻¹ν over S. We have

    M_s,N_s ∈ f   for s≤0,        M_s,N_s ∈ t   for s≥1.          (2)

In fact for s≤0 the maximum slope of N_s is strictly below s, so N_s lies in f and (1) applies with V=N_s and all T in t, whose minimum slopes are nonnegative. This gives τ⁻N_s∈f, hence M_s∈f since the projectives are in f as well. The other half is dual. In particular the full chamber immediately outside 0 has its classical tilting module in f, and the full chamber immediately outside 1 has its classical cotilting module in t whenever those chambers are covered. The former tilting and latter cotilting modules both have all slopes in [0,1], since they generate and cogenerate the weak slope sides respectively and obey (2).

For arbitrary s let J_s be the torsion class t intersected with the modules of minimum slope >s, and let D_s be the torsion-free class f intersected with modules of maximum slope ≤s. Then τJ_s⊆{}^⊥D_s and τ⁻D_s⊆J_s^⊥. In particular for any full lower and upper tiltings with respective positive generators in J_s and negative cogenerators in D_s, both backwards Hom spaces vanish, by (1). This assertion does not assume functorial finiteness of J_s or D_s themselves.

If the active ranks are complementary and the B-endpoint faces are maximal under those rank conditions as in the preceding note, all S-stable objects of slopes 0 and 1 are the respective stable factors of the active lists. Indeed all those factors lift, while presilting rank gives the same upper bound on their number. For any nonzero ordinary map A→D from one stable of slope zero to one of slope one, the kernel is of maximum slope <0 and the cokernel of minimum slope >1, when nonzero. Hence θ[D]>θ[A] unless the map is an isomorphism, impossible at differing slopes. This last conclusion holds also over the base, including for maps which fail to be S-linear.
