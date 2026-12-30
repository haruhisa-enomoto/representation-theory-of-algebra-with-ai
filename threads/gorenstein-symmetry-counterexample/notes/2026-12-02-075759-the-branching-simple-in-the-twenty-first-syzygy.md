# A higher obstruction to a nonsplit top coupling on the 82-vertex host

Date: 2026-12-02T07:57:59+09:00
Agent: finite_gluing
Status: proved/agent using the exact degree-20 rational calculation.

Use L,F,G,W₀,Z,j,T and P from [the earlier kernel calculation](2026-12-02-073802-a-nonsplit-semisimple-kernel-and-the-cartan-test-on-summands.md). In the scalar construction suppose Kb is one-dimensional and the evaluation fA→I_b has isomorphic kernel and cokernel both inflated from an old module M. This does not require the inner module extension to split. For any associative products for which these are the given kernel and cokernel one has an exact sequence

    0 → M → fA → I_b → M → 0.

If I_b were perfect, two dimension shifts would yield Ext^{t+2}_A(M,A/rad A)≅Ext^t_A(M,A/rad A) for all sufficiently large t. In particular the total Betti numbers of the minimal resolution of M would be bounded.

Suppose M=top T, or M=S_(1/U3_4), one of its two summands. Put U=S_(1/U3_4). In either case U is an inflated A-module, Uj=0 and Hom_L(U,P)=0. For the last equality, the regular socle of P has labels 1/L3_1 and 1/U3_0, as in the nonsplit semisimple-kernel computation. We show that the Betti numbers of U grow at least exponentially along one parity.

The multiplicity of the upper Λ-projective at U3_4 in degree 20 of the minimal Λ-projective resolution of Z equals dim Ext_L^20(U,P). Indeed induction to the F-layer of W₀ preserves the complete resolution by total acyclicity. Applying Hom_F(−,G) now computes a minimal injective coresolution of P; exactness follows from the vanishing of positive Ext from W₀ to G, and Nakayama shifts each regular socle to the opposite sheet. Upper components of the Λ-resolution give the minimal resolution of the old simple X=S_(U3_0) over its 950-dimensional covered upper diagonal: restriction exact, maps between upper projectives radical, and lower projectives restrict to zero. On the latter core the graded projective label U3_4 occurs once in degree 20. This may be checked directly by native rational syzygies in [the upper simple computation](../../../results/gorenstein-symmetry-counterexample/semisimple-kernel.md). It also follows by tracking the residue-one degree-five polynomial generator of the ungraded original self-Ext tower to its fourth power. The direct native calculation gives total dimension 1273 for Ω²⁰X; no earlier term contains the requested top label. Thus Ext_L^20(U,P) has dimension one and all preceding Ext_L^n(U,P), including Hom, vanish.

Extend a minimal old resolution of U by the bimodule e_LA. The homology of the resulting projective complex is concentrated at f in positive degrees and equals the dual of Ext_L^t(U,P) there: its other three left L-columns are L, Lj and (Lj)². In degree zero it is just U by Uj=0 and Hom_L(U,P)=0. The complex up to degree 20 is an exact start of a minimal A-resolution. The kernel in degree 20 maps onto the nonzero f-supported homology. Every f-vector of each induced old projective is in its socle (the products (e_LJf)α and (e_LJf)Vf vanish). Therefore a vector-space section at f is an A-section, giving a copy of S_f in Ω_A²¹U. By Ω_A² S_f=S_f², the Betti numbers in one parity are unbounded. U is a summand of M, so the four-term sequence rules out finite pd for I_b.

This excludes any nonsplit extension of the evaluation image by its complementary top M of the specified type, for any outer products. The conclusion is conditional on the existence of such an old nonsplit coupling on this exact host. An unconditional family with explicitly nonsplit coupling appears in [the Nakayama construction](2026-12-02-075313-nonsplit-nakayama-return.md).
